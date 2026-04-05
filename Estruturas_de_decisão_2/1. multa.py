#O programa recebe uma entrada do usuário, verifica a velocidade
# e se a velocidade excedeu o limite, aplicando-se multa correspondente.
# Usei uma estrutura simples.

velocidade = float(input("digite a velocidade em km/h: "))

limite = 80

if velocidade > 80:
    excesso = velocidade - limite
    multa = excesso * 50

    print(f"Limite = {limite} km/h")
    print(f"Excedeu = {excesso:.0f} km/h")
    print(f"Multa = {multa:.0f} km/h * R$ 50,00")
    print(f"O valor da multa: R$: {multa:.2f}")

else:
    print("Velocidade dentro do limite. Dirija com cuidado!")
