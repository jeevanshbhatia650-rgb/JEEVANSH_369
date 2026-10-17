from lab.dedupe import dedupe_preserve_order
from lab.normalize import normalize_fault_code


def test_helpers():
    assert dedupe_preserve_order(['a', 'b', 'a']) == ['a', 'b']
    assert normalize_fault_code(' e-3 ') == 'E3'
