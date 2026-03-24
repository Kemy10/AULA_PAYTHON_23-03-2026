nota = float (input("Digite sua nota aqui: "))

if nota >= 90 and nota <= 100:
    classificar = "A"
    print (f'Você tirou {classificar}.')
elif nota >= 80 and nota <= 90: 
    classificar = "B"
    print (f'Você tirou {classificar}.')
elif nota >= 70 and nota <= 80:
    classificar = "C"    
    print (f'Você tirou {classificar}.')
elif nota >= 60 and nota <= 70:
    classificar = "D"    
    print (f'Você tirou {classificar}.')
elif nota >=0 and nota <60:
    classificar = "F"    
    print (f'Você tirou {classificar}.')
    
else:
    print ("Nota invalida. Por favor, isnira a sua nota entre 0 e 100.")