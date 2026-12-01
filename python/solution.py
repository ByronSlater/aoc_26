from abc import ABC, abstractmethod
from inspect import getfile
from pathlib import Path
from typing import Any


class Solution(ABC):
    @staticmethod
    @abstractmethod
    def parse(raw_input: str) -> Any: ...

    @staticmethod
    @abstractmethod
    def solve_1(*args: Any) -> Any: ...

    @staticmethod
    @abstractmethod
    def solve_2(*args: Any) -> Any: ...

    @classmethod
    def directory(cls):
        return Path(getfile(cls)).resolve().parent

    @classmethod
    def run(cls, problem: int, use_test_input: bool) -> None:
        input_name = (
            "test.txt"
            if use_test_input
            else f"{cls.__module__.rsplit('.', maxsplit=1)[-1]}.txt"
        )
        raw_input = (cls.directory() / input_name).read_text()
        parsed_input = cls.parse(raw_input)
        args = parsed_input if isinstance(
            parsed_input, tuple) else (parsed_input,)

        solver = getattr(cls, f"solve_{problem}")
        print(solver(*args))
