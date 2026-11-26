notas = []
soma = 0
for i in range(4):
 nota = float (input("Digite uma nota:"))
 notas.append(nota)
print("Está será sua nota:")
for nota in notas:
    soma = soma + nota
media = soma / len(notas)
print("A média é:", media)
