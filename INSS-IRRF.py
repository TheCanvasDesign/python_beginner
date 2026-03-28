# O programa calcula os descontos e deducões dos impostos INSS e IRRF,
# o usuário entra com o valor do salário e o programa imprime o salário bruto,
# o desconto INSS, o desconto IRRF e entrega o resultado do salário líquido.


salario = float(input("Digite o valor do salário (R$): "))

#INSS
if salario <= 1621.00:
    percentual_inss = 7.5
elif salario <= 2902.84:
    percentual_inss = 9.0
elif salario <= 4354.27:
    percentual_inss = 12.0
else:
    percentual_inss = 14.0

desconto_inss = salario * (percentual_inss / 100)
salario_base_irrf = salario - desconto_inss  # Base de cálculo do IRRF

#IRRF

if salario_base_irrf <= 2428.80:
    percentual_irrf = 0
    deducao_irrf    = 0

elif salario_base_irrf <= 2826.65:
    percentual_irrf = 7.5
    deducao_irrf    = 182.16

elif salario_base_irrf <= 3751.05:
    percentual_irrf = 15.0
    deducao_irrf    = 394.16

elif salario_base_irrf <= 4664.68:
    percentual_irrf = 22.5
    deducao_irrf    = 675.49

else:
    percentual_irrf = 27.5
    deducao_irrf    = 908.75

desconto_irrf = (salario_base_irrf * (percentual_irrf / 100) - deducao_irrf)
desconto_irrf = max(desconto_irrf, 0) # Garante que não fique negativo

salario_liquido = salario - desconto_inss - desconto_irrf

print(f"\n{'-'*38}") # Imprime uma linha separadora, seguida por uma quebra de linha
print(f"  Salário Bruto:    R$ {salario:>10.2f}")
print(f"  INSS  ({percentual_inss:>4.1f}%):    R$ {desconto_inss:>10.2f}")
print(f"  IRRF  ({percentual_irrf:>4.1f}%):    R$ {desconto_irrf:>10.2f}")
print(f"{'-'*38}")
print(f"  Salário Líquido:  R$ {salario_liquido:>10.2f}")
print(f"{'-'*38}")

