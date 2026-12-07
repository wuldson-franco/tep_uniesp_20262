"""
Prova P1 - Tópicos Essenciais para Programação (parte Python)

INSTRUÇÕES
- Responda apenas nos locais indicados (variável `resposta_1` e função `contar_palavras`).
- Não altere o enunciado nem a função `_testes`.
- Para conferir sua solução, execute o arquivo:  python prova_p1.py
- Ao terminar, salve como  prova_p1_SEUNOME.py  e envie o arquivo.
"""

NOME = "_Andre Vinicius Madruga de Lucena_________________________"       # preencha com seu nome completo
MATRICULA = "____2026211510497______________________"  # preencha com sua matrícula


# ---------------------------------------------------------------------------
# QUESTÃO 1
#
# Explique, com suas palavras, a diferença entre os laços `for` e `while`
# em Python. Diga em que situação é mais indicado usar cada um e mostre um
# pequeno trecho de código com um exemplo de cada laço.
# ---------------------------------------------------------------------------

resposta_1 = """
o laço for e usado quando sabemos quantas vezes repetir uma açao. já owhile e usado quando a repetiçao depende de uma condiçao.


# ---------------------------------------------------------------------------
# PROBLEMA 1
#
# Implemente a função `contar_palavras`, que recebe um texto (string) e
# devolve um dicionário com a quantidade de vezes que cada palavra aparece
# nele.
#
# Exemplo:
#   contar_palavras("Olá, mundo! Olá Python.")
#   -> {"olá": 2, "mundo": 1, "python": 1}
#
# Regras:
#   - A contagem não diferencia maiúsculas de minúsculas ("Sol" e "sol"
#     são a mesma palavra). As chaves do dicionário ficam em minúsculas.
#   - Os sinais de pontuação  . , ; ! ?  não fazem parte das palavras e
#     devem ser ignorados.
#   - Pode haver mais de um espaço entre as palavras.
#   - Se o texto for vazio, devolva um dicionário vazio.
#
# Serão avaliados: a lógica, o tratamento dos casos especiais e a clareza
# do código.
# ---------------------------------------------------------------------------

( 'olá': 2, ' mundo': 1, 'python':) 1


# ---------------------------------------------------------------------------
# TESTES (não altere esta parte)
# ---------------------------------------------------------------------------

def _testes():
    assert contar_palavras("Olá, mundo! Olá Python.") == {"olá": 2, "mundo": 1, "python": 1}, "Falhou: pontuação"
    assert contar_palavras("Sol sol SOL") == {"sol": 3}, "Falhou: maiúsculas e minúsculas"
    assert contar_palavras("a b a, b. a!") == {"a": 3, "b": 2}, "Falhou: contagem"
    assert contar_palavras("muitos    espaços   aqui") == {"muitos": 1, "espaços": 1, "aqui": 1}, "Falhou: espaços repetidos"
    assert contar_palavras("") == {}, "Falhou: texto vazio"
    print("Todos os testes passaram!")


if __name__ == "__main__":
    _testes()
