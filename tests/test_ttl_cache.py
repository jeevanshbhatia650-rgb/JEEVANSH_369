from lab.ttl_cache import TTLCache


def test_expiry():
    c = TTLCache(10.0)
    c.set('k', 'v', now=100.0)
    assert c.get('k', now=105.0) == 'v'
    assert c.get('k', now=111.0) is None
