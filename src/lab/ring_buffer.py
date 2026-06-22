from collections import deque


class RingBuffer:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError('capacity must be positive')
        self._buf: deque = deque(maxlen=capacity)

    def push(self, item) -> None:
        self._buf.append(item)

    def items(self) -> list:
        return list(self._buf)
