"""Find a shortest path in a text maze. Run with Python 3 or pass a maze filename."""
import argparse
from collections import deque
from pathlib import Path

DEMO = """#########
#S#    E#
# # ### #
#       #
#########"""

def solve(rows):
    cells = {(r, c): char for r, row in enumerate(rows) for c, char in enumerate(row)}
    if any(char not in "# SE" for char in cells.values()):
        raise ValueError("Use # for walls, spaces for paths, S for start and E for exit.")
    endpoints = []
    for marker in "SE":
        matches = [point for point, char in cells.items() if char == marker]
        if len(matches) != 1:
            raise ValueError(f"Expected exactly one {marker}.")
        endpoints.append(matches[0])
    start, end = endpoints
    queue = deque([start])
    parent = {start: None}
    while queue:
        point = queue.popleft()
        if point == end:
            while parent[point] != start:
                point = parent[point]
                cells[point] = "."
            return "\n".join("".join(cells[r, c] for c in range(len(row)))
                             for r, row in enumerate(rows))
        r, c = point
        for neighbor in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
            if neighbor not in parent and cells.get(neighbor, "#") != "#":
                parent[neighbor] = point
                queue.append(neighbor)
    return "No route to exit."

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path)
    source = parser.parse_args().file
    try:
        print(solve((source.read_text() if source else DEMO).splitlines()))
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
