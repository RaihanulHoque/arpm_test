import subprocess


class ClaudeCallError(RuntimeError):
    pass


def ask_claude(prompt: str) -> str:
    result = subprocess.run(
        ["claude", "-p", prompt, "--output-format", "text"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=120,
    )
    if result.returncode != 0:
        raise ClaudeCallError(result.stderr.strip() or "claude -p exited non-zero")
    return result.stdout.strip()
