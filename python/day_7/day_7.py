import re
from dataclasses import dataclass

from solution import Solution


class Day7(Solution):
    @staticmethod
    def parse(raw_input: str):
        return raw_input.splitlines()

    @staticmethod
    def get_lcbs(inp):
        locs: dict[str, tuple[int, int]] = {}
        rels: dict[str, set[tuple[str, int, int]]] = {}
        bets: dict[str, set[tuple[str, str]]] = {}

        for line in inp:
            if m := re.match(r'(\w+) is at (\d+),(\d+)', line):
                w, x, y = m.groups()
                x, y = int(x), int(y)

                locs[w] = (x, y)

            elif m := re.match(r'(\w+) is ([+-]\d+),([+-]?\d+) from (\w+)', line):
                w1, x, y, w2 = m.groups()
                x, y = int(x), int(y)

                rels[w1] = rels.get(w1, set()) | {(w2, -x, -y)}
                rels[w2] = rels.get(w2, set()) | {(w1, x, y)}

            elif m := re.match(r'(\w+) is between (\w+) and (\w+)', line):
                w1, w2, w3 = m.groups()
                bets[w1] = bets.get(w1, set()) | {frozenset((w2, w3))}

        return locs, rels, bets

    @staticmethod
    def solve_1(inp):
        locs, rels, bets = Day7.get_lcbs(inp)

        for line in inp:
            if m := re.match(r'(\w+) is at (\d+),(\d+)', line):
                w, x, y = m.groups()
                x, y = int(x), int(y)

                locs[w] = (x, y)

            elif m := re.match(r'(\w+) is ([+-]\d+),([+-]?\d+) from (\w+)', line):
                w1, x, y, w2 = m.groups()
                x, y = int(x), int(y)

                rels[w1] = rels.get(w1, set()) | {(w2, -x, -y)}
                rels[w2] = rels.get(w2, set()) | {(w1, x, y)}

            elif m := re.match(r'(\w+) is between (\w+) and (\w+)', line):
                w1, w2, w3 = m.groups()
                bets[w1] = bets.get(w1, set()) | {frozenset((w2, w3))}

            else:
                raise ValueError("Line didn't match patterns: <" + line + ">")

        # man i'm really hoping the whole twist is just that we have to equate
        # two nodes if we know they're both between the same 2 nodes or the rel is
        # 0, 0, spoiler: it was not

        # we'll loop through every combination of 2 points, if any of them
        # are both "between" the same 2 nodes, they're the same point and share
        # all relative locations etc.

        # we could be getting rid of one of the two points for this but we'd have
        # to del from the dict as we iterate and i don't think it'll slow much down
        from itertools import combinations
        between_pairs = combinations([key for key in bets], 2)

        for point1, point2 in between_pairs:
            if any(b1 in bets[point2] for b1 in bets[point1]):
                bets[point1] = bets[point1] | bets[point2]

                if point2 in rels:
                    rels[point1] = rels.get(point1, set()) | rels[point2]

                if point2 in locs:
                    locs[point1] = locs[point2]

        print(locs)
        print(rels)
        print(bets)

        # now we'll loop through all relative locations, if any of the deltas
        # is (0, 0) then they're the same node and share everything
        for p1, v in rels.items():
            for rel in v:
                p2, dx, dy = rel

                if dx == 0 and dy == 0:
                    if p2 in locs:
                        locs[p1] = locs[p2]

                    if p1 in locs:
                        locs[p2] = locs[p1]

                    if p2 in rels:
                        rels[p1] = rels.get(p1, set()) | rels[p2]

                    if p2 in bets:
                        bets[p1] = bets.get(p1, set()) | bets[p2]

        # okay nextly, if we have node B is between nodes A and C
        # and node A is between X and Y
        # and node C is between P and Q
        # then node

        def run_through():
            n = len(locs)

            for k, v in bets.items():
                for bet in v:
                    # p2 is between p1 and p3
                    p2 = k
                    p3, p1 = bet

                    # if we have p1 and p2 then we know p3 is at p1 + 2 * (p2 - p1)
                    # etc..
                    if p1 in locs and p2 in locs and p3 not in locs:
                        x1, y1 = locs[p1]
                        x2, y2 = locs[p2]

                        vx, vy = x2 - x1, y2 - y1

                        x3, y3 = x1 + 2 * vx, y1 + 2 * vy

                        locs[p3] = (x3, y3)

                    elif p1 in locs and p2 not in locs and p3 in locs:
                        x1, y1 = locs[p1]
                        x3, y3 = locs[p3]

                        vx, vy = x3 - x1, y3 - y1

                        x2, y2 = x1 + vx // 2, y1 + vy // 2

                        locs[p2] = (x2, y2)

                    elif p1 not in locs and p2 in locs and p3 in locs:
                        x2, y2 = locs[p2]
                        x3, y3 = locs[p3]

                        vx, vy = x3 - x2, y3 - y2

                        x1, y1 = x2 - vx, y2 - vy

                        locs[p1] = (x1, y1)

            for p1, v in rels.items():
                for rel in v:
                    p2, dx, dy = rel

                    if p1 in locs and not p2 in locs:
                        x1, y1 = locs[p1]
                        locs[p2] = (x1 + dx, y1 + dy)

            # if the number of known locations has changed, we run again
            return n != len(locs)

        while run_through():
            pass

        return (locs.get('SHOVEL', ()), locs.get('X', ()))

    @staticmethod
    def solve_2(inp):
        import numpy as np

        # system of linear equations time
        # use our old method just to work out unique keys
        locs, rels, bets = Day7.get_lcbs(inp)
        nodes = set(locs) | set(rels) | set(bets)
        for pairs in bets.values():
            for pair in pairs:
                nodes.update(pair)

        node_indexes = {
            node: idx for idx, node in enumerate(nodes)
        }

        n = len(node_indexes)

        a = []
        b = []

        # now we turn each row we're given into a row in our matrix
        for line in inp:
            na = [0] * n
            nb = [0] * 2

            # if we have a direct location, we know 1 * {the node} = {the location given}
            if m := re.match(r'(\w+) is at (\d+),(\d+)', line):
                node, x, y = m.groups()

                na[node_indexes[node]] = 1
                nb = [int(x), int(y)]

            # if we have a relative we know {the first node} - {the second node} = {the given delta}
            elif m := re.match(r'(\w+) is ([+-]\d+),([+-]?\d+) from (\w+)', line):
                node1, dx, dy, node2 = m.groups()

                na[node_indexes[node1]] = 1
                na[node_indexes[node2]] = -1
                nb = [int(dx), int(dy)]

            # if we have a between we know {the middle} = ({the left} + {the right}) / 2
            # or 2 * the middle = the left + the right
            # or 2 * the middle - the left - the right = 0
            elif m := re.match(r'(\w+) is between (\w+) and (\w+)', line):
                node_middle, node_left, node_right = m.groups()

                na[node_indexes[node_middle]] = 2
                na[node_indexes[node_left]] = -1
                na[node_indexes[node_right]] = -1

                nb = [0, 0]

            a.append(na)
            b.append(nb)

        # numpy to the rescue
        solution, _, _, _ = np.linalg.lstsq(
            np.asarray(a, dtype=float),
            np.asarray(b, dtype=float),
        )
        return solution[node_indexes["X"]]
