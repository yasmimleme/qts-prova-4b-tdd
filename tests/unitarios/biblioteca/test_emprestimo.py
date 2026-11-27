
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


def test_desconto_perfil_professor():
    assert calcular_multa_atraso(4, "professor") == 3.0
    assert calcular_multa_atraso(10, "professor") == 17.5


def test_desconto_professor_com_espacos_e_maiusculas():
    assert calcular_multa_atraso(4, " PROFESSOR ") == 3.0
    assert calcular_multa_atraso(4, "PROFESSOR") == 3.0


def test_desconto_perfil_funcionario():
    assert calcular_multa_atraso(10, "funcionario") == 28.0


def test_limite_maximo_da_multa():
    assert calcular_multa_atraso(25, "aluno") == 60.0
