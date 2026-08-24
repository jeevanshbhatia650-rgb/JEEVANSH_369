from lab.ring_buffer import RingBuffer


def test_capacity():
    rb = RingBuffer(2)
    rb.push(1); rb.push(2); rb.push(3)
    assert rb.items() == [2, 3]
