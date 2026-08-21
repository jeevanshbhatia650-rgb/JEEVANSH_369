from lab.chunker import sliding_chunks


def test_sliding_chunks():
    out = sliding_chunks(['a', 'b', 'c', 'd', 'e'], size=3, overlap=1)
    assert out[0] == ['a', 'b', 'c'] and out[1] == ['c', 'd', 'e']
