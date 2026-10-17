from lab.health import summarize_status


def test_degraded():
    assert summarize_status({'db': True, 'llm': False})['status'] == 'degraded'
