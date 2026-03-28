# O programa recebe um número de 1 a 7 e imprime o dia da semana correspondente,
# caso o número for diferente do solicitado aparece a mensagem composta no else.


numero = int(input("Digite um número de 1 a 7: "))

if numero == 1:
    print(f"O dia da semana é: Domingo")

elif numero == 2:
    print(f"O dia da semana é: Segunda-Feira")

elif numero == 3:
    print(f"O dia da semana é: Terça-Feira")

elif numero == 4:
    print(f"O dia da semana é: Quarta-Feira")

elif numero == 5:
    print(f"O dia da semana é: Quinta-Feira")

elif numero == 6:
    print(f"O dia da semana é: Sexta-Feira")

elif numero == 7:
    print(f"O dia da semana é: Sábado")

else:
    print("Opção inválida")
