for num in range(10):
    total = 0
    nota1 = float(input('Informe sua primeira nota:'))
    nota2 = float(input('Informe sua segunda nota:'))
    nota3 = float(input('Informe sua terceira nota:'))
    nota4 = float(input('Informe sua quarta e última nota:'))
    total = (nota1 + nota2 + nota3 + nota4 ) /4

    if total >= 7:
    print('Você está aprovado!')
    elif total > 5 and total > 7:
    print('Você está de recuperação!')
    else:
    print('Você está reprovado!')