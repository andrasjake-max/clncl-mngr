import unittest
from datetime import date, time
from unittest.mock import Mock, patch

import FreeSimpleGUI as sg

from limite.tela_abstrata import EntradaCancelada
from limite.tela_clinica import TelaClinica
from limite.tela_paciente import TelaPaciente
from limite.tela_sistema import TelaSistema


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
