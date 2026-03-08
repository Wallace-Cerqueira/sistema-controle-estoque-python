escola={}
opcao='0'
aprovados=[]
reprovados=[]
while opcao!='n':
    aluno=input('Digite o nome do aluno: ')
    nota=float(input('Digite a nota do aluno: '))
    if nota<0 or nota> 10:
        print('nota invalida')
        continue
    escola[aluno] = nota
    if nota>=7:
        aprovados.append(aluno)
    else:
        reprovados.append(aluno)
    opcao=input('quer continuar? [s/n] : ').lower()
    while opcao!='s' and opcao!='n':
        print('opcao invalida')
        opcao=input('quer continuar? [s/n] : ').lower()
print(f'esses sao os alunos e as notas: {escola}')
print(f'aprovados: {aprovados}')
print(f'reprovados: {reprovados}')