import os
import tempfile
import unittest
from datetime import date, time
from unittest.mock import Mock, patch

import FreeSimpleGUI as sg

from controle.controlador_sistema import ControladorSistema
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
    def setUp(self) -> None:
        pasta_dados = tempfile.TemporaryDirectory()
        self.addCleanup(pasta_dados.cleanup)
        pasta_original = os.getcwd()
        self.addCleanup(os.chdir, pasta_original)
        os.chdir(pasta_dados.name)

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

    @patch("limite.tela_abstrata.sg.Window")
    def test_lista_de_pacientes_usa_uma_janela_com_todos_os_registros(
            self, janela_mock: Mock):
        janela_mock.return_value.read.return_value = (sg.WIN_CLOSED, {})
        TelaPaciente().mostra_pacientes([
            {"nome": "Ana", "cpf": "11111111111", "celular": "48999990000",
             "data_nascimento": date(1990, 5, 20), "idade": 36,
             "responsavel": "-"},
            {"nome": "Bruno", "cpf": "22222222222", "celular": "48988880000",
             "data_nascimento": date(1985, 4, 10), "idade": 41,
             "responsavel": "-"},
        ])

        janela_mock.assert_called_once()
        layout = janela_mock.call_args.args[1]
        texto = layout[0][0].DefaultText
        self.assertIn("Ana", texto)
        self.assertIn("Bruno", texto)
        janela_mock.return_value.read.assert_called_once()

    @patch("limite.tela_abstrata.sg.Window")
    def test_lista_contextual_segue_para_operacao_ao_clicar_proximo(
            self, janela_mock: Mock):
        janela_mock.return_value.read.return_value = ("-PROXIMO-", {})

        continuar = TelaPaciente().mostra_pacientes([], True)

        self.assertTrue(continuar)
        janela_mock.assert_called_once()
        botoes = janela_mock.call_args.args[1][1]
        self.assertEqual(
            [botao.ButtonText for botao in botoes],
            ["Próximo", "Cancelar"])

    @patch("limite.tela_abstrata.sg.Window")
    def test_cancelar_lista_contextual_nao_continua_operacao(
            self, janela_mock: Mock):
        janela_mock.return_value.read.return_value = ("-CANCELAR-", {})

        self.assertFalse(TelaClinica().mostra_clinicas([], True))

    @patch("limite.tela_abstrata.sg.Window")
    def test_lista_de_clinicas_usa_uma_janela_com_todos_os_registros(
            self, janela_mock: Mock):
        janela_mock.return_value.read.return_value = (sg.WIN_CLOSED, {})
        TelaClinica().mostra_clinicas([
            {"codigo": 1, "nome": "Centro", "cidade": "Florianópolis",
             "descricao": "", "horario_abertura": time(8, 0),
             "horario_fechamento": time(18, 0), "profissionais": []},
            {"codigo": 2, "nome": "Norte", "cidade": "Joinville",
             "descricao": "Unidade norte", "horario_abertura": time(9, 0),
             "horario_fechamento": time(17, 0), "profissionais": ["Ana"]},
        ])

        janela_mock.assert_called_once()
        layout = janela_mock.call_args.args[1]
        texto = layout[0][0].DefaultText
        self.assertIn("Centro", texto)
        self.assertIn("Norte", texto)
        janela_mock.return_value.read.assert_called_once()

    def test_cancelar_listagem_interrompe_alteracao_de_paciente(self):
        sistema = ControladorSistema()
        controlador = sistema.controlador_pacientes
        dados_paciente = {
            "nome": "Ana",
            "celular": "48999990000",
            "cpf": "11111111111",
            "data_nascimento": date(1990, 5, 20),
        }
        with patch.object(TelaPaciente, "pega_dados_paciente",
                          return_value=dados_paciente), \
                patch.object(TelaPaciente, "mostra_mensagem"):
            controlador.incluir_paciente()

        with patch.object(controlador, "lista_pacientes",
                          return_value=False), \
                patch.object(TelaPaciente, "seleciona_paciente") as seleciona:
            with self.assertRaises(EntradaCancelada):
                controlador.alterar_paciente()

        seleciona.assert_not_called()
