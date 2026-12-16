from abc import ABC, abstractmethod
import typing
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        self._storage: list[str] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if (len(self._storage) == 0):
            raise IndexError("Index Error")
        index: int = self._rank
        item: str = self._storage.pop(0)
        self._rank += 1
        return (index, item)

    def remaining(self) -> int:
        return len(self._storage)

    def total_proc(self) -> int:
        return self._rank + len(self._storage)


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        if (isinstance(data, list)):
            for i in data:
                if (not isinstance(i, (int, float)) or isinstance(i, bool)):
                    return False
            return True
        return False

    def ingest(self, data: int | float | list[float | int]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        else:
            if (isinstance(data, list)):
                for i in data:
                    self._storage.append(str(i))
            else:
                self._storage.append(str(data))


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            for i in data:
                if not isinstance(i, str):
                    return False
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        else:
            if isinstance(data, list):
                for i in data:
                    self._storage.append(i)
            else:
                self._storage.append(data)


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            for k, v in data.items():
                if not isinstance(k, str) or not isinstance(v, str):
                    return False
            return True
        if isinstance(data, list):
            for i in data:
                if not isinstance(i, dict):
                    return False
                else:
                    for k, v in i.items():
                        if not isinstance(k, str) or not isinstance(v, str):
                            return False
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        else:
            if isinstance(data, list):
                for i in data:
                    self._storage.append(": ".join(i.values()))
            else:
                self._storage.append(": ".join(data.values()))


class DataStreamError(Exception):
    def __init__(self, message: str = "") -> None:
        super().__init__(message)


class DataStream:

    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        errors: list[str] = []
        for i in stream:
            for proc in self._processors:
                if proc.validate(i):
                    proc.ingest(i)
                    break
            else:
                errors.append(f"Can't process element in stream: {i}")
        if errors:
            raise DataStreamError('\n'.join(errors))

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if len(self._processors) == 0:
            print("No processor found, no data")
        else:
            for proc in self._processors:
                print(
                    f"{proc.__class__.__name__}: "
                    f"total {proc.total_proc()} items processed, "
                    f"remaining {proc.remaining()} on processor"
                )


def test_data_stream(instant: DataStream) -> None:
    print("Initialize Data Stream...")
    instant.print_processors_stats()
    print()
    print("Registering Numeric Processor")
    n_proc: NumericProcessor = NumericProcessor()
    instant.register_processor(n_proc)
    print()
    batch1: list[Any] = [
            'Hello world',
            [3.14, -1, 2.71],
            [
                {'log_level': 'WARNING',
                    'log_message': 'Telnet access! Use ssh instead'},
                {'log_level': 'INFO',
                    'log_message': 'User wil isconnected'}
            ], 42, ['Hi', 'five']
    ]
    print(f"Send first batch of data on stream: {batch1}")
    try:
        instant.process_stream(batch1)
    except DataStreamError as e:
        print(f"DataStream error: {e}")
    instant.print_processors_stats()
    print()
    print("Registering other data processor")
    t_proc: TextProcessor = TextProcessor()
    l_proc: LogProcessor = LogProcessor()
    instant.register_processor(t_proc)
    instant.register_processor(l_proc)
    print("Send the same batch again")
    try:
        instant.process_stream(batch1)
    except DataStreamError as e:
        print(f"DataStream error: {e}")
    instant.print_processors_stats()
    print()
    print(
        "Consume some elements from the data processors: "
        "Numeric 3, Text 2, Log 1"
          )
    try:
        n_proc.output()
        n_proc.output()
        n_proc.output()
        t_proc.output()
        t_proc.output()
        l_proc.output()
    except IndexError as e:
        print(e)
    instant.print_processors_stats()


if __name__ == '__main__':
    print("=== Code Nexus - Data Processor ===")
    data_stream: DataStream = DataStream()
    test_data_stream(data_stream)
