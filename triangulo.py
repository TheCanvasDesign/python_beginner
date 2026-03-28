#O programa recebe três valores e imprime se é triêngulo e qual o tipo.

a = float(input("Digite o 1º lado do triângulo: "))
b = float(input("Digite o 2º lado do triângulo: "))
c = float(input("Digite o 3º lado do triângulo: "))

if a + b > c and a + c > b and b + c > a:
    print("\nOs valores formam um triângulo")

    if a == b == c:
        print("Tipo: triângulo Equilátero (três lados iguais)")

    elif a==b or a==c or b==c:
        print("Tipo: triângulo Isósceles (dois lados iguais)")

    else:
        print("Tipo: triângulo Escaleno (três lados diferentes)")

else:
    print("\nOs valores não formam um triângulo")







