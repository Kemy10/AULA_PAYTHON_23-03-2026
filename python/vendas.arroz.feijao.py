codigo_arroz = '123456789'
codigo_feijao = '789456123'

produto = input("Insira a descrição de produto em letra MAIÚSCULA!: ")

if produto.isupper(): #verificar se a letra esta em caixa alta
    if produto == 'ARROZ':
        print ("Essa descrição é referente ao código:" , codigo_arroz)
    elif produto == 'FEIJAO':
        print ("Esta descrição é referente ao código do produto: ", codigo_feijao)        
    else:
        print ('ERRO: Produto não reconhecido. Por favor, insira "ARROZ" OU "FEIJÃO".')
        
else:
    print ("ERRO: Por favor, digite a descrição em letra MAÍSUCULA")        
    