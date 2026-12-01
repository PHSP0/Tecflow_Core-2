import json
import csv

def salvar_demandas():
    """Salva todas as demandas no arquivo JSON."""
    with open("demandas.json", "w", encoding="utf-8") as arquivo:
        json.dump(demandas, arquivo, ensure_ascii=False, indent=4)


def carregar_demandas():
    """Carrega as demandas salvas no arquivo JSON."""
    try:
        with open("demandas.json", "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

demandas = carregar_demandas()


def cadastrar_demanda(id_demanda, titulo, solicitante, prioridade, cep="", cidade=""):
    """Cadastra uma nova demanda."""
    if not titulo.strip() or not solicitante.strip():
        print("Campos obrigatórios vazios!")
        return

    for d in demandas:
        if d["id"] == id_demanda:
            print("ID já cadastrado!")
            return

    demandas.append({
        "id": id_demanda,
        "titulo": titulo,
        "solicitante": solicitante,
        "prioridade": prioridade,
        "cep": cep,
        "cidade": cidade,
        "status": "Aberta"
    })

    salvar_demandas()
    print("Cadastrado com sucesso!")


def listar_demandas():
    """Mostra todas as demandas cadastradas."""
    if not demandas:
        print("Nenhuma demanda cadastrada!")
        return

    for d in demandas:
        print(d)


def buscar_demanda(termo):
    """Busca uma demanda pelo ID ou título."""
    for d in demandas:
        if str(d["id"]) == str(termo) or str(termo).lower() in d["titulo"].lower():
            print(d)
            return d

    print("Não encontrada!")


def atualizar_status(id_demanda, novo_status):
    """Atualiza o status de uma demanda."""
    for d in demandas:
        if d["id"] == id_demanda:
            d["status"] = novo_status
            salvar_demandas()
            print("Status atualizado!")
            return

    print("Não encontrada!")


def excluir_demanda(id_demanda):
    """Exclui uma demanda pelo ID."""
    for d in demandas:
        if d["id"] == id_demanda:
            demandas.remove(d)
            salvar_demandas()
            print("Demanda excluída!")
            return

    print("Não encontrada!")


def gerar_relatorio_gerencial():
    """Gera um resumo das demandas cadastradas."""

    total = len(demandas)

    print("\n===== RELATÓRIO GERENCIAL =====")
    print("Total de demandas:", total)

    status_contagem = {}
    prioridade_contagem = {
        "ALTA": 0,
        "MEDIA": 0,
        "BAIXA": 0
    }

    for d in demandas:
        status = d["status"]
        prioridade = d["prioridade"]

        status_contagem[status] = status_contagem.get(status, 0) + 1

        if prioridade in prioridade_contagem:
            prioridade_contagem[prioridade] += 1

    print("\nDemandas por status:")
    for status, quantidade in status_contagem.items():
        print(f"{status}: {quantidade}")

    print("\nDemandas por prioridade:")
    for prioridade, quantidade in prioridade_contagem.items():
        print(f"{prioridade}: {quantidade}")

    concluidas = status_contagem.get("Concluída", 0)

    if total > 0:
        percentual = (concluidas / total) * 100
    else:
        percentual = 0

    print(f"\nPercentual de conclusão: {percentual:.2f}%")


def exportar_para_csv(nome_arquivo="relatorio_demandas.csv"):
    """Exporta todas as demandas para um arquivo CSV."""

    colunas = [
        "id",
        "titulo",
        "solicitante",
        "prioridade",
        "cep",
        "cidade",
        "status"
    ]

    with open(nome_arquivo, "w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.DictWriter(
            arquivo,
            fieldnames=colunas,
            delimiter=";"
        )

        escritor.writeheader()
        escritor.writerows(demandas)

    print(f"Relatório exportado com sucesso: {nome_arquivo}")