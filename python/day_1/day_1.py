from collections import Counter

from solution import Solution


class Day1(Solution):
    @staticmethod
    def solve_1(ids):
        c = Counter(ids)

        srted = sorted(c.items(), key=lambda di: di[1])

        return srted[-1][0] * srted[-2][0] * srted[-3][0]

    @staticmethod
    def solve_2(ids):
        c = Counter(ids)

        srted = sorted(c.items(), key=lambda di: di[1])

        return srted[1][0] * srted[2][0] * srted[0][0]

    @staticmethod
    def parse(raw_input: str):
        return [int(ln) for ln in raw_input.splitlines()]
