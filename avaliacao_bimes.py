# questão 2(media de notas)
def calcular_media(lista_notas):
    soma = 0
    quantidade = 0
    for nota in lista_notas:
        soma += nota
        quantidade += 1
    return soma / quantidade
notas = []
for i in range(4):
    nota = float(input(f"Digite a {i+1} nota: "))
    notas.append(nota)
media = calcular_media(notas)
print(f"Média = {media}")
if media >= 7:
    print("Aluno aprovado!")
else:
    print("Aluno reprovado!")


# questao 4 (lista de convidados)
nomes = []
for i in range(5):
    no = input(f"Digite o {i+1} nome: ")
    nomes.append(no)
busca = input("Digite o nome que deseja procurar: ")
encontrado = False
for i in range(len(nomes)):
    if nomes[i] == busca:
        encontrado = True
        break
if encontrado:
    print(f"convidado {busca} encontrado(a) na lista!")
else:
    print("convidado não encontrado na lista.")


#questao 8(contagem regressiva)
contador = 10
for i in range(10,-1,-1):
    print(i)
    contador - 1
print("EXPLODIUUUUUUUUUU!!!")