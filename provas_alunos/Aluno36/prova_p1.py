"""
Prova P1 - Tópicos Essenciais para Programação (parte Python)

INSTRUÇÕES
- Responda apenas nos locais indicados (variável `resposta_1` e função `contar_palavras`).
- Não altere o enunciado nem a função `_testes`.
- Para conferir sua solução, execute o arquivo:  python prova_p1.py
- Ao terminar, salve como  prova_p1_SEUNOME.py  e envie o arquivo.
"""

NOME = "Eliana de Sousa Bandeira"       # preencha com seu nome completo
MATRICULA = "2026211510498"  # preencha com sua matrícula


# ---------------------------------------------------------------------------
# QUESTÃO 1
#
# Explique, com suas palavras, a diferença entre os laços `for` e `while`
# em Python. Diga em que situação é mais indicado usar cada um e mostre um
# pequeno trecho de código com um exemplo de cada laço.
# ---------------------------------------------------------------------------

resposta_1 = """
O laço `for` é usado para percorrer uma sequência (lista, string, range etc.).
Ele repete o bloco uma vez para cada item e termina sozinho quando os itens
acabam. Por isso é mais indicado quando sabemos quantas vezes vamos repetir
ou quando queremos passar por todos os elementos de uma coleção.

O laço `while` repete o bloco enquanto uma condição for verdadeira. Quem
controla o fim do laço é o próprio programa, que precisa alterar a condição
em algum momento (senão o laço fica infinito). É mais indicado quando não
sabemos de antemão quantas repetições serão necessárias, por exemplo, pedir
uma entrada até o usuário digitar um valor válido.

Exemplo com for (somar as notas de uma lista):
    notas = [7, 8, 10]
    soma = 0
    for nota in notas:
        soma += nota
    print(soma)  # 25

Exemplo com while (pedir a senha até acertar):
    senha = ""
    while senha != "1234":
        senha = input("Digite a senha: ")
    print("Acesso liberado!")
"""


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

def contar_palavras(texto):
    # 1) Deixa tudo minúsculo para "Sol" e "sol" contarem como a mesma palavra
    texto = texto.lower()

    # 2) Remove os sinais de pontuação
    for sinal in ".,;!?":
        texto = texto.replace(sinal, "")

    # 3) split() sem argumento separa por qualquer quantidade de espaços
    #    e devolve lista vazia se o texto for vazio
    palavras = texto.split()

    # 4) Conta quantas vezes cada palavra aparece
    contagem = {}
    for palavra in palavras:
        contagem[palavra] = contagem.get(palavra, 0) + 1

    return contagem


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
