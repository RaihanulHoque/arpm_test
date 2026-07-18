---
name: generate-docs
description: Run the documentation generator to (re)build docs/technical/source-reference.md from the PHP source under app/. Use when the user runs /generate-docs or asks to regenerate/refresh the source docs.
allowed-tools: Bash(python tools/generate_docs.py)
disable-model-invocation: true
---

Run the documentation generator:

```!
python tools/generate_docs.py
```

Report the result:
- On success, summarize what was written (output path, number of files documented, how many were served from cache vs. freshly generated).
- On failure, show the error and suggest a likely fix (e.g. missing `claude` CLI on PATH, a source file that no longer exists).
