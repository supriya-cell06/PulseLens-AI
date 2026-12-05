#!/usr/bin/env bash
cd "$(dirname "$0")"
echo "============================================"
echo "  PulseLens AI - macOS Launcher"
echo "============================================"
if ! command -v python3 >/dev/null 2>&1; then
    echo "[ERROR] python3 not found. Please install Python 3.9+ from https://www.python.org/downloads/"
    exit 1
fi
python3 start.py
