# Test results

Entry extracted with `python3 -P -s main.py /tmp/json-cleanup-out`,
then run as `node /tmp/json-cleanup-out/entry.txt` (Node v24.22.1
locally; the program uses only `node:fs`, `Map`, and JSON, all present
in Node 22). Entry size: 839 characters / 839 bytes (gate: 1-1000).

| Case | Input | Output | Result |
| --- | --- | --- | --- |
| Empty array | `[]` | `[]` | PASS |
| Empty stdin | (nothing) | `[]` | PASS |
| Duplicates, first wins | `[{"id":2,"v":"first"},{"id":1,"v":"one"},{"id":2,"v":"later"}]` | `[{"id":1,"v":"one"},{"id":2,"v":"first"}]` | PASS |
| Negative ids | `[{"id":0},{"id":-5},{"id":3},{"id":-100}]` | `[{"id":-100},{"id":-5},{"id":0},{"id":3}]` | PASS |
| Large safe integers | ids 9007199254740991, -9007199254740991, 9007199254740990, -9007199254740990 | sorted -9007199254740991, -9007199254740990, 9007199254740990, 9007199254740991 | PASS |
| Field preservation | `[{"id":7,"name":"Ada","tags":["x",1,true,null],"meta":{"a":1.5},"ok":false}]` | identical record | PASS |
| Unsorted input | `[{"id":30},{"id":4},{"id":17},{"id":4,"dup":true}]` | `[{"id":4},{"id":17},{"id":30}]` | PASS |
| Single record | `[{"id":-1,"v":"x"}]` | `[{"id":-1,"v":"x"}]` | PASS |
| Whitespace around input | `  [ { "id" : 2 } , { "id" : 1 } ]` | `[{"id":1},{"id":2}]` | PASS |
| Large input | 200,000 records, ids cycling 0-49,999 | 50,000 records, first `{"id":0,"v":0}`, last `{"id":49999,"v":49999}`, 0.46s | PASS |

Every case exited 0 with empty stderr. After the final
`process.stdin.fd` edit, empty array, empty stdin, and a combined
duplicate/negative/large-id/field case were re-run and passed;
entry size 839 bytes confirmed with `wc -c`.
