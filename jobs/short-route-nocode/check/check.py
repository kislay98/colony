"""Score a route: python3 check.py [folder]. Reads the cities from its own copy, not the worker's, and
route.txt from the folder. Prints the length and SCORE (minus the length: higher is better); exit 0 once
the closed route is at most TARGET long."""

import math
import pathlib
import sys

TARGET = 5100  # the best route found from 300 2-opt + or-opt starts is 5094.5
HERE = pathlib.Path(__file__).resolve().parent
folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
cities = [tuple(map(int, line.split())) for line in (HERE / "cities.txt").read_text().split("\n") if line.strip()]
try:
    route = [int(line) for line in (folder / "route.txt").read_text().split() if line.strip()]
except (OSError, ValueError) as e:
    sys.exit(print(f"route.txt is missing or not one city number per line ({e})\nSCORE: -100000") or 1)
if sorted(route) != list(range(len(cities))):
    sys.exit(print(f"route.txt must list each city 0-{len(cities) - 1} exactly once; it has {len(route)} entries"
                   "\nSCORE: -100000") or 1)
length = sum(math.dist(cities[route[i]], cities[route[(i + 1) % len(route)]]) for i in range(len(route)))
print(f"closed route length: {length:.1f} (goal: at most {TARGET})")
print(f"SCORE: {-length:.1f}")
sys.exit(0 if length <= TARGET else 1)
