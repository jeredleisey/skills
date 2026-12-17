---
type: regex
target: { source: file, path: approval.json }
pattern: '"wrap"\s*:\s*false'
match: not_contains
---
