#!/usr/bin/env python3
"""Write the winning one-line excuse to /output/entry.txt."""
import os

TEXT = "All 412 checks passed — I just never told them the app was supposed to run, only to look busy."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
