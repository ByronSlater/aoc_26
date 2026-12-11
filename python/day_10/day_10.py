from collections import deque
from dataclasses import dataclass

from solution import Solution

deltas = ((0, 1), (1, 0), (-1, 0), (0, -1))


@dataclass(frozen=True, eq=True)
class State:
    robots: frozenset[tuple[int, int]]
    goals: frozenset[tuple[int, int]]
    map: tuple[tuple[str, ...], ...]

    def is_solved(self):
        return all(robot in self.goals for robot in self.robots)

    @property
    def height(self):
        return len(self.map)

    @property
    def width(self):
        return len(self.map[0])

    def next_states(self) -> set["State"]:
        next_states = set()

        for robot in self.robots:
            x, y = robot

            for dx, dy in deltas:
                nx, ny = x + dx, y + dy
                if (
                    0 <= nx < self.width
                    and 0 <= ny < self.height
                    and self.map[ny][nx] != "#"
                ):
                    next_robots = (self.robots - {robot}) | {(nx, ny)}
                    next_states.add(
                        State(next_robots, self.goals, self.map)
                    )

        return next_states

    def next_states_2(self) -> set["State"]:
        next_states = set()

        for dx, dy in deltas:
            new_robots = []

            for robot in self.robots:
                x, y = robot
                nx, ny = x + dx, y + dy
                if (
                    0 <= nx < self.width and
                    0 <= ny < self.height and
                    self.map[ny][nx] != '#'
                ):
                    new_robots.append((nx, ny))
                else:
                    new_robots.append((x, y))

            next_states.add(State(frozenset(new_robots), self.goals, self.map))

        return next_states


class Day10(Solution):
    @staticmethod
    def parse(raw_input: str):
        return [tuple(tuple(line) for line in map.split()) for map in raw_input.split('\n\n')]

    @staticmethod
    def solve_1(maps):
        # part 1 we're gonna BFS
        # but just BFSing over every possible state is slow
        # looking at the maps we can see that most of them have
        # inner maps which can be broken down further
        # fortunately, it looks like all of those inner maps are formed
        # by an entire column that is all hashes so we'll split the maps up
        tot = 1

        for outer in maps:
            inner_tot = 0
            inner_maps = []
            last_sep = 0
            for x in range(len(outer[0])):
                if all(outer[y][x] == '#' for y in range(len(outer))):
                    inner_maps.append(
                        tuple(row[last_sep:x] for row in outer)
                    )
                    last_sep = x

            for map in inner_maps:
                robots = []
                goals = []
                w, h = len(map[0]), len(map)

                for y in range(h):
                    for x in range(w):
                        if map[y][x] == '@':
                            robots.append((x, y))
                        elif map[y][x] == 'S':
                            goals.append((x, y))

                if not robots:
                    continue

                start = State(frozenset(robots), frozenset(goals), map)

                open: deque[tuple[State, int]] = deque([(start, 0)])
                seen = {start}

                while open:
                    state, distance = open.popleft()

                    if state.is_solved():
                        inner_tot += distance
                        break

                    for neighbour in state.next_states():
                        if neighbour in seen:
                            continue

                        seen.add(neighbour)
                        open.append((neighbour, distance + 1))

            tot *= inner_tot

        return tot

    @staticmethod
    def solve_2(maps):
        # part 2 we can bfs again I think since we only branch 4 times at each move?
        # can't split maps out this time though

        # nope we need a heuristic BOOO

        def min_distance(map):
            robot = None
            goal = None
            map = tuple[tuple[str]]

            w, h = len(map[0]), len(map)

            for y in range(h):
                for x in range(w):
                    if map[y][x] == '@':
                        robot = (x, y)
                    elif map[y][x] == 'S':
                        goal = (x, y)

            if robot is None:
                raise ValueError('robot\'s gone missing :/')
