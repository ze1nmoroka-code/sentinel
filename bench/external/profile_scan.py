import cProfile
import pstats
import sys
from pathlib import Path

from bench.external.run import generate_tree
from sentinel.config import Settings
from sentinel.engine import scan

tree = Path(sys.argv[2])
if not tree.exists():
    generate_tree(tree, 50000)
profile = cProfile.Profile()
result = profile.runcall(scan, str(tree), Settings(max_files=51000), history=False, secrets_only=True)
assert result.files_scanned == 50000 and not result.findings
with Path(sys.argv[1]).open("w", encoding="utf-8") as output:
    pstats.Stats(profile, stream=output).strip_dirs().sort_stats("cumulative").print_stats(23)
