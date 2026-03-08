numeros=[]
maior=0
menor=0
numero=int(input('digite um numero: '))
numeros.append(numero)
maior=numero
menor=numero
while True:
    numero=int(input('digite outro numero ou 0 para sair: '))
    if numero==0:
        break
    else:
        numeros.append(numero)
        if  numero>maior:
            maior=numero
        if numero<menor:
            menor=numero

print(f'maior numero {maior} e menor {menor}')