from abc import ABC, abstractmethod
from datetime import date, datetime, time
from typing import Callable

import FreeSimpleGUI as sg


class EntradaCancelada(Exception):
    pass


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
            normalizadores: dict[str, Callable[[str], object]] | None = None
    ) -> dict:
        layout = [[sg.Text(titulo, font=("Arial", 14, "bold"))]]
        for chave, rotulo, _ in campos:
            layout.append([sg.Text(rotulo, size=(24, 1)),
                           sg.Input(key=chave, size=(32, 1))])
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
        return valor or ""

    def le_num_inteiro(self, mensagem: str = " ",
                       ints_validos: list[int] | None = None) -> int:
        while True:
            valor_lido = self._le_texto_popup(mensagem)
            try:
                valor_int = int(valor_lido)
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
            valor_lido = self._le_texto_popup(mensagem).strip().replace(",", ".")
            try:
                valor = float(valor_lido)
                if valor < minimo:
                    raise ValueError
                return round(valor, 2)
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
            digitos = "".join(c for c in texto if c.isdigit())
            if len(digitos) in tamanhos:
                return digitos
            sg.popup_error(
                "Quantidade de dígitos aceita: {}".format(
                    ", ".join(str(t) for t in tamanhos)),
                title="Entrada inválida")

    def le_cpf(self, mensagem: str = "CPF: ") -> str:
        return self.le_digitos(mensagem, (11,))

    def le_data(self, mensagem: str) -> date:
        while True:
            texto = self._le_texto_popup(mensagem + " (dd/mm/aaaa): ").strip()
            try:
                return datetime.strptime(texto, "%d/%m/%Y").date()
            except ValueError:
                sg.popup_error("Use o formato dd/mm/aaaa.", title="Data inválida")

    def le_hora(self, mensagem: str) -> time:
        while True:
            texto = self._le_texto_popup(mensagem + " (hh:mm): ").strip()
            try:
                return datetime.strptime(texto, "%H:%M").time()
            except ValueError:
                sg.popup_error("Use o formato hh:mm.", title="Horário inválido")

    def le_sim_nao(self, mensagem: str) -> bool:
        while True:
            resposta = sg.popup_yes_no(mensagem, title="Confirmação")
            if resposta in ("Yes", "No"):
                return resposta == "Yes"
            sg.popup_error("Selecione Sim ou Não.", title="Confirmação")

    def mostra_mensagem(self, msg: str) -> None:
        sg.popup(str(msg), title="Sistema de Clínicas")

    def formata_data(self, data: date) -> str:
        return data.strftime("%d/%m/%Y")

    def formata_hora(self, hora: time) -> str:
        return hora.strftime("%H:%M")

    def formata_valor(self, valor: float) -> str:
        return "R$ {:.2f}".format(valor)
