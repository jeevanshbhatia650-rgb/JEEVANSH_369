from lab.clause_split import split_clauses


def test_split():
    assert split_clauses('My washer broke, what is E3?') == ['My washer broke', 'what is E3?']
