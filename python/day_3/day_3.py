from solution import Solution
from itertools import combinations


class Day3(Solution):
    @staticmethod
    def parse(raw_input: str):
        grid = [list(ln) for ln in raw_input.splitlines()]
        w, h = len(grid[0]), len(grid)

        return (grid, w, h)

    @staticmethod
    def solve_1(grid, w, h):
        tot = 0

        for x1 in range(w - 1):
            for y1 in range(h - 1):
                if grid[y1][x1] != '#':
                    continue

                for x2 in range(x1 + 1, w):
                    if grid[y1][x2] == '#':
                        d = x2 - x1
                        y2 = y1 + d

                        if y2 < h and grid[y2][x1] == '#' and grid[y2][x2] == '#':
                            tot += 1

        return tot

    @staticmethod
    def solve_2(grid, w, h):
        # we'll look at each pair of points and construct the other 2 points needed
        # in either direction to create a square, if those points are trees, we've found one

        # make checking if a point is a tree O(1) and elide checks around boundaries
        points = {(x, y) for x in range(w)
                  for y in range(h) if grid[y][x] == '#'}

        pairs = list(combinations(points, 2))

        # deduplicate squares found
        found = set()

        for p1, p2 in pairs:
            x1, y1 = p1
            x2, y2 = p2

            # so we want the perpendicular slope
            dx = y2 - y1
            dy = x1 - x2

            # check positive
            x3, y3 = x1 + dx, y1 + dy
            x4, y4 = x2 + dx, y2 + dy

            p3 = x3, y3
            p4 = x4, y4

            # frozenset so hashable so we can check if a square is already
            # found in O(1)
            k = frozenset((p1, p2, p3, p4))

            if (x3, y3) in points and (x4, y4) in points:
                found.add(k)

            # check negative
            x3, y3 = x1 - dx, y1 - dy
            x4, y4 = x2 - dx, y2 - dy

            p3 = x3, y3
            p4 = x4, y4

            k = frozenset((p1, p2, p3, p4))

            if (x3, y3) in points and (x4, y4) in points:
                found.add(k)

        return len(found)
