usuario_admin = 'admin'
senha_admin = '1234'
def login():
    usuario = input('digite seu usuario:').strip().lower()
    senha = input('digite sua senha:').strip().lower()
    if usuario==usuario_admin and senha==senha_admin:
        return True
    else:
        return False



if login()==False:
    print('login ou senha incorreto')
    print('apos 3 tentativas,iremos bloquear a conta')
    if login()==False:
        print('login ou senha incorreto')
        print('mais 1 tentativa e iremos bloquear a conta')
        if login()==False:
            print('login ou senha incorreto')
            print('conta bloqueada')
        else:
            print('login com sucesso')
    else:
        print('login com sucesso')
else:
    print('login com sucesso')