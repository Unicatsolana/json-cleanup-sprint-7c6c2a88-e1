import os
import sys

ENTRY = """// Keep the first record for each id, then sort by numeric id.
const fs = require("node:fs");

const inputText = fs.readFileSync(process.stdin.fd, "utf8").trim();
const records = inputText === "" ? [] : JSON.parse(inputText);

// One pass: index the first record seen for each id, drop later
// duplicates, and keep every field of the surviving record.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Compare ids directly instead of subtracting them, so negative
// ids and large safe integers order exactly, never as strings.
function compareById(a, b) {
  if (a.id < b.id) return -1;
  if (a.id > b.id) return 1;
  return 0;
}

const cleaned = [...firstById.values()].sort(compareById);
process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main():
    output_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
