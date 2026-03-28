# O programa verifica o consumo de água em m3 e mostra o valor correspondente em 
# reais, residencia_comercial_industrial, o usuário entra com um valor e o programa verifica a condição.

consumo = float(input("Digite o valor do consumo em m3: "))

if consumo <= 10:
    print("O valor da conta é: R$ 44,95")

if consumo <= 20:
    print("O valor da conta é: R$ 8,75")

if consumo <= 50:
    print("O valor da conta é: R$ 16,76")

if consumo > 50:
    print("O valor da conta é: R$ 17,46")