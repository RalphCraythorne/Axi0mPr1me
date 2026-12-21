#!/usr/bin/env python3
"""cog2_ext — cog2 + ingest/know/self subcommands. cog2.py stays frozen.

All original cog2 commands (test, train, ask, chat) delegate to cog2.py
unchanged. New commands (self, know, query, stats, ingest) go through
cog_ingest.py / cog_selfreport.py without modifying cog2.py at all.
"""
import subprocess, sys
from pathlib import Path

HOME = Path.home()
COG2   = HOME / "gpre-master" / "cog2.py"
INGEST = HOME / "gpre-master" / "cog_ingest.py"
SELF   = HOME / "gpre-master" / "cog_selfreport.py"
WORK   = HOME / "gpre_work"

def _delegate_to_cog2(argv):
    return subprocess.call([sys.executable, str(COG2)] + argv)

def main(argv):
    if len(argv) < 2:
        print(__doc__); return 2
    cmd = argv[1]

    if cmd == "self":
        return subprocess.call([sys.executable, str(SELF)])
    if cmd in ("know", "query"):
        return subprocess.call([
            sys.executable, str(INGEST), "query", " ".join(argv[2:]),
            "--work", str(WORK), "--limit", "20"])
    if cmd == "stats":
        return subprocess.call([
            sys.executable, str(INGEST), "stats", "--work", str(WORK)])
    if cmd == "ingest":
        if len(argv) < 3:
            print("usage: cog2_ext.py ingest <root> [--apply] [--max-bytes N]",
                  file=sys.stderr)
            return 2
        args = [sys.executable, str(INGEST), "ingest", argv[2],
                "--work", str(WORK)]
        i = 3
        while i < len(argv):
            if argv[i] == "--apply":
                args.append("--apply"); i += 1
            elif argv[i] == "--max-bytes" and i + 1 < len(argv):
                args += ["--max-bytes", argv[i+1]]; i += 2
            else:
                print(f"unknown arg: {argv[i]}", file=sys.stderr); return 2
        return subprocess.call(args)

    # anything else goes to cog2.py unchanged
    return _delegate_to_cog2(argv[1:])

if __name__ == "__main__":
    sys.exit(main(sys.argv))
