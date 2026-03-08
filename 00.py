valores=[]
parametros='asc','desc','none'
valor=int(input('digite um valor: '))
valores.append(valor)

while valor!=0:
    valor=int(input('digite outro valor ou 00 para encerrar a adicao: '))
    valores.append(valor)

ordem=input('digite o ordem que quer mostrar:asc,desc,none. ')
if ordem=='asc':
    valores.sort()
    print(valores)

elif ordem=='desc':
    valores.sort(reverse=True)
    print(valores)

else:
    print(valores)
