#Questão 5
import random
participantes = []
print("=== SORTEIO DA RIFA DE FORMATURA ===")
while True:
    nome = input("Digite o nome de quem comprou a rifa: ")
    participantes.append(nome)
    continuar = input("Deseja cadastrar outra pessoa? (s/n): ").lower()
    if continuar != "s":
        break
if participantes:
    ganhador = random.choice(participantes)
    print("\n=== RESULTADO DO SORTEIO ===")
    print("O ganhador da rifa foi:", ganhador)
else:
    print("Nenhum participante foi cadastrado.")