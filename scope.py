"""Report tracked and untracked changes outside the agreed paths."""
import argparse
import os
import subprocess
import sys


def outside(paths, allowed):
    roots = tuple(p.rstrip("/") for p in allowed)
    return sorted({p for p in paths if not any(
        p == root or p.startswith(root + "/") for root in roots
    )})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="repo-relative file or directory")
    parser.add_argument("--base", default="HEAD", help="Git revision to compare against")
    args = parser.parse_args()
    if any(set(p.rstrip("/").split("/")) & {"", ".", ".."} for p in args.paths):
        parser.error("use repository-relative paths, e.g. src/search")

    def git(*cmd):
        return subprocess.check_output(["git", *cmd])

    try:
        if git("rev-parse", "--show-prefix").strip():
            parser.error("run from the repository root")
        base = git("rev-parse", "--verify", "--end-of-options",
                   args.base + "^{commit}").strip().decode("ascii")
        # A move across the boundary must check both the old and new paths.
        changed = git("diff", "--name-only", "--no-renames", "-z", base, "--")
        new = git("ls-files", "--others", "--exclude-standard", "-z")
    except (OSError, subprocess.CalledProcessError) as error:
        print(error, file=sys.stderr)
        return 2

    paths = (os.fsdecode(p) for p in (changed + new).split(b"\0") if p)
    extra = outside(paths, args.paths)
    for path in extra:
        print(f"outside scope: {path!r}")
    return int(bool(extra))


if __name__ == "__main__":
    sys.exit(main())
