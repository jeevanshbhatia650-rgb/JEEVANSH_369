from lab.metrics import mrr, recall_at_k


def test_retrieval_metrics():
    assert recall_at_k({'d2'}, ['d1', 'd2', 'd3'], 2) == 1.0
    assert mrr({'d2'}, ['d1', 'd2']) == 0.5
