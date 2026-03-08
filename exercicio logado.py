logado='1234'
tentativas=0

logado=input('digite seu logado:').strip().lower()
if logado!='1234':
    return false
while logado==False and tentativas<3:
    logado=input('digite seu login:').strip().lower()
    if logado=='1234':
        break
    print('logado com sucesso')
    tentativas+=1