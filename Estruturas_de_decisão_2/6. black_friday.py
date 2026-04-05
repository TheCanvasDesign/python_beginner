#O programa solicita ao operador de caixa o preço total da venda,
# a forma de pagamento e imprime o valor final a ser pago.

print("=============================================")
print("Código	Condição de Pagamento	Desconto (%)")
print("1 	    À vista (em espécie)    10")
print("2	    Cartão de débito	    5")
print("3	    Cartão de crédito	    3")
print("4	    PIX			    7.5")
print("=============================================")

valor = float(input("Digite o valor do produto em R$: "))
codigo = float(input("Digite o código da tabela de referência: "))

if codigo == 1:
    desconto = 10
elif codigo == 2:
    desconto = 5
elif codigo == 3:
    desconto = 3
elif codigo == 4:
    desconto = 7.5
else:
    desconto = 0


if desconto > 0:
    valor_desconto = valor * (desconto / 100)
    valor_final    = valor - valor_desconto
    print(f"\nValor original:   R$ {valor:.2f}")
    print(f"Desconto ({desconto}%):    R$ {valor_desconto:.2f}")
    print(f"valor final:      R$ {valor_final:.2f}")

else:
    print("Código inválido!")





