#O programa executa os cálculo das grandezas correspondentes,
#apontando ao funcionário os valores de cada uma.

print("**************************")
print("CÁLCULO DE GRANDEZAS ELÉTRICAS")
print("**************************")
print("1. Tensão (V)")
print("2. Resistência (Ω)")
print("3. Corrente (A)")
print("4. Sair do programa")
print("**************************")

opcao = int(input("Qual grandeza deseja calcular?: "))

if opcao == 1:
    R = float(input("Digite a resistência em: (Ω) "))
    I = float(input("Digite a corrente em: (A) "))
    U = R*I
    print(f"Tensão:  {U:.2f} (V)")

elif opcao == 2:
    U = float(input("Digite a tensão em: (V) "))
    I = float(input("Digite a corrente em: (A) "))
    R = U/I
    print(f"Resistência:  {R:.2f} (Ω)")

elif opcao == 3:
    U = float(input("Digite a tensão em: (V) "))
    R = float(input("Digite a resistência em: (Ω) "))
    I = U/R
    print(f"Corrente:  {I:.2f} (A)")

elif opcao == 4:
    print("Saindo do programa...")

else:
    print("Opção inválida!")