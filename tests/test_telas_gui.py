import unittest
from datetime import date, time
from unittest.mock import Mock, patch

import FreeSimpleGUI as sg

from exceptions.entrada_cancelada_exception import EntradaCancelada
from limite.tela_atendimento import TelaAtendimento
from limite.tela_clinica import TelaClinica
from limite.tela_pagamento import TelaPagamento
from limite.tela_paciente import TelaPaciente
from limite.tela_procedimento import TelaProcedimento
from limite.tela_profissional import TelaProfissional
from limite.tela_sistema import TelaSistema
from limite.tela_tipo_atendimento import TelaTipoAtendimento


class TestTelasGui(unittest.TestCase):
    @patch("limite.tela_abstrata.sg.Window")
    def test_paciente_normaliza_dados_do_formulario(self, janela_mock: Mock):
        janela = janela_mock.return_value
        janela.read.return_value = ("-SALVAR-", {
            "nome": " Ana ",
            "celular": "(48) 99999-0000",
            "cpf": "111.222.333-44",
            "data_nascimento": "20/05/1990",
        })

        dados = TelaPaciente().pega_dados_paciente()

        self.assertEqual(dados, {
            "nome": "Ana",
            "celular": "48999990000",
            "cpf": "11122233344",
            "data_nascimento": date(1990, 5, 20),
        })
        janela.close.assert_called_once()

    @patch("limite.tela_abstrata.sg.Window")
    def test_clinica_converte_horarios_e_preserva_descricao_vazia(
            self, janela_mock: Mock):
        janela = janela_mock.return_value
        janela.read.return_value = ("-SALVAR-", {
            "nome": "Clínica Central",
            "cidade": "Florianópolis",
            "descricao": "",
            "horario_abertura": "08:00",
            "horario_fechamento": "18:30",
        })

        dados = TelaClinica().pega_dados_clinica()

        self.assertEqual(dados["descricao"], "")
        self.assertEqual(dados["horario_abertura"], time(8, 0))
        self.assertEqual(dados["horario_fechamento"], time(18, 30))

    @patch("limite.tela_abstrata.sg.Window")
    def test_cancelar_formulario_sinaliza_cancelamento(self,
                                                       janela_mock: Mock):
        janela_mock.return_value.read.return_value = ("-CANCELAR-", {})

        with self.assertRaises(EntradaCancelada):
            TelaPaciente().pega_dados_paciente()

        janela_mock.return_value.close.assert_called_once()

    @patch("limite.tela_abstrata.sg.Window")
    def test_fechar_menu_retorna_opcao_de_saida(self, janela_mock: Mock):
        janela_mock.return_value.read.return_value = (sg.WIN_CLOSED, {})

        self.assertEqual(TelaSistema().tela_opcoes(), 0)

    @patch("limite.tela_abstrata.sg.Window")
    def test_atendimento_converte_codigos_data_e_valor(
            self, janela_mock: Mock):
        janela_mock.return_value.read.return_value = ("-SALVAR-", {
            "codigo_clinica": "2",
            "cpf_paciente": "111.222.333-44",
            "cpf_profissional": "555.666.777-88",
            "codigo_tipo": "3",
            "data": "10/11/2026",
            "hora_inicio": "09:30",
            "hora_fim": "10:00",
            "valor": "125,50",
        })

        dados = TelaAtendimento().pega_dados_atendimento()

        self.assertEqual(dados["codigo_clinica"], 2)
        self.assertEqual(dados["codigo_tipo"], 3)
        self.assertEqual(dados["cpf_paciente"], "11122233344")
        self.assertEqual(dados["data"], date(2026, 11, 10))
        self.assertEqual(dados["hora_inicio"], time(9, 30))
        self.assertEqual(dados["valor"], 125.5)

    @patch("limite.tela_abstrata.sg.Window")
    def test_pagamento_pix_coleta_cpf_e_modalidade_do_dominio(
            self, janela_mock: Mock):
        primeira_janela = Mock()
        segunda_janela = Mock()
        primeira_janela.read.return_value = ("-SALVAR-", {
            "codigo_atendimento": "4",
            "data": "10/11/2026",
            "valor_pago": "40,00",
            "modalidade": "PIX",
        })
        segunda_janela.read.return_value = ("-SALVAR-", {
            "cpf_pagador": "111.222.333-44",
        })
        janela_mock.side_effect = [primeira_janela, segunda_janela]

        dados = TelaPagamento().pega_dados_pagamento(("Visa",))

        self.assertEqual(dados["codigo_atendimento"], 4)
        self.assertEqual(dados["valor_pago"], 40.0)
        self.assertEqual(dados["modalidade"], "pix")
        self.assertEqual(dados["cpf_pagador"], "11122233344")

    @patch("limite.tela_abstrata.sg.Window")
    def test_pagamento_cartao_valida_numero_e_bandeira(
            self, janela_mock: Mock):
        primeira_janela = Mock()
        segunda_janela = Mock()
        primeira_janela.read.return_value = ("-SALVAR-", {
            "codigo_atendimento": "4",
            "data": "10/11/2026",
            "valor_pago": "40.00",
            "modalidade": "Cartão de crédito",
        })
        segunda_janela.read.return_value = ("-SALVAR-", {
            "numero_cartao": "4111 1111 1111 1111",
            "bandeira": "Visa",
        })
        janela_mock.side_effect = [primeira_janela, segunda_janela]

        dados = TelaPagamento().pega_dados_pagamento(("Visa", "Mastercard"))

        self.assertEqual(dados["modalidade"], "cartao")
        self.assertEqual(dados["numero_cartao"], "4111111111111111")
        self.assertEqual(dados["bandeira"], "Visa")

    @patch("limite.tela_abstrata.sg.Window")
    def test_formularios_das_demais_telas_preservam_campos(
            self, janela_mock: Mock):
        janela = janela_mock.return_value
        janela.read.side_effect = [
            ("-SALVAR-", {
                "nome": " Ana ",
                "celular": "48 99999-0000",
                "cpf": "111.222.333-44",
                "especialidade": "Dermatologia",
                "registro_profissional": "CRM 123/SC",
            }),
            ("-SALVAR-", {"descricao": " Raio-X ", "custo": "20,50",
                          "cpf_profissional": "555.666.777-88"}),
            ("-SALVAR-", {"nome": "Consulta", "descricao": ""}),
        ]

        profissional = TelaProfissional().pega_dados_profissional()
        procedimento = TelaProcedimento().pega_dados_procedimento()
        tipo = TelaTipoAtendimento().pega_dados_tipo()

        self.assertEqual(profissional["celular"], "48999990000")
        self.assertEqual(profissional["cpf"], "11122233344")
        self.assertEqual(procedimento["descricao"], "Raio-X")
        self.assertEqual(procedimento["custo"], 20.5)
        self.assertEqual(procedimento["cpf_profissional"], "55566677788")
        self.assertEqual(tipo, {"nome": "Consulta", "descricao": ""})

    @patch("limite.tela_abstrata.sg.popup_get_text", return_value=None)
    def test_cancelar_entrada_de_selecao_sinaliza_cancelamento(
            self, popup_mock: Mock):
        with self.assertRaises(EntradaCancelada):
            TelaSistema().le_num_inteiro("Código: ")
        popup_mock.assert_called_once()
