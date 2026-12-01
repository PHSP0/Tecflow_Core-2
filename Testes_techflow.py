import unittest
import os
import json
import copy

import utils
import gerenciador_demandas
import integracoes_api


class TestTechFlowCore(unittest.TestCase):

    def setUp(self):
        # Guarda os dados originais para não alterar a base oficial.
        self.demandas_originais = copy.deepcopy(
            gerenciador_demandas.demandas
        )

        self.arquivo_existia = os.path.exists("demandas.json")

        if self.arquivo_existia:
            with open("demandas.json", "rb") as arquivo:
                self.arquivo_original = arquivo.read()

    def tearDown(self):
        # Restaura os dados originais após cada teste.
        gerenciador_demandas.demandas = self.demandas_originais

        if self.arquivo_existia:
            with open("demandas.json", "wb") as arquivo:
                arquivo.write(self.arquivo_original)
        elif os.path.exists("demandas.json"):
            os.remove("demandas.json")

    def test_formatar_cep_valido(self):
        resultado = utils.formatar_cep("01001000")
        self.assertEqual(resultado, "01001-000")

    def test_formatar_cep_invalido(self):
        with self.assertRaises(ValueError):
            utils.formatar_cep("123")

    def test_crud_demandas_persistencia(self):
        id_teste = max(
            (d["id"] for d in gerenciador_demandas.demandas),
            default=0
        ) + 1

        gerenciador_demandas.cadastrar_demanda(
            id_teste,
            "Demanda de Teste",
            "Teste",
            "ALTA",
            "01001-000",
            "São Paulo"
        )

        demanda = next(
            (d for d in gerenciador_demandas.demandas
             if d["id"] == id_teste),
            None
        )

        self.assertIsNotNone(demanda)
        self.assertTrue(os.path.exists("demandas.json"))

        with open("demandas.json", "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        self.assertTrue(
            any(d["id"] == id_teste for d in dados)
        )

        gerenciador_demandas.atualizar_status(
            id_teste,
            "Concluída"
        )

        self.assertEqual(demanda["status"], "Concluída")

        gerenciador_demandas.excluir_demanda(id_teste)

        self.assertFalse(
            any(d["id"] == id_teste
                for d in gerenciador_demandas.demandas)
        )

    def test_calculo_relatorio_sem_erro(self):
        gerenciador_demandas.demandas.clear()

        try:
            gerenciador_demandas.gerar_relatorio_gerencial()
        except Exception as erro:
            self.fail(f"O relatório apresentou erro: {erro}")

    def test_consulta_cep_invalido_seguro(self):
        resultado = integracoes_api.consultar_cep("000")
        self.assertIsNone(resultado)


if __name__ == "__main__":
    unittest.main(verbosity=2)