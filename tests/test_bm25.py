from lab.bm25 import MiniBM25


def test_bm25_ranks_exact_match():
    bm = MiniBM25(['washer error e3', 'dryer lint filter'])
    scores = bm.score('e3')
    assert scores[0] > scores[1]
