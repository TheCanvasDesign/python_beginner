# O programa verifica o consumo de água em m3 e mostra o valor correspondente em 
# reais, residencia social, o usuário entra com um valor e o programa verifica a condição.


consumo = float(input("Digite o valor do consumo em m3: "))

if consumo <= 10:
    print("O valor da conte é: R$ 7,59")

elif consumo <= 20:
    print("O valor da conte é: R$ 1,31")

elif consumo <= 30:
    print("O valor da conte é: R$ 4,64")

elif consumo <= 50:
    print("O valor da conte é: R$ 6,62")

elif consumo > 50:
    print("O valor da conte é: R$ 7,31")
