# O programa recebe o valor de turno e imprime uma mensagem de saudação.

turno = input("Em que turno você estuda?  (M-Matutino / V-Vespertino / N-noturno)  ")

if turno == "M":
    print("Bom Dia!")
elif turno == "V":
    print("Boa Tarde!")
elif turno == "N":
    print("Boa noite!")
else:
    print("Valor Inválido!")
