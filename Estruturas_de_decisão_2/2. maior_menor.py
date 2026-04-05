# O programa recebe 3 entradas de usuário e verifica, omaior, o menor,
# a soma e a média.

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

#maior
if num1 >= num2 and num1 >= num3:
    maior = num1

elif num2 >= num1 and num2 >= num3:
    maior = num2

else:
    maior = num3

#menor

if num1 <= num2 and num1 <= num3:
    menor = num1

elif num2 <= num1 and num2 <= num3:
    menor = num2

else:
    menor = num3

soma = num1 + num2 + num3
media = soma / 3

print("***********")
print(f"Maior   {maior:.0f}")
print(f"Menor   {menor:.0f}")
print(f"Soma    {soma:.0f}")
print(f"Média   {media:.0f}")



