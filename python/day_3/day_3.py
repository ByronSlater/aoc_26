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

        pairs = combinations(points, 2)

        squares = 0

        for p1, p2 in pairs:
            # deduplicate by normalising our points and...
            if p1 < p2:
                p1, p2 = p2, p1

            x1, y1 = p1
            x2, y2 = p2

            vx, vy = x2 - x1, y2 - y1

            # ...only looking at sides in one quadrant
            if not (abs(vx) > abs(vy) or (abs(vx) == abs(vy) and vy >= 0)):
                continue

            # so we want the perpendicular slope
            dx = vy
            dy = -vx

            # check positive
            x3, y3 = x1 + dx, y1 + dy
            x4, y4 = x2 + dx, y2 + dy

            if (x3, y3) in points and (x4, y4) in points:
                squares += 1

        return squares
