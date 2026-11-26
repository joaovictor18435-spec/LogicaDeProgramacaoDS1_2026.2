"""
EXERCÍCIO 03: Dicionário da Equipe EcoRadar
Disciplina: Lógica de Programação com Python

ENUNCIADO:
Estruture um dicionário com 3 membros (matrícula -> cargo).
Leia uma matrícula via terminal e exiba a função correspondente cadastrada.
"""

# TODO: Desenvolva o algoritmo abaixo:
equipe_ecoradar = {
    "101": "Analista Ambiental",
    "102": "Engenheiro de Dados",
    "103": "Coordenador de Campo"
}

# Leitura da matrícula via terminal
matricula = input("Digite a matrícula do membro: ").strip()

# Exibição do cargo correspondente
if matricula in equipe_ecoradar:
    print(f"Cargo: {equipe_ecoradar[matricula]}")
else:
    print("Matrícula não encontrada.")