import utils
import gerenciador_demandas
import integracoes_api


def cadastrar():
    utils.exibir_cabecalho("CADASTRAR DEMANDA")

    titulo = utils.validar_texto_nao_vazio("Título: ")
    solicitante = utils.validar_texto_nao_vazio("Solicitante: ")
    prioridade = utils.validar_prioridade("Prioridade: ")

    cep = utils.validar_texto_nao_vazio("CEP: ")

    try:
        cep = utils.formatar_cep(cep)
        endereco = integracoes_api.consultar_cep(cep)
        cidade = endereco["localidade"] if endereco else None
    except (ValueError, KeyError, TypeError):
        cidade = None

    if not cidade:
        print("Não foi possível consultar o CEP.")
        cidade = utils.validar_texto_nao_vazio("Informe a cidade: ")

    proximo_id = max(
        (d["id"] for d in gerenciador_demandas.demandas),
        default=0
    ) + 1

    gerenciador_demandas.cadastrar_demanda(
        proximo_id, titulo, solicitante, prioridade, cep, cidade
    )


def main():
    while True:
        utils.exibir_cabecalho("TECHFLOW CORE")

        print("""
1 - Cadastrar Demanda
2 - Listar Demandas
3 - Buscar Demanda
4 - Atualizar Status
5 - Excluir Demanda
6 - Consultar Dólar
7 - Relatório Gerencial
8 - Exportar para CSV
0 - Sair
""")

        opcao = utils.validar_inteiro("Escolha: ")

        if opcao == 1:
            cadastrar()

        elif opcao == 2:
            gerenciador_demandas.listar_demandas()

        elif opcao == 3:
            termo = input("ID ou título: ")
            gerenciador_demandas.buscar_demanda(termo)

        elif opcao == 4:
            id_demanda = utils.validar_inteiro("ID: ")
            status = utils.validar_texto_nao_vazio("Novo status: ")
            gerenciador_demandas.atualizar_status(id_demanda, status)

        elif opcao == 5:
            id_demanda = utils.validar_inteiro("ID: ")
            gerenciador_demandas.excluir_demanda(id_demanda)

        elif opcao == 6:
            cotacao = integracoes_api.consultar_cotacao_dolar()

            if cotacao is not None:
                print(f"Dólar: R$ {cotacao:.2f}")
            else:
                print("Cotação indisponível.")

        elif opcao == 7:
            gerenciador_demandas.gerar_relatorio_gerencial()

        elif opcao == 8:
            gerenciador_demandas.exportar_para_csv()

        elif opcao == 0:
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida!")

        input("\nPressione ENTER para continuar...")


if __name__ == "__main__":
    main()