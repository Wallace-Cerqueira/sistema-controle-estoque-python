num=1
numeros=[]
maiores=[]

while num!=0:
    num=int(input('Digite um numero para acumular: '))
    numeros.append(num)
    if num>7:
        maiores.append(num)

print(f' essa e a soma de todos os valores{sum(numeros)}')
print(f'foram digitados {len(numeros)} numeros')
print(f'foram maiores que 7, {len(maiores)} numeros')