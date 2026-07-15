from lab.rrf import reciprocal_rank_fusion


def test_rrf_boosts_overlap():
    res = reciprocal_rank_fusion([['a', 'b'], ['b', 'c']])
    assert res[0][0] == 'b'
