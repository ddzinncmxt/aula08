def calculamult(e):
    multa = e * multapesc
    return multa

multapesc = 4.00 
limite = 100
pesopesc = float(input('peso: '))
if pesopesc > limite:
    excedente = pesopesc - limite
    vlmulta = calculamult(excedente)
    print(f'Valor da Multa R$ {vlmulta}')
else:
    print(f'peso { pesopesc}')



    