import argparse
from importlib import import_module
from time import perf_counter

from solution import Solution


def parse_day(value: str) -> int:
    try:
        day = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(
            "day must be a positive number") from error
    if day < 1:
        raise argparse.ArgumentTypeError("day must be a positive number")
    return day


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("day_pos", nargs="?", type=parse_day, metavar="DAY")
    parser.add_argument("problem_pos", nargs="?", type=int,
                        choices=(1, 2), metavar="PROBLEM")
    parser.add_argument("mode_pos", nargs="?", choices=(
        "test", "solve"), metavar="MODE")
    parser.add_argument("--day", type=parse_day)
    parser.add_argument("--problem", type=int, choices=(1, 2))
    parser.add_argument("--mode", choices=("test", "solve"))
    args = parser.parse_args()

    has_positional = any(
        value is not None for value in (args.day_pos, args.problem_pos, args.mode_pos)
    )
    has_named = any(value is not None for value in (
        args.day, args.problem, args.mode))
    if has_positional and has_named:
        parser.error(
            "use either positional arguments or named options, not both")

    if has_named:
        if args.day is None or args.problem is None or args.mode is None:
            parser.error("named mode requires --day, --problem, and --mode")
        day, problem, mode = args.day, args.problem, args.mode
    else:
        if args.day_pos is None or args.problem_pos is None or args.mode_pos is None:
            parser.error(
                "provide DAY PROBLEM MODE, or use --day, --problem, and --mode")
        day, problem, mode = args.day_pos, args.problem_pos, args.mode_pos

    day_name = f"day_{day}"
    module_name = f"{day_name}.{day_name}"
    try:
        module = import_module(module_name)
    except ModuleNotFoundError as error:
        if error.name in (day_name, module_name):
            parser.error(
                f"no solution module found for {day_name} (expected {module_name}.py)")
        raise

    solution_class = getattr(module, f"Day{day}", None)
    if not isinstance(solution_class, type) or not issubclass(solution_class, Solution):
        parser.error(
            f"{module_name} must define a Day{day} subclass of Solution")

    start = perf_counter()
    solution_class.run(problem, mode == "test")
    elapsed_ms = (perf_counter() - start) * 1000
    print(f"ran in {elapsed_ms:.2f} ms")


if __name__ == "__main__":
    main()
