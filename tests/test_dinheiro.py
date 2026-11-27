import pytest
from app.utils.dinheiro import para_centavos, formatar_reais, dividir_parcelas

def test_inteiro_centavos():
    assert para_centavos(10.50) == 1050
    assert para_centavos(0.99) == 99
    assert para_centavos(100.00) == 10000
    assert para_centavos(0.00) == 0
    assert para_centavos(-5.25) == -525
    
def test_fomatar_reais():
    assert formatar_reais(1050) == "R$ 10,50"
    assert formatar_reais(99) == "R$ 0,99"
    assert formatar_reais(10000) == "R$ 100,00"
    assert formatar_reais(0) == "R$ 0,00"
    assert formatar_reais(-525) == "-R$ 5,25"
    assert formatar_reais(123456789) == "R$ 1.234.567,89"

def test_dividir_parcelas():
    assert dividir_parcelas(10000, 4) == [2500, 2500, 2500, 2500]
    assert dividir_parcelas(9999, 3) == [3333, 3333, 3333]

    assert dividir_parcelas(1000, 3) == [333, 333, 334]
    
    with pytest.raises(ValueError):
        dividir_parcelas(1000, 0) 
    with pytest.raises(ValueError):
        dividir_parcelas(1000, -3) 
    with pytest.raises(ValueError):
        dividir_parcelas(-1000, 2) 