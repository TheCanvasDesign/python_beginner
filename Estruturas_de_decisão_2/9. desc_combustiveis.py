# O programa recebe a quantidade de litros, verifica o tipo
# e aplica o desconto equivalente.

litros       = float(input("Digite a quantidade de litros: "))
combustivel  = input("Digite o tipo de combustível (A - Álcool / G - Gasolina): ")

if combustivel == "A":
    preco_litro = 2.89
    if litros <= 20:
        desconto = 3
    else:
        desconto = 5

elif combustivel == "G":
    preco_litro = 4.95
    if litros <= 20:
        desconto = 4
    else:
        desconto = 6

else:
    print("Combustível inválido!")

if combustivel in ("A", "G"):
    valor_bruto = litros * preco_litro
    valor_desconto = valor_bruto * (desconto / 100)
    valor_final = valor_bruto - valor_desconto

print(f"\nLitros:       {litros:.2f} L")
print(f"Preço por litro: R$ {preco_litro:.2f} ")
print(f"Desconto:       {desconto}%")
print(f"Valor bruto:     R$ {valor_bruto:.2f}")
print(f"Valor desconto:  R$ {valor_desconto:.2f}")   
print(f"Valor final:     R$ {valor_final:.2f}")  



