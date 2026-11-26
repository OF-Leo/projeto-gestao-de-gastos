import pytest
from app.utils.dinheiro import para_centavos

def test_inteiro_centavos():
    assert para_centavos(10.50) == 1050
    assert para_centavos(0.99) == 99
    assert para_centavos(100.00) == 10000
    assert para_centavos(0.00) == 0
    assert para_centavos(-5.25) == -525