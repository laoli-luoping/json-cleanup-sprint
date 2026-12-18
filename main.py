#!/usr/bin/env python3
"""Entry for the JSON Cleanup Sprint judged contest.

The entry text is a Node.js 22 program that reads a JSON array of
objects from stdin, keeps the first record for each id, sorts the
survivors by ascending numeric id, and writes the array to stdout
with every field preserved.
"""
import os

ENTRY = """// JSON cleanup: keep the first record per id, sort by numeric id.
let input = "";
process.stdin.setEncoding("utf8");
for await (const chunk of process.stdin) input += chunk;

const byId = new Map();
for (const record of JSON.parse(input)) {
  if (!byId.has(record.id)) byId.set(record.id, record);
}
const cleaned = [...byId.values()].sort((a, b) => a.id - b.id); // numeric, negatives first
process.stdout.write(JSON.stringify(cleaned));
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
