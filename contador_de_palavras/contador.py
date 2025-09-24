import re
from collections import Counter

def lerArquivo(caminho):
    """
    Lê o conteúdo de um arquivo de texto.
    Retorna o conteúdo como string.
    """
    try:
        with open(caminho, 'r', encoding='utf-8') as arquivo:
            return arquivo.read()
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        exit(1)

def separarPalavras(texto):
    """
    Separa o texto em palavras, ignorando maiúsculas/minúsculas.
    Retorna uma lista de palavras.
    """
    return re.findall(r'\w+', texto.lower())

def contarPalavras(listaPalavras):
    """
    Conta o número total de palavras.
    """
    return len(listaPalavras)

def palavrasMaisFrequentes(listaPalavras, quantidade=10):
    """
    Retorna as n palavras mais frequentes e suas contagens.
    """
    contadorPalavras = Counter(listaPalavras)
    return contadorPalavras.most_common(quantidade)

def main():
    caminhoArquivo = input("Digite o caminho para o arquivo de texto: ")
    conteudoArquivo = lerArquivo(caminhoArquivo)
    listaPalavras = separarPalavras(conteudoArquivo)
    totalPalavras = contarPalavras(listaPalavras)
    print(f"O arquivo contém {totalPalavras} palavras.")
    maisFrequentes = palavrasMaisFrequentes(listaPalavras, 10)
    print("As 10 palavras mais frequentes são:")
    for palavra, frequencia in maisFrequentes:
        print(f"{palavra}: {frequencia}")

if __name__ == "__main__":
    main()