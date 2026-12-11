from functools import cache, lru_cache

from solution import Solution


class Day8(Solution):
    @staticmethod
    def parse(raw_input: str):
        lines = raw_input.splitlines()

        seed = lines[0].split(': ')[1]
        start = int(lines[1].split(': ')[1]) - 1
        length = int(lines[2].split(': ')[1])

        return (seed, start, length)

    @staticmethod
    def solve_1(seed, start, length):
        def step(inp, n):
            return inp + ''.join(list(reversed(inp[n: n + n + 1])))

        i = 0
        while len(seed) < start + length:
            seed = step(seed, i)
            i += 1

        return seed[start:start + length]

    @staticmethod
    def solve_2(seed, start, length):
        start = start + 100000000000000
        # so naive not fast enough here
        # running step on a string of 12345 gives:
        # 12345132543315452315345231133452345133452254513345132545133435132545133

        # without first 5 chars
        # 132543315452315345231133452345133452254513345132545133435132545133

        # ermmm gets the indexes from
        # (1) (32) (654) (0987) (54321)
        #  6   78   901   2345   67890

        # triangle numbers?
        # can we map them backwards?
        # so if we take pos 18
        # we can work out how far it is from the start of its chunk by its
        # distance from some element of N(N+1) // 2

        # or just preccalculate chunk starts the simple non-maths way
        # (this means finding the chunk is O(N) at each recursion so can make faster if need be)
        chunk_starts = [0, len(seed)]
        i = 1

        while chunk_starts[-1] < start + length:
            chunk_starts.append(chunk_starts[-1] + i)
            i += 1

        chunk_starts.append(chunk_starts[-1] + i)

        # to calculate the character at pos 'i' we need to:
        # - find out where it is in its chunk
        # - find out which chunk it is
        # so chunk 5, pos 2
        # the chunk contains the positions: 5 6 7 8 9
        # and we want the second character (bc pos 2)
        # but we look at the reverse so 9 8 7 6 5
        #                                 ^
        # so it's 5 + 5 - 2
        # or 2*chunk - pos
        # then we recurse til we find out where it is in the seed?

        # example to work it out with 0 indexing
        # 6 is in position 1 in chunk 1
        # should be 1 * 2 - 1 = 1
        # 5 is in position 0 in chunk 1 (because we count initial seed as a chunk)
        # and should return 0
        # so add 1 to position and get
        # 1 * 2 - 1
        # and convert to 0 indexing by subtracting another 1

        @cache
        def get_char_at(idx):
            if idx < len(seed):
                return seed[idx]

            i, _ = next((i, c)
                        for i, c in enumerate(chunk_starts) if c > idx)

            chunk = i - 1
            pos = idx - chunk_starts[chunk] + 1

            return get_char_at(2 * chunk - pos - 1)

        s = ''

        for i in range(start, start + length):
            s += get_char_at(i)

        return s
