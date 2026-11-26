"""
EXERCÍCIO 01: Lista de Monitores
Disciplina: Lógica de Programação com Python

ENUNCIADO:
1. Crie uma lista com o primeiro monitor: "Ryan Mesquita Damasceno".
2. Adicione 2 novos monitores com .append().
3. Demonstre a mutabilidade alterando o nome na posição 0.
4. Imprima a lista final.
"""

# TODO: Desenvolva o algoritmo abaixo:
diretor = ["Ryan Mesquita Damasceno"]
for i in range(2):
    adicionar = str(input("digite o nome do novo diretor: "))
    diretor.append(adicionar)
print("_____monitores adicionados_____")
print(diretor)