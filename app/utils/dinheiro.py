def para_centavos(valor: float) -> int:
    """
    Converte um valor em reais (float) para centavos (int).
    """
    return int(round(valor * 100))

def formatar_reais(centavos: int) -> str:
    '''
    Formata um valor em centavos para reais e retorna uma string
    '''
    sinal = '-' if centavos < 0 else ''
    reais = abs(centavos) / 100
    formatado = f'{reais:,.2f}'
    formatado_br = formatado.replace('.', '|').replace(',', '.').replace('|', ',')
    return f'{sinal}R$ {formatado_br}'

def dividir_parcelas(valor: int, parcelas: int) -> list:
    '''
    Pega o valor, divide em parcelas e retorna uma lista do valor de cada parcela
    '''
    if parcelas < 1:
        raise ValueError("O número de parcelas deve ser maior que zero.")
    if valor < 0:
        raise ValueError("O valor total não pode ser negativo.")
    valor_base = valor//parcelas
    resto = valor%parcelas
    
    lista_parcelas = [valor_base]*parcelas
    
    if resto>0:
        lista_parcelas[-1] +=resto
    return lista_parcelas
