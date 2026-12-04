from solution import Solution


class Day4(Solution):
    @staticmethod
    def parse(raw_input: str):
        return [list(ln) for ln in raw_input.splitlines()]

    @staticmethod
    def solve_line_1(ln: list[str]):
        n = len(ln)

        # check each possible cycle length
        for cycle_length in range(1, n + 1):
            is_cycle = True

            # we'll store if we find a character in the place of a wildcard
            # because each subsequent instance of that wildcard must be the
            # same character
            sets = {}

            for i in range(n - cycle_length):
                # l is the element in the cycle, looping over the first `cycle_length` characters
                # r is the element from the tape we check against
                l = i % cycle_length
                r = i + cycle_length

                # a little janky but if we've found a letter in the 'r' space and 'l' is a wildcard,
                # check if that wildcard has matched a different character before and if not, set it
                if ln[l] == '?' and ln[r] != '?':
                    if (i % cycle_length) in sets:
                        if sets[i % cycle_length] != ln[r]:
                            is_cycle = False
                            break
                    else:
                        sets[i % cycle_length] = ln[r]

                # if we find 2 non-wildcards and non-matching characters, fail
                if ln[l] != '?' and ln[r] != '?' and ln[l] != ln[r]:
                    is_cycle = False
                    break

            # if we never failed, we found the shortest cycle
            if is_cycle:
                return cycle_length

        return n

    @staticmethod
    def solve_1(lines):
        return sum(map(Day4.solve_line_1, lines))

    @staticmethod
    def solve_2(lines):
        # rare example of having to re-parse in AOC
        inp = list(''.join(''.join(line) for line in lines))
        return Day4.solve_line_1(inp)
