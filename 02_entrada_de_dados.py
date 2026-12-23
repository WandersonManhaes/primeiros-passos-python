# Ler dados do teclado, converter os tipos e montar uma frase.

nome = input("Nome: ")
cidade = input("Cidade: ")

# input() sempre devolve texto; int() converte para número inteiro.
idade = int(input("Idade: "))

print(f"Olá, {nome}! Você mora em {cidade} e tem {idade} anos.")
print(f"Daqui a 10 anos você terá {idade + 10} anos.")
