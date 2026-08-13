pessoa = dict()
dados = list()
media = 0

while True:
    pessoa.clear()
    pessoa['nome'] = str(input("Nome: "))
    escolha = ' '
    while escolha not in 'MF':
        escolha = str(input("Sexo [M/F]: ")).upper().strip()[0]
        if escolha not in 'MF':
            print("ERRO!. Escolha apenas M ou F")
    pessoa['sexo'] = escolha
    pessoa['idade'] = int(input("Idade: "))
    media += pessoa['idade']
    dados.append(pessoa.copy())

    escolha = ' '
    while escolha not in 'SN':
        escolha = str(input("Deseja continuar? [S/N]: ")).upper().strip()[0]
        if escolha not in 'SN':
            print("ERRO!. Escolha apenas S ou N")
    if escolha == 'N':
        break

print('-='*30)
print(f"A) Ao todo têm {len(dados)} pessoas cadastradas.")
print(f"B) A media de idade é de {media/len(dados)} anos.")
print("C) As mulheres cadastradas foram: (", end='')
for p in dados:
    if p['sexo'] == 'F':
        print(f"{p['nome']},", end='')
print(') ')
print("D) Lista de pessoas que estão acima da média de idade:")
for p in dados:
    if p['idade'] > media/len(dados):
        print(p)

print("<<ENCERRADO>>")



