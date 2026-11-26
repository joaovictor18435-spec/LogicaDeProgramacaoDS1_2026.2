"""
EXERCÍCIO 05: Matriz Bidimensional Escolar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Crie uma matriz com 3 alunos [nome, nota1, nota2].
Percorra a matriz, calcule a média de cada um e exiba:
"Aluno: [Nome] | Média: [Média] | Situação: [Aprovado / Prova Final]"
(Critério: Média >= 6.0 aprovado).
"""

# TODO: Desenvolva o algoritmo abaixo:
for i in range(3):
    nome = str(input("digite o nome do aluno:"))
    nota1 = float(input("digite a nota um do aluno:"))
    nota2 = float(input("digite a nota dois do aluno:"))
    media_p1 = (nota1+nota2)/2
    media_p2  = []
    while True:
        if media_p1 >=6:
            media_p2.insert(1, "aprovado")
        else:
            media_p2.insert(1, "reprovado")
        break
    print(f"Aluno: {nome} | Média: {media_p1:.2f} | Situação: {media_p2}")














