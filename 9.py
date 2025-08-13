#Faça um programa que leia uma lista de 5 números inteiros digitados pelo usuário e calcule a soma desses números.
# Cria uma lista vazia para armazenar os números
numeros = []

# Lê 5 números do usuário
for i in range(5):
    num = int(input(f"Digite o {i+1}º número inteiro: "))
    numeros.append(num)

# Calcula a soma
soma = sum(numeros)

# Exibe o resultado
print(f"A soma dos números digitados é: {soma}")
