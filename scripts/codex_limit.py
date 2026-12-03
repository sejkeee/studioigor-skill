#!/usr/bin/env python3
"""Display remaining Codex usage from the local Codex app-server.

Reads account/rateLimits/read, prints only percentages and reset times, and caches
that sanitized snapshot for five minutes. It never reads auth files or prints tokens.
See https://github.com/openai/codex/blob/main/codex-rs/app-server/README.md
and https://github.com/openai/codex/blob/main/codex-rs/app-server-protocol/src/protocol/v2/account.rs
"""
from __future__ import annotations

import argparse
import json
import os
import select
import shutil
import subprocess
import time
from datetime import datetime
from pathlib import Path

CACHE_SECONDS = 300
TIMEOUT_SECONDS = 8
CACHE = Path.home() / ".cache" / "studioigor" / "codex-usage.json"


def fetch() -> dict:
    codex = shutil.which("codex")
    if not codex:
        raise RuntimeError("Codex CLI is not installed")
    proc = subprocess.Popen(
        [codex, "app-server", "--listen", "stdio://"],
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    )
    try:
        assert proc.stdin is not None and proc.stdout is not None
        for message in (
            {"id": 1, "method": "initialize", "params": {"clientInfo": {
                "name": "studioigor-usage", "version": "1.0"}}},
            {"method": "initialized"},
            {"id": 2, "method": "account/rateLimits/read"},
        ):
            proc.stdin.write((json.dumps(message) + "\n").encode())
            proc.stdin.flush()
        pending = b""
        deadline = time.monotonic() + TIMEOUT_SECONDS
        while time.monotonic() < deadline:
            ready, _, _ = select.select([proc.stdout], [], [], max(0, deadline - time.monotonic()))
            if not ready:
                break
            data = os.read(proc.stdout.fileno(), 65536)
            if not data:
                break
            pending += data
            while b"\n" in pending:
                line, pending = pending.split(b"\n", 1)
                try:
                    response = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if response.get("id") != 2:
                    continue
                if "error" in response:
                    raise RuntimeError("Codex did not return usage data")
                result = response.get("result")
                if not isinstance(result, dict):
                    raise RuntimeError("unexpected Codex usage response")
                return sanitize(result)
        raise RuntimeError("Codex usage request timed out")
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=2)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=2)


def sanitize(result: dict) -> dict:
    buckets = result.get("rateLimitsByLimitId")
    if not isinstance(buckets, dict) or not buckets:
        buckets = {"codex": result.get("rateLimits")}
    safe = []
    for bucket_id, snapshot in buckets.items():
        if not isinstance(snapshot, dict):
            continue
        windows = []
        for slot in ("primary", "secondary"):
            window = snapshot.get(slot)
            if not isinstance(window, dict):
                continue
            used = window.get("usedPercent")
            if not isinstance(used, (int, float)) or isinstance(used, bool):
                continue
            windows.append({
                "used_percent": max(0, min(100, used)),
                "window_minutes": window.get("windowDurationMins"),
                "resets_at": window.get("resetsAt"),
            })
        if windows:
            safe.append({
                "name": snapshot.get("limitName") or snapshot.get("normalModelSlug") or str(bucket_id),
                "windows": windows,
            })
    if not safe:
        raise RuntimeError("Codex returned no usage windows")
    return {"at": time.time(), "allowed": result.get("ordinaryUsageAllowed"), "buckets": safe}


def cache_read() -> dict | None:
    try:
        data = json.loads(CACHE.read_text())
        if 0 <= time.time() - data["at"] < CACHE_SECONDS and data.get("buckets"):
            if all(not isinstance(w.get("resets_at"), (int, float)) or w["resets_at"] > time.time()
                   for bucket in data["buckets"] for w in bucket["windows"]):
                return data
    except (OSError, ValueError, KeyError, TypeError):
        pass
    return None


def cache_write(data: dict) -> None:
    try:
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        tmp = CACHE.with_name(f"{CACHE.name}.{os.getpid()}.tmp")
        tmp.write_text(json.dumps(data))
        os.replace(tmp, CACHE)
    except OSError:
        pass


def window_label(minutes: object) -> str:
    if minutes == 300:
        return "5 ч"
    if minutes == 10080:
        return "неделя"
    if isinstance(minutes, (int, float)) and minutes > 0:
        return f"{minutes:g} мин"
    return "окно"


def print_usage(data: dict) -> None:
    stamp = datetime.fromtimestamp(data["at"]).astimezone().strftime("%H:%M")
    for bucket in data["buckets"]:
        parts = []
        for window in bucket["windows"]:
            left = round(100 - window["used_percent"])
            part = f"{window_label(window['window_minutes'])}: осталось ≈{left}%"
            reset = window.get("resets_at")
            if isinstance(reset, (int, float)) and reset > 0:
                part += ", сброс " + datetime.fromtimestamp(reset).astimezone().strftime("%d.%m %H:%M %Z")
            parts.append(part)
        label = bucket["name"]
        prefix = "Codex" if label.lower() == "codex" else f"Codex {label}"
        print(f"{prefix}: {'; '.join(parts)} (снимок {stamp})")
    if data.get("allowed") is False:
        print("Codex: обычное использование сейчас недоступно; проверьте Settings → Usage")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="ignore the five-minute cache")
    args = parser.parse_args()
    data = None if args.refresh else cache_read()
    if data is None:
        try:
            data = fetch()
            cache_write(data)
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError):
            print("Codex: остаток лимита недоступен; откройте Settings → Usage или /status в Codex CLI")
            return 0
    print_usage(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
