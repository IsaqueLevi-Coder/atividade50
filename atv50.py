# Leia o nome do aluno e três notas (0–10). Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.
 
aluno = str(input("Digite o nome do aluno: "))
n1 = float(input("Digite a nota1: "))
n2 = float(input("Digite a nota2: "))
n3 = float(input("Digite a nota3: "))
media = (n1+n2+n3)/3

if media >= 7:
    print(f"Nome: {aluno}|Média: {media:.1f}|Situação: Aprovado.")
elif media <= 6.9 and media >= 5:
    print(f"Nome: {aluno}|Média: {media:.1f}|Situação: Recuperação.")
else:
    print(f"Nome: {aluno}|Média: {media:.1f}|Situação: Reprovado.")
