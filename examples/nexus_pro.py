from typing import Generic, TypeVar, Any, Protocol, runtime_checkable
from abc import ABC, abstractmethod

T = TypeVar("T")


class QueueBuffer(Generic[T]):
    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        if not self._items:
            raise IndexError("Queque is empty")
        return self._items.pop(0)

    def peek(self) -> T:
        if not self._items:
            raise IndexError("Queque is empty")
        return self._items[0]

    def __len__(self) -> int:
        return len(self._items)


class DataProcessor(ABC):
    registry: list[type['DataProcessor']] = []

    def __init__(self) -> None:
        self._storage: QueueBuffer[str] = QueueBuffer()
        self._rank: int = 0

    def __init_subclass__(cls, **kwargs: Any) -> None:
        if not getattr(cls, '__abstractmethods__', None):
            super().__init_subclass__(**kwargs)
            DataProcessor.registry.append(cls)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        value: str = self._storage.pop()
        index: int = self._rank
        self._rank += 1
        return (index, value)


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if not data:
            return False
        if isinstance(data, int) and not isinstance(data, bool):
            return True
        if isinstance(data, list):
            for d in data:
                if not isinstance(d, int) or isinstance(d, bool):
                    return False
            return True
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Invalid data  type")
        if isinstance(data, int):
            self._storage.push(str(data))
        elif isinstance(data, list):
            for i in data:
                self._storage.push(str(i))


@runtime_checkable
class ExportPlugin(Protocol):

    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class DataStream:

    def __init__(self):
        self._processors: list[DataProcessor] = []
        self._plugins: list[ExportPlugin] = []

    @classmethod
    def with_all_registered(cls) -> "DataStream":
        instant: DataStream = cls()
        for proc in DataProcessor.registry:
            instant._processors.append(proc())
        return instant

    def register_plugin(self, plugin: ExportPlugin) -> None:
        if not isinstance(plugin, ExportPlugin):
            raise TypeError(f"{plugin} not an instance of ExportPlugin")
        self._plugins.append(plugin)


class BadPlugin:
    pass


if __name__ == '__main__':
    bad: BadPlugin = BadPlugin()
    datastream: DataStream = DataStream()
    datastream.register_plugin(bad)

