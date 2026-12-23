#!/usr/bin/env python3
import os
import sys

def main():
    line = "I kept your grey left gym sock as an earplug — twelve years of pocket coins and keys rattling my drum every spin cycle finally charged rent."
    
    assert 1 <= len(line) <= 160, f"Line length {len(line)} out of range 1-160"
    assert "\n" not in line and "\r" not in line, "Line must not contain newline"
    
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    
    print(f"Wrote {len(line)} chars to {output_path}")

if __name__ == "__main__":
    main()