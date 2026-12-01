import os
import re
import unicodedata


def limpar_tela():
    """Limpa o terminal."""
    os.system("cls" if os.name == "nt" else "clear")


def exibir_cabecalho(titulo):
    """Exibe um título formatado."""
    linha = "=" * 50
    print(linha)
    print(titulo.center(50))
    print(linha)


def validar_texto_nao_vazio(mensagem, tamanho_maximo=100):
    """Valida textos vazios, grandes ou com caracteres de controle."""
    while True:
        texto = input(mensagem).strip()

        if not texto:
            print("Campo obrigatório!")
        elif len(texto) > tamanho_maximo:
            print("Texto muito grande! Máximo de 100 caracteres.")
        elif any(unicodedata.category(c) == "Cc" for c in texto):
            print("Caracteres inválidos!")
        else:
            return texto


def validar_prioridade(mensagem):
    """Solicita uma prioridade válida."""
    prioridades = ["ALTA", "MEDIA", "BAIXA"]

    while True:
        prioridade = input(mensagem).strip().upper()

        if prioridade in prioridades:
            return prioridade

        print("Use ALTA, MEDIA ou BAIXA.")


def validar_inteiro(mensagem):
    """Solicita um número inteiro sem interromper o programa."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite apenas números inteiros!")


def formatar_cep(cep):
    """Formata um CEP com oito números."""
    numeros = re.sub(r"\D", "", str(cep))

    if len(numeros) != 8:
        raise ValueError("CEP deve possuir 8 números.")

    return f"{numeros[:5]}-{numeros[5:]}"

def validar_inteiro(mensagem):
    """Solicita um número inteiro válido."""
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite apenas números inteiros!")