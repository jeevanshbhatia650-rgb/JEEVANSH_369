from lab.token_bucket import TokenBucket


def test_refill():
    tb = TokenBucket(2.0, 1.0)
    assert tb.allow(2.0, now=0.0)
    assert not tb.allow(1.0, now=0.1)
    assert tb.allow(1.0, now=1.5)
