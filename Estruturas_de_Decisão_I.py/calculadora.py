# O programa é ume calculadora, as operações aceitam números com casas decimais,
# usei a função "import math" para aplicar a função de raíz quadrada;

import math

num1 = float(input("Digite o primeiro número: "))

operacao = input("Digite a operação (+,-,*,/,**,sqrt): ")

if operacao != "sqrt":
    num2 = float(input("Digite o segundo número: "))

match operacao:
    case "+":
        res = num1 + num2
    case "-":
        res = num1 - num2
    case "*":
        res = num1 * num2
    case "/":
        res = num1 / num2
    case "**":
        pow (num1, num2)
    case "sqrt":
        res = math.sqrt(num1)
        print(f"Apenas o primeiro número foi usado")

print(f"O resultado é: {res:.2f}")

# Usei a função if isinstance para verificar se o número é par ou ímpar,
# devido ao uso do float nas entradas de usuário.

if isinstance(res, float) and res == int(res):  #Verifica se é um número inteiro.
    if int(res) % 2 == 0:
        print(f"O resultado {int(res)} é par: ")
    else:
        print(f"O resultado {int(res)} é ímpar: ")
else:
    print("O resultado não é um múmero inteiro, não foi possível verificar se é par ou ímpar")

    




       