# O usuário digita o valor do salário;
# O programa calcula o reajuste salarial de cada faixa de salário,
# imprime o percentual, o aumento e o novo salário.


salario = float(input("Digite o salário do funcionário: R$ "))

if salario <= 1000:
    percentual = 20

elif salario <= 1700:
    percentual = 15

elif salario <= 2300:
    percentual = 10

else:
    percentual = 5

aumento = salario * (percentual / 100)
novo_salario = salario + aumento

print(f"\n{'-'*38}")
print(f"  Salário Atual:         R$ {salario:>10.2f}")
print(f"  Percentual:            {percentual:>8}%")
print(f"\n{'-'*38}")
print(f"  Valor do aumento:      R$ {aumento:>10.2f}")
print(f"\n{'-'*38}")
print(f"  Novo Salário:          R$ {novo_salario:>10.2f}")
print(f"\n{'-'*38}")
