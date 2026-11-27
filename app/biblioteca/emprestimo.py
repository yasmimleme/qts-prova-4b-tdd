
LIMITE_ATRASO_LEVE = 7
VALOR_DIARIA_LEVE = 1.50
VALOR_DIARIA_GRAVE = 3.00
TAXA_FIXA_GRAVE = 5.00
DESCONTO_PROFESSOR = 0.50
DESCONTO_FUNCIONARIO = 0.20
TETO_MAXIMO_MULTA = 60.00


def calcular_multa_atraso(dias_atraso: int, perfil_leitor: str = "aluno") -> float:
    if dias_atraso <= 0:
        return 0.0

    if dias_atraso <= LIMITE_ATRASO_LEVE:
        valor = dias_atraso * VALOR_DIARIA_LEVE
    else:
        valor = (dias_atraso * VALOR_DIARIA_GRAVE) + TAXA_FIXA_GRAVE

    perfil = perfil_leitor.strip().lower()

    if perfil == "professor":
        valor *= (1 - DESCONTO_PROFESSOR)
    elif perfil == "funcionario":
        valor *= (1 - DESCONTO_FUNCIONARIO)

    return round(min(valor, TETO_MAXIMO_MULTA), 2)
