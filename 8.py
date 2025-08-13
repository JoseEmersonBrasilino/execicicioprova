#Crie um programa que leia três números e imprima o maior entre eles.
# Lê três números do usuário
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

# Verifica o maior usando a função max()
maior = max(num1, num2, num3)

# Exibe o resultado
print(f"O maior número é: {maior}")
