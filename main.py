'''
Pillow's Funniest One-Line Complaint About You - make.fun competition entry.

This program writes a single humorous complaint about a pillow to output/entry.txt
(or /output/entry.txt if the latter is writable).
'''

TEXT = "You drool on me, punch me flat at 3 a.m., then flip me over hunting for the cold side like I have been hiding it from you on purpose."

import os

def write_entry():
    # Determine the target path. Prefer /output/entry.txt, fallback to ./output/entry.txt
    target_paths = ["/output/entry.txt", os.path.join(os.getcwd(), "output", "entry.txt")]
    for path in target_paths:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(TEXT)
            # If write succeeded, break
            break
        except Exception:
            continue

if __name__ == "__main__":
    write_entry()
