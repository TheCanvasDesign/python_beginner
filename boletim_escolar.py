# O programa recebe 4 valores de notas bimestrais, compara, registra e imprime
# situação do estudante, se aprovado ou reprovado.


nota1 = float(input("Digite a 1ª nota bimestral:  "))
nota2 = float(input("Digite a 2ª nota bimestral:  "))
nota3 = float(input("Digite a 3ª nota bimestral:  "))
nota4 = float(input("Digite a 4ª nota bimestral:  "))

media = (nota1 + nota2 + nota3 + nota4) / 4

if media >= 9.0:
    conceito = "A"

elif media >= 7.5:
    conceito = "B"

elif media >= 6.0:
    conceito = "C"

elif media >= 4.0:
    conceito = "D"

else:
    conceito = "E"

if conceito == "A" or conceito == "B" or conceito == "C":
    situacao = "APROVADO"
else:
    situacao = "REPROVADO"

print(f"\n{'-'*38}") # Imprime uma linha separadora, seguida por uma quebra de linha
print(f"  1ª Nota Bimestral:        {nota1:>8.1f}")
print(f"  2ª Nota Bimestral:        {nota2:>8.1f}")
print(f"  3ª Nota Bimestral:        {nota3:>8.1f}")
print(f"  4ª Nota Bimestral:        {nota4:>8.1f}")
print(f"\n{'-'*38}")
print(f"  Média Final:              {media:>8.1f}")
print(f"  Conceito:                 {conceito:>8}")
print(f"  Situação:                 {situacao:>8}")
print(f"\n{'-'*38}")






