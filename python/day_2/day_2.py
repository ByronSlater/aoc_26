from solution import Solution


class Day2(Solution):
    @staticmethod
    def parse(raw_input: str):
        return list(raw_input.strip())

    @staticmethod
    def solve_1(wps):
        dists = {
            'r': {
                'o': 1,
                'y': 2,
                'g': 3,
                'b': 4,
                'v': 5,
                'r': 6
            },
            'o': {
                'y': 1,
                'g': 2,
                'b': 3,
                'v': 4,
                'r': 5,
                'o': 6
            },
            'y': {
                'g': 1,
                'b': 2,
                'v': 3,
                'r': 4,
                'o': 5,
                'y': 6
            },
            'g': {
                'b': 1,
                'v': 2,
                'r': 3,
                'o': 4,
                'y': 5,
                'g': 6
            },
            'b': {
                'v': 1,
                'r': 2,
                'o': 3,
                'y': 4,
                'g': 5,
                'b': 6
            },
            'v': {
                'r': 1,
                'o': 2,
                'y': 3,
                'g': 4,
                'b': 5,
                'v': 6
            }
        }

        wps = ['r'] + wps

        moves = list(zip(wps[:-1], wps[1:]))

        return sum(dists[src][tgt] for src, tgt in moves)

    @staticmethod
    def solve_2(wps):
        dists = {
            'r': {
                'o': 1,
                'y': 2,
                'g': 3,
                'b': 4,
                'v': 5,
                'r': 6
            },
            'o': {
                'y': 1,
                'g': 2,
                'b': 3,
                'v': 4,
                'r': 5,
                'o': 6
            },
            'y': {
                'g': 1,
                'b': 2,
                'v': 3,
                'r': 4,
                'o': 5,
                'y': 6
            },
            'g': {
                'b': 1,
                'v': 2,
                'r': 3,
                'o': 4,
                'y': 5,
                'g': 6
            },
            'b': {
                'v': 1,
                'r': 2,
                'o': 3,
                'y': 4,
                'g': 5,
                'b': 6
            },
            'v': {
                'r': 1,
                'o': 2,
                'y': 3,
                'g': 4,
                'b': 5,
                'v': 6
            }
        }

        colors = 'rvbgyo'

        wps.sort(key=lambda wp: colors.index(wp))

        wps = ['r'] + wps

        moves = list(zip(wps[:-1], wps[1:]))

        return sum(dists[src][tgt] for src, tgt in moves)
