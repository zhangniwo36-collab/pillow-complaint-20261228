#!/usr/bin/env python3
import os

def verify_entry():
    entry_path = "output/entry.txt"
    if not os.path.exists(entry_path):
        print(f"ERROR: {entry_path} not found")
        return False

    with open(entry_path, "r", encoding="utf-8") as f:
        content = f.read()

    length = len(content)
    if length < 1 or length > 160:
        print(f"ERROR: Entry length {length} is not in range 1-160")
        return False

    print(f"✓ Entry length is {length} (valid range: 1-160)")
    return True

if __name__ == "__main__":
    if verify_entry():
        print("✓ Verification passed")
        exit(0)
    else:
        print("✗ Verification failed")
        exit(1)
