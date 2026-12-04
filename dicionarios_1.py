#questão1
#Crie um dicionário que é uma agenda e coloque nele os seguintes dados:
#chave (cpf), nome, idade, telefone.
#O programa deve ler um número indeterminado de dados,
#criar a agenda e imprimir todos os itens do dicionário no formato chave: nome-idade-fone.

agenda = {}

while True:
    cpf = input("Digite o CPF (ou 'sair' para encerrar): ")

    if cpf.lower() == "sair" or cpf == " ":
        break

    nome = input("Digite o nome: ")
    idade = input("Digite a idade: ")
    telefone = input("Digite o telefone: ")

    agenda[cpf] = (nome, idade, telefone)
    print("Contato adicionado com sucesso!")

print("--- Contatos na Agenda ---")
for cpf, dados in agenda.items():
    nome, idade, telefone = dados
    print(f"{cpf}: {nome}-{idade}-{telefone}")
