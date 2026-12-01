"""
Prova P1 - Tópicos Essenciais para Programação (parte Python)

INSTRUÇÕES
- Responda apenas nos locais indicados (variável `resposta_1` e função `alunos_aprovados`).
- Não altere o enunciado nem a função `_testes`.
- Para conferir sua solução, execute o arquivo:  python prova_p1.py
- Ao terminar, salve como  prova_p1_SEUNOME.py  e envie o arquivo.
"""

NOME = "Tiago Maia Porpino"       # preencha com seu nome completo
MATRICULA = "2026211510460"  # preencha com sua matrícula


# ---------------------------------------------------------------------------
# QUESTÃO 1
#
# Explique, com suas palavras, a diferença entre uma LISTA e um DICIONÁRIO
# em Python. Dê um exemplo de situação em que usaria cada um e mostre um
# pequeno trecho de código criando e acessando um elemento de cada estrutura.
# ---------------------------------------------------------------------------

resposta_1 = """
Na lista seria tipo uma fila numerada, acessando os itens pela ordem em que estão

No dicionário, você acessa um valor diretamente pelo nome da chave, independente da posição

Quando usar:

Utilizaria uma lista quando a ordem importa, por exemplo, uma lista de tarefas a serem feitas no dia, ordenando pela prioridade ou urgência.

Utilizaria um dicionário quando a ordem de prioridade por exemplo, não importa, cada dado tem um identificador e eu busco a informação diretamente pelo ID, por exemplo.

Lista:

tarefas = ["Revisar relatório", "Enviar e-mail", "Atualizar planilha"]
print(tarefas[0])

- Aqui, iria imprimir por exemplo, uma lista de tarefas a serem realizadas no dia.

Dicionário:

produto = {
    "nome": "RX 9060 XT",
    "preco": 3699.99,
    "em_estoque": True,
}
print(produto["preco"])
"""


# ---------------------------------------------------------------------------
# PROBLEMA 1
#
# Uma turma é representada por uma lista de dicionários. Cada dicionário
# tem o nome do aluno e a lista com as notas dele:
#
#   alunos = [
#       {"nome": "Carla", "notas": [7.0, 8.0, 9.0]},
#       {"nome": "Bruno", "notas": [5.0, 6.0]},
#   ]
#
# Implemente a função `alunos_aprovados`, que recebe essa lista e uma média
# mínima, e devolve uma lista com os NOMES dos alunos aprovados, em ordem
# alfabética.
#
# Regras:
#   - Um aluno é aprovado se a média aritmética das suas notas for maior
#     ou igual a `media_minima`.
#   - Um aluno sem nenhuma nota (lista vazia) é considerado reprovado.
#   - Se ninguém for aprovado, ou se a lista de alunos estiver vazia,
#     devolva uma lista vazia.
#   - A média mínima padrão é 6.0.
#
# Serão avaliados: a lógica, o tratamento dos casos especiais e a clareza
# do código.
# ---------------------------------------------------------------------------

def alunos_aprovados(alunos, media_minima=6.0):
    # Escreva sua solução aqui, substituindo a linha abaixo.
    aprovados = []

    for aluno in alunos:
        notas = aluno["notas"]

        soma = 0.0
        quantidade = 0
        for nota in notas:
            soma = soma + nota
            quantidade = quantidade + 1

        if quantidade > 0:
            media = soma / quantidade
            if media >= media_minima:
                aprovados.append(aluno["nome"])

    total = 0
    for _ in aprovados:
        total = total + 1

    for i in range(total):
        for j in range(0, total - i - 1):
            if aprovados[j] > aprovados[j + 1]:
                aux = aprovados[j]
                aprovados[j] = aprovados[j + 1]
                aprovados[j + 1] = aux

    return aprovados


# ---------------------------------------------------------------------------
# TESTES (não altere esta parte)
# ---------------------------------------------------------------------------

def _testes():
    alunos = [
        {"nome": "Carla", "notas": [7.0, 8.0, 9.0]},  # média 8.0
        {"nome": "Bruno", "notas": [5.0, 6.0]},       # média 5.5
        {"nome": "Ana", "notas": [6.0, 6.0, 6.0]},    # média 6.0
        {"nome": "Davi", "notas": []},                # sem notas
    ]

    assert alunos_aprovados(alunos) == ["Ana", "Carla"], "Falhou: média mínima padrão"
    assert alunos_aprovados(alunos, media_minima=8.0) == ["Carla"], "Falhou: média mínima 8.0"
    assert alunos_aprovados(alunos, media_minima=9.5) == [], "Falhou: ninguém aprovado"
    assert alunos_aprovados([]) == [], "Falhou: lista de alunos vazia"
    print("Todos os testes passaram!")


if __name__ == "__main__":
    _testes()
