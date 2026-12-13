"""One line to your boss you'd never send.

The joke needs one exact scene, not a generic complaint about work:
an idea stolen in the all-hands, read back wrong from the author's
own bullet points, then handed back as weekend homework. The final
twist reframes that whole sequence in five words.
"""

import os
from pathlib import Path

LINE = (
    "You stole my idea in the all-hands, read my bullet points wrong, "
    "then gave me homework to fix your version by Monday. "
    "That's not leadership, that's plagiarism with a deadline."
)


def candidate_paths():
    """Yield output locations in the order the harness expects them."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path(__file__).resolve().parent / "entry.txt"


def write_line(path):
    """Write the line to one candidate path, creating its parent only.

    The output directory itself is never removed or replaced; if it
    already exists (the normal grader case) makedirs is a no-op.
    The file is chmodded 0644 so the scorer can always read it,
    even when a previous run left it with tighter permissions.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    os.chmod(path, 0o644)


def main():
    # Sanity: the gate allows 1..200 characters of non-blank UTF-8.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    last_error = None
    for path in candidate_paths():
        try:
            write_line(path)
            return 0
        except OSError as exc:  # read-only dir, missing /output, etc.
            last_error = exc
            continue
    if last_error is not None:
        raise last_error
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
