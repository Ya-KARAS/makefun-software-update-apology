#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt."""

SENTENCE = "v2.1.0: fixed the bug we introduced in v2.0.0 and spent a week blaming on your Wi-Fi."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
