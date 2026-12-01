import urllib.request
import urllib.error
import json


def consultar_cep(cep):
    """Consulta um CEP na ViaCEP."""
    cep = "".join(c for c in str(cep) if c.isdigit())

    if len(cep) != 8:
        return None

    url = f"https://viacep.com.br/ws/{cep}/json/"

    try:
        with urllib.request.urlopen(url, timeout=5) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))

        if dados.get("erro"):
            return None

        return dados

    except (
        urllib.error.URLError,
        TimeoutError,
        json.JSONDecodeError,
        KeyError,
        UnicodeDecodeError,
    ):
        print("Aviso: resposta inválida ou sem conexão com ViaCEP.")
        return None


def consultar_cotacao_dolar():
    """Consulta a cotação do dólar."""
    url = "https://economia.awesomeapi.com.br/json/last/USD-BRL"

    try:
        with urllib.request.urlopen(url, timeout=5) as resposta:
            dados = json.loads(resposta.read().decode("utf-8"))

        return float(dados["USDBRL"]["bid"])

    except (
        urllib.error.URLError,
        TimeoutError,
        json.JSONDecodeError,
        KeyError,
        UnicodeDecodeError,
        TypeError,
        ValueError,
    ):
        print("Aviso: não foi possível consultar o dólar.")
        return None
