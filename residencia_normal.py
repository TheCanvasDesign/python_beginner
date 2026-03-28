# O programa verifica o consumo de água em m3 e mostra o valor correspondente em 
# reais, residencia normal, o usuário entra com um valor e o programa verifica a condição.


consumo = float(input("Digite o valor do consumo em m3: "))

if consumo <= 10:
    print("O valor da conta é: R$ 22,38")

elif consumo <= 20:
    print("O valor da conta é: R$ 3,50")

elif consumo <= 50:
    print("O valor da conta é: R$ 8,75")

elif consumo > 50:
    print("O valor da conta é: R$ 9,64")