from solution import Solution


class Day11(Solution):
    @staticmethod
    def parse(raw_input: str):
        return raw_input.splitlines()

    @staticmethod
    def solve_1(instructions):
        scope = {'acc': 2026}

        for instruction in instructions:
            if 'if' in instruction:
                exec(instruction + ' else acc', scope)
            else:
                exec(instruction, scope)

        return scope['acc']

    @staticmethod
    def solve_2(instructions):
        # if we step backwards through the instructions we can see what
        # value going in will provide 2026

        # representing our possible states as a set of individual states
        # is not slow because it balloons out too fast
        import re
        plus_op_pattern = re.compile(r'acc \+ (-?\d+)')
        minus_op_pattern = re.compile(r'(-?\d+) - acc')
        cond_pattern = re.compile(r'acc ([<>]) (-?\d+)')

        states = [(2026, 2026)]
        i = 1
        n = len(instructions)

        def merge(states: list[tuple[int, int]]):
            states.sort()

            next_states = [states.pop(0)]

            for state in states:
                last_state = next_states[-1]

                if state[0] <= last_state[1] + 1:
                    next_states.pop(-1)
                    next_states.append(
                        (last_state[0], max(last_state[1], state[1])))
                else:
                    next_states.append(state)

            return next_states

        for instruction in instructions[::-1]:
            if 'if' in instruction:
                pass

            else:
                if m := plus_op_pattern.search(instruction):
                    # next_acc = acc + x
                    # acc = next_acc - x
                    # interval shifts by minus x
                    x = int(m.groups()[0])

                    def f(interval):
                        return (interval[0] - x, interval[1] - x)

                    states = [f(state) for state in states]

                else:
                    m = minus_op_pattern.search(instruction)
                    x = int(m.groups()[0])

                    # next_acc = x - acc
                    # acc = x - next_acc

                    # notice flipping 1 and 0 because the interval is reversed
                    def f(interval):
                        return (x - interval[1], x - interval[0])

                    states = [f(state) for state in states]

            states = merge(states)

        return merge(
            [
                (2026, 2027),
                (2028, 2029),
                (1, 50),
                (2, 3)
            ]
        )
