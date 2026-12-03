from abc import ABC, abstractmethod
from datetime import date, datetime, time
from typing import Callable
import FreeSimpleGUI as sg
from exceptions.dado_invalido_exception import DadoInvalidoException

TEMA = "Reddit"
TITULO_SISTEMA = "Sistema de Clinicas"
FONTE_TITULO = ("Helvetica", 18)
FORMATO_DATA = "%d/%m/%Y"
FORMATO_HORA = "%H:%M"


class TelaAbstrata(ABC):
    def __init__(self) -> None:
        sg.ChangeLookAndFeel(TEMA)
        self.__window = None

    @abstractmethod
    def init_components(self) -> None:
        pass

    def define_janela(self, layout: list) -> None:
        self.__window = sg.Window(TITULO_SISTEMA, layout,
                                  default_element_size=(40, 1))

    def open(self) -> tuple:
        button, values = self.__window.Read()
        return button, values

    def close(self) -> None:
        self.__window.Close()

    def tela_opcoes(self) -> int:
        self.init_components()
        button, values = self.open()
        self.close()
        if button is None:
            return 0
        return int(button)

    def monta_menu(self, titulo: str, opcoes: dict[int, str]) -> None:
        layout = [[sg.Text(titulo, font=FONTE_TITULO)],
                  [sg.Text("Escolha sua opcao")]]
        for numero, texto in opcoes.items():
            layout.append([sg.Button(texto, key=str(numero), size=(44, 1))])
        self.define_janela(layout)

    def mostra_mensagem(self, msg: str) -> None:
        sg.Popup(str(msg), title=TITULO_SISTEMA)

    def monta_tabela(self, cabecalho: list[str],
                     linhas: list[list]) -> sg.Table:
        return sg.Table(values=linhas, headings=cabecalho, key="tabela",
                        justification="left", auto_size_columns=True,
                        num_rows=min(max(len(linhas), 5), 15),
                        select_mode=sg.TABLE_SELECT_MODE_BROWSE)

    def mostra_tabela(self, titulo: str, cabecalho: list[str],
                      linhas: list[list]) -> None:
        layout = [[sg.Text(titulo, font=FONTE_TITULO)],
                  [self.monta_tabela(cabecalho, linhas)],
                  [sg.Button("Fechar")]]
        self.define_janela(layout)
        self.open()
        self.close()

    def seleciona_linha(self, titulo: str, cabecalho: list[str],
                        linhas: list[list]) -> int | None:
        layout = [[sg.Text(titulo, font=FONTE_TITULO)],
                  [sg.Text("Selecione uma linha da tabela e confirme")],
                  [self.monta_tabela(cabecalho, linhas)],
                  [sg.Button("Selecionar"), sg.Cancel("Cancelar")]]
        self.define_janela(layout)
        indice = None
        while indice is None:
            button, values = self.open()
            if button in (None, "Cancelar"):
                break
            if values["tabela"]:
                indice = values["tabela"][0]
            else:
                self.mostra_mensagem("Nenhuma linha selecionada!")
        self.close()
        return indice

    def le_formulario(self, titulo: str, campos: list,
                      converte: Callable[[dict], dict]) -> dict | None:
        layout = [[sg.Text(titulo, font=FONTE_TITULO)]] + campos
        layout.append([sg.Submit("Confirmar"), sg.Cancel("Cancelar")])
        self.define_janela(layout)
        dados = None
        while dados is None:
            button, values = self.open()
            if button in (None, "Cancelar"):
                break
            try:
                dados = converte(values)
            except DadoInvalidoException as e:
                self.mostra_mensagem("ATENCAO: {}".format(e))
        self.close()
        return dados

    def linha_campo(self, rotulo: str, *elementos: sg.Element) -> list:
        return [sg.Text(rotulo, size=(30, 1))] + list(elementos)

    def linha_data(self, rotulo: str, chave: str,
                   data: date | None = None) -> list:
        texto = "" if data is None else self.formata_data(data)
        return self.linha_campo(
            rotulo + " (dd/mm/aaaa)",
            sg.InputText(texto, key=chave, size=(12, 1)),
            sg.CalendarButton("Calendario", target=chave,
                              format=FORMATO_DATA))

    def linha_hora(self, rotulo: str, chave: str,
                   hora: time | None = None) -> list:
        texto = "" if hora is None else self.formata_hora(hora)
        return self.linha_campo(rotulo + " (hh:mm)",
                                sg.InputText(texto, key=chave, size=(12, 1)))

    def linha_opcoes(self, rotulo: str, chave: str, opcoes: list[str],
                     atual: str = "") -> list:
        return self.linha_campo(
            rotulo, sg.Combo(opcoes, default_value=atual, key=chave,
                             readonly=True, size=(38, 1)))

    def le_texto(self, valor: str, campo: str,
                 obrigatorio: bool = True) -> str:
        texto = valor.strip()
        if obrigatorio and not texto:
            raise DadoInvalidoException(campo, "campo obrigatorio")
        return texto

    def le_digitos(self, valor: str, campo: str, tamanhos: tuple) -> str:
        digitos = "".join(c for c in valor if c.isdigit())
        if len(digitos) not in tamanhos:
            raise DadoInvalidoException(
                campo, "quantidade de digitos aceita: {}".format(
                    ", ".join(str(t) for t in tamanhos)))
        return digitos

    def le_cpf(self, valor: str, campo: str = "CPF") -> str:
        return self.le_digitos(valor, campo, (11,))

    def le_data(self, valor: str, campo: str) -> date:
        try:
            return datetime.strptime(valor.strip(), FORMATO_DATA).date()
        except ValueError:
            raise DadoInvalidoException(campo, "use o formato dd/mm/aaaa")

    def le_hora(self, valor: str, campo: str) -> time:
        try:
            return datetime.strptime(valor.strip(), FORMATO_HORA).time()
        except ValueError:
            raise DadoInvalidoException(campo, "use o formato hh:mm")

    def le_valor(self, valor: str, campo: str, minimo: float = 0.0) -> float:
        try:
            numero = float(valor.strip().replace(",", "."))
            if numero < minimo:
                raise ValueError
            return round(numero, 2)
        except ValueError:
            raise DadoInvalidoException(
                campo, "digite um numero >= {:.2f}".format(minimo))

    def le_opcao(self, valor: str, campo: str, opcoes: list[str],
                 chaves: list) -> int | str:
        if valor not in opcoes:
            raise DadoInvalidoException(campo, "selecione uma opcao")
        return chaves[opcoes.index(valor)]

    def formata_data(self, data: date) -> str:
        return data.strftime(FORMATO_DATA)

    def formata_hora(self, hora: time) -> str:
        return hora.strftime(FORMATO_HORA)

    def formata_valor(self, valor: float) -> str:
        return "R$ {:.2f}".format(valor)
