from typing import Any, Protocol
from abc import ABC, abstractmethod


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


class ExportPlugin(Protocol):

    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class JsonExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pairs: list[str] = [f'"item_{k}": "{v}"' for k, v in data]
        print("{" + ", ".join(pairs) + "}")


class CSVExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        values: list[str] = [v for _, v in data]
        print("CSV Output")
        print(",".join(values))


class DataStream:

    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self._processors:
            extracted_data: list[tuple[int, str]] = []
            for _ in range(nb):
                try:
                    extracted_data.append(proc.output())
                except IndexError:
                    break
            if extracted_data:
                plugin.process_output(extracted_data)


def test_data_stream(instant: DataStream) -> None:
    print("Initialize Data Stream...")
    instant.print_processors_stats()
    print()
    print("Registering Processors")
    n_proc: NumericProcessor = NumericProcessor()
    t_proc: TextProcessor = TextProcessor()
    l_proc: LogProcessor = LogProcessor()
    instant.register_processor(n_proc)
    instant.register_processor(t_proc)
    instant.register_processor(l_proc)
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
    print("Send 3 processed data from each processor to a CSV plugin:")
    csv_proc: CSVExportPlugin = CSVExportPlugin()
    instant.output_pipeline(3, csv_proc)
    print()
    instant.print_processors_stats()
    print()
    batch2: list[Any] = [
            21,
            ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
            [
                {'log_level': 'ERROR', 'log_message': '500 server crash'},
                {'log_level': 'NOTICE', 'log_message':
                 'Certificate expires in 10 days'}
            ],
            [32, 42, 64, 84, 128, 168], 'World hello']
    print(f"Send another batch of data: {batch2}")
    try:
        instant.process_stream(batch2)
    except DataStreamError as e:
        print(f"DataStream error: {e}")
    print()
    instant.print_processors_stats()
    print()
    print("Send 5 processed data from each processor to a JSON plugin:")
    json_proc: JsonExportPlugin = JsonExportPlugin()
    instant.output_pipeline(5, json_proc)

    instant.print_processors_stats()


if __name__ == '__main__':
    print("=== Code Nexus - Data Pipeline ===")
    datastream: DataStream = DataStream()
    test_data_stream(datastream)
