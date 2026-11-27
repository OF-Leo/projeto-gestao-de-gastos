from datetime import datetime
import calendar

def iso_para_br(data_iso: str)->str:
    '''
    Recebe em iso e transforma em br
    '''
    data_br = datetime.strptime(data_iso, '%Y-%m-%d').strftime('%d/%m/%Y')
    return data_br
    
    
    
def br_para_iso(data_br: str)->str:
    '''
    Recebe em br e transforma em iso
    '''
    data_iso= datetime.strptime(data_br, '%d/%m/%Y').strftime('%Y-%m-%d')
    return data_iso
    
    
def ultimo_dia_do_mes(ano: int, mes:int)->int:
    '''
    Retorna o último dia do mês para um determinado ano e mês, lida com bissexto
    '''
    return calendar.monthrange(ano,mes)[1]
        #calendar.monthrange retorna o dia da semana do primeiro dia e o numero de dias do mes 