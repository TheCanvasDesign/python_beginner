#O programa recebe um número inteiro e usa uma estrutura de repetição
# calculando assim os valores da tabuada.
# Decidi usar o "while" devido a simplicidade e facilidade que essa
#estrutura entrega.
numero = int(input("Informe o número da tabuada: "))

i = 1

while i <= 10:
    print(f"{i}  x  {numero} = {i * numero}")
    i += 1

