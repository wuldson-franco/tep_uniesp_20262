"""
Prova P1 - Tópicos Essenciais para Programação (parte Python)

INSTRUÇÕES
- Responda apenas nos locais indicados (variável `resposta_1` e função `alunos_aprovados`).
- Não altere o enunciado nem a função `_testes`.
- Para conferir sua solução, execute o arquivo:  python prova_p1.py
- Ao terminar, salve como  prova_p1_SEUNOME.py  e envie o arquivo.
"""

NOME = "José Carlos Dos Santos Marques"   # preencha com seu nome completo
MATRICULA = "2026211510483"               # preencha com sua matrícula


# ---------------------------------------------------------------------------
# QUESTÃO 1
#
# Explique, com suas palavras, a diferença entre uma LISTA e um DICIONÁRIO
# em Python. Dê um exemplo de situação em que usaria cada um e mostre um
# pequeno trecho de código criando e acessando um elemento de cada estrutura.
# ---------------------------------------------------------------------------

resposta_1 = """
Uma LISTA é uma coleção ordenada de elementos, acessados pela POSIÇÃO
(índice numérico, começando em 0). Pode ter elementos repetidos e é ideal
quando a ordem importa ou quando os itens são do mesmo tipo.
Exemplo de uso: as notas de um aluno, uma fila de tarefas.

    notas = [7.0, 8.5, 9.0]
    print(notas[0])        # 7.0  -> acessa pelo índice

Um DICIONÁRIO é uma coleção de pares CHAVE: VALOR, acessados pela CHAVE
(e não pela posição). As chaves são únicas. É ideal para representar um
registro com campos nomeados ou para buscar algo rapidamente por um
identificador.
Exemplo de uso: os dados de um aluno (nome, matrícula, curso).

    aluno = {"nome": "José", "curso": "SI"}
    print(aluno["nome"])   # José -> acessa pela chave

Resumo: lista = acesso por índice e ordem; dicionário = acesso por chave
com significado.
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
    aprovados = []
    for aluno in alunos:
        notas = aluno["notas"]
        if not notas:  # sem notas: reprovado
            continue
        media = sum(notas) / len(notas)
        if media >= media_minima:
            aprovados.append(aluno["nome"])
    return sorted(aprovados)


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
