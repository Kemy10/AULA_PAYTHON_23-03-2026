faturamento = int(input('Insira o faturamento mensal: '))
custo = int(input('Insira o custo mensal: '))
meta = 10000
 
print(f'O valor de venda mensal foi de R$: {faturamento - custo:.2f}')
 
if faturamento > custo and meta >= faturamento:
    print('Sua empresa teve Lucro')
else:
    print('Sua empresa teve Prejuízo')