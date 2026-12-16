from abc import ABC, abstractmethod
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


def testing_numeric_processor(instant: NumericProcessor) -> None:
    print("Testing Numeric Processor...")
    input1: int = 42
    input2: str = "Hello"
    print(f"Trying to validate input '{input1}': {instant.validate(input1)}")
    print(f"Trying to validate input '{input2}': {instant.validate(input2)}")

    input3: Any = "foo"
    print(
        f"Test invalid ingestion of string "
        f"{input3} without prior validation:"
    )
    try:
        instant.ingest(input3)
    except ValueError as e:
        print(f"Got exception: {e}")

    data: list = [1, 2, 3, 4, 5]
    n: int = 3
    print(f"Processing data: {data}")
    instant.ingest(data)
    print(f"Extracting {n} values...")
    try:
        for _ in range(n):
            index, value = instant.output()
            print(f"Numeric value: {index} : {value}")
    except IndexError as e:
        print(f"Got exception {e}")


def testing_text_processor(instant: TextProcessor) -> None:
    print("Testing Text Processor...")
    input1: int = 42
    print(f"Trying to validate input '{input1}': {instant.validate(input1)}")
    data: list[str] = ['Hello', 'Nexus', 'World']
    print(f"Processing data: {data}")
    try:
        instant.ingest(data)
        print("Extracting 1 value...")
        index, value = instant.output()
        print(f"Text value: {index}: {value}")
    except ValueError as e:
        print(f"Got exception: {e}")


def testing_log_processor(instant: LogProcessor) -> None:
    print("Testing Log Processor...")
    input1: str = "Hello"
    print(f"Trying to validate input '{input1}': {instant.validate(input1)}")

    data: list[dict] = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}
    ]

    print(f"Processing data: {data}")
    try:
        instant.ingest(data)
        try:
            n: int = 2
            print(f"Extracting {n} values...")
            for _ in range(n):
                index, log = instant.output()
                value1, value2 = log.split(':')
                print(f"Log entry: {index}: {value1}: {value2}")
        except IndexError as e:
            print(f"Got exception: {e}")

    except ValueError as e:
        print(f"Got exception: {e}")


if __name__ == '__main__':
    print("=== Code Nexus - Data Processor ===")
    num: NumericProcessor = NumericProcessor()
    testing_numeric_processor(num)
    print()
    text: TextProcessor = TextProcessor()
    testing_text_processor(text)
    print()
    log: LogProcessor = LogProcessor()
    testing_log_processor(log)
