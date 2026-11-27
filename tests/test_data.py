import pytest
from app.utils.data import iso_para_br, br_para_iso, ultimo_dia_do_mes

def test_iso_para_br():
    assert iso_para_br("2023-10-25") == "25/10/2023"
    assert iso_para_br("2024-01-01") == "01/01/2024"
    
    with pytest.raises(ValueError):
        iso_para_br("25/10/2023") 

def test_br_para_iso():
    assert br_para_iso("25/10/2023") == "2023-10-25"
    assert br_para_iso("01/01/2024") == "2024-01-01"
    
    with pytest.raises(ValueError):
        br_para_iso("2023-10-25") 

def test_ultimo_dia_do_mes():
    # Meses normais
    assert ultimo_dia_do_mes(2023, 1) == 31  
    assert ultimo_dia_do_mes(2023, 4) == 30  
    assert ultimo_dia_do_mes(2023, 12) == 31 
    
    # O caso crítico: Fevereiro
    assert ultimo_dia_do_mes(2023, 2) == 28 
    assert ultimo_dia_do_mes(2024, 2) == 29 