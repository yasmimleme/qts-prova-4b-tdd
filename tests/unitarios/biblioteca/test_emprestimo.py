from app.biblioteca.emprestimo import calcular_multa_atraso


def test_calcular_multa_atraso_em_dia_ou_invalida():
    assert calcular_multa_atraso(0) == 0.0
    assert calcular_multa_atraso(-5) == 0.0


def test_calcular_multa_atraso_leve():
    assert calcular_multa_atraso(4) == 6.0
    assert calcular_multa_atraso(7) == 10.5


def test_calcular_multa_atraso_prolongado():
    assert calcular_multa_atraso(8) == 29.0
    assert calcular_multa_atraso(10) == 35.0