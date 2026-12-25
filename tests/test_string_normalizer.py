import pytest
from src.swarmforge.string_normalizer_7 import StringNormalizer

def test_init():
    sn = StringNormalizer()
    assert sn.operations == []

def test_add_operation():
    sn = StringNormalizer()
    sn.add_operation('lowercase')
    assert sn.operations == ['lowercase']

def test_normalize():
    sn = StringNormalizer(['lowercase'])
    assert sn.normalize('Hello, World!') == 'hello, world'

def test_normalize_multiple():
    sn = StringNormalizer(['lowercase', 'remove_whitespace'])
    assert sn.normalize('Hello, World!') == 'helloworld'

def test_normalize_invalid_operation():
    sn = StringNormalizer(['invalid_operation'])
    with pytest.raises(ValueError) as e_info:
        sn.normalize('Hello, World!')
    assert str(e_info.value) == 'Invalid operation: invalid_operation'

def test_normalize_no_operations():
    sn = StringNormalizer()
    assert sn.normalize('Hello, World!') == 'Hello, World!'
