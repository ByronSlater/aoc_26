from collections import deque

from solution import Solution


class Day9(Solution):
    @staticmethod
    def parse(raw_input: str):
        grid = [list(line) for line in raw_input.splitlines()]
        w, h = len(grid[0]), len(grid)

        return (grid, w, h)

    @staticmethod
    def score_board(grid, w, h):
        times = {
            '|': 2,
            '-': 3,
            'F': 5,
            '7': 7,
            'L': 11,
            'J': 13,
        }

        total = 0
        for j in range(h):
            for i in range(w):
                if grid[j][i] in times:
                    total += times[grid[j][i]] * (1 + j + (i * 1000))

        return total

    @staticmethod
    def solve_1(grid, w, h):
        def get_piece(p1, p2):
            if p1 > p2:
                p1, p2 = p2, p1

            if p1 == (-1, 0) and p2 == (0, -1):
                return 'J'

            if p1 == (-1, 0) and p2 == (0, 1):
                return '7'

            if p1 == (-1, 0) and p2 == (1, 0):
                return '-'

            if p1 == (0, -1) and p2 == (0, 1):
                return '|'

            if p1 == (0, -1) and p2 == (1, 0):
                return 'L'

            if p1 == (0, 1) and p2 == (1, 0):
                return 'F'

            raise ValueError('received a pair that does not work')

        # loop through and see if there's any gimmes
        def iterate():
            changed = False

            deltas = (
                ((0, 1), {'|', 'L', 'J'}),
                ((0, -1), {'|', 'F', '7'}),
                ((1, 0), {'-', '7', 'J'}),
                ((-1, 0), {'-', 'F', 'L'})
            )

            for y in range(h):
                for x in range(w):
                    if grid[y][x] != '.':
                        continue

                    blocked, connected, blank, all = set(), set(), set(), set()

                    for delta, matching in deltas:
                        dx, dy = delta

                        nx, ny = x + dx, y + dy

                        all.add((dx, dy))

                        if nx < 0 or ny < 0 or nx >= w or ny >= h or grid[ny][nx] == '#':
                            blocked.add((dx, dy))
                        elif grid[ny][nx] == '.':
                            blank.add((dx, dy))
                        elif grid[ny][nx] in matching:
                            connected.add((dx, dy))
                        else:
                            blocked.add((dx, dy))

                    # now see if we can add any pieces

                    # if 2 spaces are blocked, it must be the other 2
                    if len(blocked) == 2:
                        grid[y][x] = get_piece(*(all - blocked))
                        changed = True

                    elif len(connected) == 2:
                        grid[y][x] = get_piece(*(connected))
                        changed = True

            return changed

        while iterate():
            pass

        print('\n'.join(''.join(line) for line in grid))
        return Day9.score_board(grid, w, h)

    def solve_2(
        grid: list[list[str]],
        w: int,
        h: int
    ):
        # map of pieces to the possible neighbour deltas allowed
        piece_to_deltas = {
            '|': frozenset(((0, -1), (0, 1))),
            '-': frozenset(((-1, 0), (1, 0))),
            'F': frozenset(((0, 1), (1, 0))),
            '7': frozenset(((-1, 0), (0, 1))),
            'L': frozenset(((0, -1), (1, 0))),
            'J': frozenset(((-1, 0), (0, -1))),
        }

        # these for use later on
        deltas = frozenset((
            (0, 1), (1, 0), (-1, 0), (0, -1)
        ))

        opposites = {
            (x, y): (-x, -y)
            for x, y in deltas
        }

        # get a dict of cells and their values
        cells = {
            (x, y): grid[y][x]
            for y in range(h) for x in range(w)
            if grid[y][x] != '#'
        }
        cell_set = set(cells)

        # build our neighbours up
        neighbours = {
            (x, y):
                tuple(
                    (neighbour, (dx, dy))
                    for dx, dy in deltas
                    if (neighbour := (x + dx, y + dy))
                    in cell_set
            )
            for x, y in cells
        }

        # now build possible shapes for each cell
        domains = {}
        for cell, val in cells.items():
            # possible candidates are all cells if we have a blank
            # or just the entered pipe if one is there
            if val == '.':
                cands = tuple(piece_to_deltas)
            else:
                cands = (val,)

            # get all the directions where we don't have a wall or boundary
            avail_dirs = {
                delta for _, delta in neighbours[cell]
            }

            # our possibles are the candidates where both deltas
            # required are a subset of our available directions
            domains[cell] = frozenset(
                piece for piece in cands
                if piece_to_deltas[piece] <= avail_dirs
            )

        # once we've put a pipe in, propagate our forced pipes

        def propagate(current_domains):
            # loop through every cell with its neighbours
            loops = deque(
                (cell, neighbour, delta)
                for cell in cells
                for neighbour, delta in neighbours[cell]
            )

            while len(loops) > 0:
                cell, neighbour, delta = loops.pop()

                # get possible pipes for our neighbour
                neighbour_states = {
                    opposites[delta] in piece_to_deltas[piece]
                    for piece in current_domains[neighbour]
                }

                # reduce our domain by pieces where our neighbour
                # would not allow the connection
                next = frozenset(
                    piece for piece in current_domains[cell]
                    if (delta in piece_to_deltas[piece]) in neighbour_states
                )

                # nothing changed, propagation finished here
                if next == current_domains[cell]:
                    continue

                # there are no possible pieces to put here, current solution
                # is wrong
                if not next:
                    return False

                current_domains[cell] = next

                # need to recheck any neighbours
                for other, delta in neighbours[cell]:
                    if other != neighbour:
                        loops.append((other, cell, opposites[delta]))

            # no propagation made a bad cell
            return True

        # check if the board has just one big circuit since that's the other
        # requirement
        def has_single_circuit(current_domains):
            # make up a list of possible/forced edges for each cell
            possible_edges = {
                cell: set()
                for cell in cells
            }

            forced_edges = {
                cell: set()
                for cell in cells
            }

            for cell in cells:
                for neighbour, delta in neighbours[cell]:
                    # we only check in one direction since
                    # we add neighbours to both cells
                    if cell >= neighbour:
                        continue

                    # check the domains of ourselves and
                    # the neighbour and check if we have
                    # a delta in each that can hit the other
                    cell_can_connect = any(
                        delta in piece_to_deltas[piece]
                        for piece in current_domains[cell]
                    )
                    neighbour_can_connect = any(
                        opposites[delta] in piece_to_deltas[piece]
                        for piece in current_domains[neighbour]
                    )

                    # we can connect and the neighbour can, we have a possible edge
                    if cell_can_connect and neighbour_can_connect:
                        possible_edges[cell].add(neighbour)
                        possible_edges[neighbour].add(cell)

                    # now if every connection we have left contains
                    # the neighbour, the edge is forced
                    if (
                        all(delta in piece_to_deltas[piece]
                            for piece in current_domains[cell])
                    ):
                        forced_edges[cell].add(neighbour)
                        forced_edges[neighbour].add(cell)

            # failed if any cell can only connect to one/zero neighbour
            if any(len(possible_edges[cell]) < 2 for cell in cells):
                return False

            # failed if any cell is forced to connect to more than 2 neighbours
            if any(len(forced_edges[cell]) > 2 for cell in cells):
                return False

            # follow our possible edges from any one cell (choosing cells[0])
            # do not reach every cell
            random_cell = next(iter(cells))
            seen = {random_cell}
            stack = deque((random_cell,))

            while len(stack) > 0:
                cell = stack.pop()
                for neighbour in possible_edges[cell] - seen:
                    seen.add(neighbour)
                    stack.append(neighbour)

            if len(seen) < len(cells):
                return False

            # also failed if, for each cell, we've found a forced loop
            # that doesn't reach every cell
            seen = set()
            for start in cells:
                if start in seen:
                    continue

                loop = set()
                stack = deque((start,))

                while len(stack) > 0:
                    cell = stack.pop()
                    if cell in loop:
                        continue

                    loop.add(cell)
                    stack.extend(forced_edges[cell] - loop)

                seen.update(loop)

                if (
                    len(loop) < len(cells)
                    and all(len(forced_edges[cell]) == 2 for cell in loop)
                ):
                    return False

            return True

        # now to the run
        def run(current_domains):
            if not propagate(current_domains) or not has_single_circuit(current_domains):
                return

            # if every cell only has one possible shape left, fill em in
            if all(len(current_domains[cell]) == 1 for cell in cells):
                return {
                    cell: next(iter(current_domains[cell]))
                    for cell in cells
                }

            cell = min(
                (cell for cell in cells if len(current_domains[cell]) > 1),
                key=lambda cell: len(current_domains[cell]),
            )

            for piece in sorted(current_domains[cell]):
                next_domains = current_domains.copy()
                next_domains[cell] = frozenset((piece,))
                solution = run(next_domains)
                if solution is not None:
                    return solution

            return None

        solution = run(domains)

        # rebuild our grid to score
        solution_grid = [[' '] * w for y in range(h)]

        for (x, y), piece in solution.items():
            solution_grid[y][x] = piece

        print('\n'.join(''.join(line) for line in solution_grid))
        return Day9.score_board(solution_grid, w, h)
