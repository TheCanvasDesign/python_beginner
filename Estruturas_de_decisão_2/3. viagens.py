#O programa calcula o preço de passagens determinados pela 
# distância percorrida em km.

distancia = float(input("Digite a distância percorrida em km: "))

if distancia <= 200:
    preco = distancia * 0.5

else:
    preco = distancia * 0.45

print("****************")
print(f"A distância é: {distancia:.2f}  km")
print(f"O valor da passagem é: R$ {preco:.2f} ")
print("****************")