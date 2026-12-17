# JSON Cleanup Sprint entry

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Unicatsolana/json-cleanup-sprint-7c6c2a88-e1/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Unicatsolana/json-cleanup-sprint-7c6c2a88-e1/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

`main.py` writes `entry.txt` (839 characters) to `/output`, or to the
directory given as its first argument. The entry is the source of a
Node.js 22 standard-library program that reads a JSON array of objects
from stdin, keeps the first record for each `id` with all its fields,
sorts the survivors by ascending numeric `id`, and writes the JSON
array to stdout.

Run it:

```sh
python3 -P -s main.py /tmp/out
echo '[{"id":2,"v":"first"},{"id":1},{"id":2,"v":"later"}]' | node /tmp/out/entry.txt
# [{"id":1},{"id":2,"v":"first"}]
```
