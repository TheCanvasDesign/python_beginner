# O programa recebe dois valores (peso e altura), calcula o IMC e printa o nível
# de classificação de cada tipo de indivíduo.

peso = float(input("Digite o peso em kg: "))
altura = float(input("Digite a altura em metros: "))

imc = peso / (altura * altura)

if imc < 16:
    classificacao = "Magreza grave"

elif imc < 17:
    classificacao = "Magreza moderada"

elif imc < 18.5:
    classificacao = "Magreza leve"

elif imc < 25:
    classificacao = "Saudável"

elif imc < 30:
    classificacao = "Sobrepeso"

elif imc < 35:
    classificacao = "Obesidade grau 1"

elif imc < 40:
    classificacao = "Obesidade grau 2 (severa)"

else:
    classificacao = "Obesidade grau 3 (mórbida)"

print(f"imc: {classificacao} {imc:.2f}")