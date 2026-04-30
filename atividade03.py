
def calcula_imc(p,a):
    i = p / (a ** 2)
    return i



qtd = int(input('Quantidade de pessoas: '))
for i in range(qtd):
    print(f'\nPessoa{i+1}')
    peso = input('Informe o peso:')
    altura = float(input('Altura'))
    
    imc = calcula_imc(peso,altura)
    print(imc)



    match imc:
        case imc if imc < 17:
            classificacao = 'muito abaixo'
        case imc if imc < 18.5:
            classificacao = 'abaixo do peso'
        case imc if imc <25:
            classificacao = 'peso normal'
        case imc if imc <30:
            classificacao = 'acima do peso'
        case imc if imc <35:
            classificacao = 'obesidade de grau 1'
        case imc if imc <40:
            classificacao = 'obesidade de grau 2'
        case _:
            classificacao = 'obesidade de grau 3'
 

    print(38 + "=")
    print('RESULTADO')
    print(f'IMC:{imc:.2f}')
    print(f'Classificação: {classificacao}')
    
    
    

