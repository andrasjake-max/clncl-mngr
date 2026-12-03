from abc import ABC, abstractmethod
from datetime import date, datetime, time
from typing import Callable

import FreeSimpleGUI as sg

from exceptions.entrada_cancelada_exception import EntradaCancelada


class TelaAbstrata(ABC):
    @abstractmethod
    def tela_opcoes(self) -> int:
        pass

    def menu(self, titulo: str, opcoes: list[tuple[int, str]]) -> int:
        layout = [[sg.Text(titulo, font=("Arial", 16, "bold"))]]
        layout.extend([[sg.Button(rotulo, key=opcao, size=(34, 1))]
                       for opcao, rotulo in opcoes])
        janela = sg.Window(titulo, layout, modal=True, element_justification="c")
        try:
            evento, _ = janela.read()
        finally:
            janela.close()
        if evento in (sg.WIN_CLOSED, None):
            return 0
        return int(evento)

    def formulario(
            self, titulo: str,
            campos: list[tuple[str, str, bool]],
            normalizadores: dict[str, Callable[[str], object]] | None = None,
            opcoes: dict[str, list[str]] | None = None
    ) -> dict:
        layout = [[sg.Text(titulo, font=("Arial", 14, "bold"))]]
        for chave, rotulo, _ in campos:
            if opcoes and chave in opcoes:
                campo = sg.Combo(opcoes[chave], key=chave, readonly=True,
                                 size=(30, 1))
            else:
                campo = sg.Input(key=chave, size=(32, 1))
            layout.append([sg.Text(rotulo, size=(24, 1)), campo])
        layout.append([sg.Button("Salvar", key="-SALVAR-"),
                       sg.Button("Cancelar", key="-CANCELAR-")])
        janela = sg.Window(titulo, layout, modal=True, finalize=True)
        try:
            while True:
                evento, valores = janela.read()
                if evento in (sg.WIN_CLOSED, None, "-CANCELAR-"):
                    raise EntradaCancelada
                if evento != "-SALVAR-":
                    continue
                dados = {}
                try:
                    for chave, rotulo, obrigatorio in campos:
                        valor = valores[chave].strip()
                        if obrigatorio and not valor:
                            raise ValueError("{} é obrigatório.".format(rotulo))
                        normalizador = (normalizadores or {}).get(chave)
                        dados[chave] = (normalizador(valor)
                                        if normalizador and valor
                                        else valor)
                    return dados
                except ValueError as erro:
                    sg.popup_error(str(erro), title="Dados inválidos")
        finally:
            janela.close()

    def _le_texto_popup(self, mensagem: str) -> str:
        valor = sg.popup_get_text(mensagem, title="Entrada")
        if valor is None:
            raise EntradaCancelada
        return valor

    @staticmethod
    def converte_inteiro(valor: str) -> int:
        try:
            return int(valor)
        except ValueError as erro:
            raise ValueError("Informe um número inteiro.") from erro

    @staticmethod
    def converte_valor(valor: str, minimo: float = 0.0) -> float:
        try:
            numero = float(valor.strip().replace(",", "."))
        except ValueError as erro:
            raise ValueError("Informe um valor numérico.") from erro
        if numero < minimo:
            raise ValueError(
                "Informe um número maior ou igual a {:.2f}.".format(minimo))
        return round(numero, 2)

    @staticmethod
    def converte_digitos(valor: str, tamanhos: tuple[int, ...]) -> str:
        digitos = "".join(caractere for caractere in valor
                          if caractere.isdigit())
        if len(digitos) not in tamanhos:
            raise ValueError(
                "Informe {} dígitos.".format(
                    " ou ".join(str(tamanho) for tamanho in tamanhos)))
        return digitos

    @staticmethod
    def converte_data(valor: str) -> date:
        try:
            return datetime.strptime(valor.strip(), "%d/%m/%Y").date()
        except ValueError as erro:
            raise ValueError("Use o formato dd/mm/aaaa.") from erro

    @staticmethod
    def converte_hora(valor: str) -> time:
        try:
            return datetime.strptime(valor.strip(), "%H:%M").time()
        except ValueError as erro:
            raise ValueError("Use o formato hh:mm.") from erro

    def le_num_inteiro(self, mensagem: str = " ",
                       ints_validos: list[int] | None = None) -> int:
        while True:
            valor_lido = self._le_texto_popup(mensagem)
            try:
                valor_int = self.converte_inteiro(valor_lido)
                if ints_validos and valor_int not in ints_validos:
                    raise ValueError
                return valor_int
            except ValueError:
                erro = "Valor incorreto!"
                if ints_validos:
                    erro += "\nValores válidos: {}".format(ints_validos)
                sg.popup_error(erro, title="Entrada inválida")

    def le_valor(self, mensagem: str, minimo: float = 0.0) -> float:
        while True:
            valor_lido = self._le_texto_popup(mensagem)
            try:
                return self.converte_valor(valor_lido, minimo)
            except ValueError:
                sg.popup_error(
                    "Digite um número maior ou igual a {:.2f}.".format(minimo),
                    title="Entrada inválida")

    def le_texto(self, mensagem: str, obrigatorio: bool = True) -> str:
        while True:
            texto = self._le_texto_popup(mensagem).strip()
            if texto or not obrigatorio:
                return texto
            sg.popup_error("Este campo é obrigatório.", title="Entrada inválida")

    def le_digitos(self, mensagem: str, tamanhos: tuple) -> str:
        while True:
            texto = self._le_texto_popup(mensagem)
            try:
                return self.converte_digitos(texto, tamanhos)
            except ValueError as erro:
                sg.popup_error(str(erro), title="Entrada inválida")

    def le_cpf(self, mensagem: str = "CPF: ") -> str:
        return self.le_digitos(mensagem, (11,))

    def le_data(self, mensagem: str) -> date:
        while True:
            texto = self._le_texto_popup(mensagem + " (dd/mm/aaaa): ")
            try:
                return self.converte_data(texto)
            except ValueError as erro:
                sg.popup_error(str(erro), title="Data inválida")

    def le_hora(self, mensagem: str) -> time:
        while True:
            texto = self._le_texto_popup(mensagem + " (hh:mm): ")
            try:
                return self.converte_hora(texto)
            except ValueError as erro:
                sg.popup_error(str(erro), title="Horário inválido")

    def le_sim_nao(self, mensagem: str) -> bool:
        while True:
            resposta = sg.popup_yes_no(mensagem, title="Confirmação")
            if resposta in ("Yes", "No"):
                return resposta == "Yes"
            if resposta is None:
                raise EntradaCancelada
            sg.popup_error("Selecione Sim ou Não.", title="Confirmação")

    def mostra_mensagem(self, msg: str) -> None:
        sg.popup(str(msg), title="Sistema de Clínicas")

    def mostra_lista(self, titulo: str, itens: list[str],
                     continuar_operacao: bool = False) -> bool:
        conteudo = "\n\n".join(itens) if itens else "Nenhum registro."
        botoes = (
            [sg.Button("Próximo", key="-PROXIMO-"),
             sg.Button("Cancelar", key="-CANCELAR-")]
            if continuar_operacao
            else [sg.Button("Fechar", key="-FECHAR-")])
        layout = [
            [sg.Multiline(conteudo, size=(90, 24), disabled=True,
                          expand_x=True, expand_y=True)],
            botoes,
        ]
        janela = sg.Window(titulo, layout, modal=True, resizable=True)
        try:
            evento, _ = janela.read()
        finally:
            janela.close()
        if continuar_operacao:
            return evento == "-PROXIMO-"
        return True

    def formata_data(self, data: date) -> str:
        return data.strftime("%d/%m/%Y")

    def formata_hora(self, hora: time) -> str:
        return hora.strftime("%H:%M")

    def formata_valor(self, valor: float) -> str:
        return "R$ {:.2f}".format(valor)
