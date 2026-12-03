from typing import TYPE_CHECKING
from limite.tela_atendimento import TelaAtendimento
from entidade.atendimento import Atendimento
from entidade.pessoa import Pessoa
from entidade.clinica import Clinica
from persistencia.atendimento_dao import AtendimentoDAO
from exceptions.sistema_exception import SistemaException
from exceptions.registro_nao_encontrado_exception import \
    RegistroNaoEncontradoException
from exceptions.lista_vazia_exception import ListaVaziaException
from exceptions.registro_em_uso_exception import RegistroEmUsoException
from exceptions.horario_invalido_exception import HorarioInvalidoException
from exceptions.conflito_horario_exception import ConflitoHorarioException
from exceptions.paciente_menor_idade_exception import \
    PacienteMenorIdadeException
from exceptions.profissional_nao_vinculado_exception import \
    ProfissionalNaoVinculadoException
from exceptions.pagamento_invalido_exception import \
    PagamentoInvalidoException

if TYPE_CHECKING:
    from controle.controlador_sistema import ControladorSistema


class ControladorAtendimentos:

    def __init__(self, controlador_sistema: "ControladorSistema") -> None:
        self.__atendimento_dao = AtendimentoDAO()
        self.__tela_atendimento = TelaAtendimento()
        self.__controlador_sistema = controlador_sistema
        self.__proximo_codigo = 1 + max(
            [atendimento.codigo for atendimento in self.atendimentos],
            default=0)

    @property
    def atendimentos(self) -> list[Atendimento]:
        return self.__atendimento_dao.get_all()

    def pega_atendimento_por_codigo(self, codigo: int) -> Atendimento | None:
        return self.__atendimento_dao.get(codigo)

    def atendimentos_da_clinica(self, clinica: Clinica) -> list[Atendimento]:
        return [a for a in self.atendimentos if a.clinica is clinica]

    def atendimentos_da_pessoa(self, pessoa: Pessoa) -> list[Atendimento]:
        return [a for a in self.atendimentos
                if a.paciente is pessoa or a.profissional is pessoa
                or any(p.profissional is pessoa for p in a.procedimentos)]

    def salva_atendimento(self, atendimento: Atendimento) -> None:
        self.__atendimento_dao.update(atendimento)

    def salva_atendimentos(self) -> None:
        for atendimento in self.atendimentos:
            self.__atendimento_dao.update(atendimento)

    def reconecta_cadastros(self) -> None:
        sistema = self.__controlador_sistema
        profissionais = sistema.controlador_profissionais
        for atendimento in self.atendimentos:
            clinica = sistema.controlador_clinicas.pega_clinica_por_codigo(
                atendimento.clinica.codigo)
            if clinica is not None:
                atendimento.clinica = clinica
            paciente = sistema.controlador_pacientes.pega_paciente_por_cpf(
                atendimento.paciente.cpf)
            if paciente is not None:
                atendimento.paciente = paciente
            profissional = profissionais.pega_profissional_por_cpf(
                atendimento.profissional.cpf)
            if profissional is not None:
                atendimento.profissional = profissional
            tipo = sistema.controlador_tipos_atendimento \
                .pega_tipo_por_codigo(atendimento.tipo.codigo)
            if tipo is not None:
                atendimento.tipo = tipo
            for procedimento in atendimento.procedimentos:
                profissional = profissionais.pega_profissional_por_cpf(
                    procedimento.profissional.cpf)
                if profissional is not None:
                    procedimento.profissional = profissional

    def dados_atendimentos(self) -> list[dict]:
        pagamentos = self.__controlador_sistema.controlador_pagamentos
        return [{"codigo": atendimento.codigo,
                 "clinica": atendimento.clinica.nome,
                 "paciente": "{} (CPF {})".format(
                     atendimento.paciente.nome, atendimento.paciente.cpf),
                 "profissional": "{} - {}".format(
                     atendimento.profissional.nome,
                     atendimento.profissional.especialidade),
                 "tipo": atendimento.tipo.nome,
                 "data": atendimento.data,
                 "hora_inicio": atendimento.hora_inicio,
                 "hora_fim": atendimento.hora_fim,
                 "valor": atendimento.valor,
                 "qtd_procedimentos": len(atendimento.procedimentos),
                 "valor_total": atendimento.valor_total(),
                 "valor_restante": pagamentos.valor_restante(atendimento)}
                for atendimento in self.atendimentos]

    def __seleciona_atendimento(self) -> Atendimento | None:
        if not self.atendimentos:
            raise ListaVaziaException("atendimento")
        codigo = self.__tela_atendimento.seleciona_atendimento(
            self.dados_atendimentos())
        if codigo is None:
            return None
        atendimento = self.pega_atendimento_por_codigo(codigo)
        if atendimento is None:
            raise RegistroNaoEncontradoException("Atendimento", codigo)
        return atendimento

    def __pega_dados_atendimento(
            self, dados_atuais: dict | None = None) -> dict | None:
        sistema = self.__controlador_sistema
        if not sistema.controlador_clinicas.clinicas:
            raise ListaVaziaException("clinica")
        if not sistema.controlador_pacientes.pacientes:
            raise ListaVaziaException("paciente")
        if not sistema.controlador_profissionais.profissionais:
            raise ListaVaziaException("profissional")
        if not sistema.controlador_tipos_atendimento.tipos:
            raise ListaVaziaException("tipo de atendimento")
        return self.__tela_atendimento.pega_dados_atendimento(
            sistema.controlador_clinicas.dados_clinicas(),
            [{"nome": p.nome, "cpf": p.cpf}
             for p in sistema.controlador_pacientes.pacientes],
            sistema.controlador_profissionais.dados_profissionais(),
            sistema.controlador_tipos_atendimento.dados_tipos(),
            dados_atuais)

    def __busca_cadastros(self, dados_atendimento: dict) -> dict:
        sistema = self.__controlador_sistema
        clinica = sistema.controlador_clinicas.pega_clinica_por_codigo(
            dados_atendimento["codigo_clinica"])
        if clinica is None:
            raise RegistroNaoEncontradoException(
                "Clinica", dados_atendimento["codigo_clinica"])
        paciente = sistema.controlador_pacientes.pega_paciente_por_cpf(
            dados_atendimento["cpf_paciente"])
        if paciente is None:
            raise RegistroNaoEncontradoException(
                "Paciente", dados_atendimento["cpf_paciente"])
        profissional = sistema.controlador_profissionais \
            .pega_profissional_por_cpf(dados_atendimento["cpf_profissional"])
        if profissional is None:
            raise RegistroNaoEncontradoException(
                "Profissional", dados_atendimento["cpf_profissional"])
        tipo = sistema.controlador_tipos_atendimento.pega_tipo_por_codigo(
            dados_atendimento["codigo_tipo"])
        if tipo is None:
            raise RegistroNaoEncontradoException(
                "Tipo de atendimento", dados_atendimento["codigo_tipo"])
        return {"clinica": clinica, "paciente": paciente,
                "profissional": profissional, "tipo": tipo}

    def __valida_regras(self, cadastros: dict, dados_atendimento: dict,
                        ignorar: Atendimento | None = None) -> None:
        clinica = cadastros["clinica"]
        paciente = cadastros["paciente"]
        profissional = cadastros["profissional"]
        data = dados_atendimento["data"]
        inicio = dados_atendimento["hora_inicio"]
        fim = dados_atendimento["hora_fim"]
        if inicio >= fim:
            raise HorarioInvalidoException("inicio deve ser antes do fim")
        if not clinica.funciona_entre(inicio, fim):
            raise HorarioInvalidoException(
                "a clinica {} funciona das {} as {}".format(
                    clinica.nome, clinica.horario_abertura.strftime("%H:%M"),
                    clinica.horario_fechamento.strftime("%H:%M")))
        if not paciente.pode_ser_atendido_em(data):
            raise PacienteMenorIdadeException(paciente.nome,
                                              paciente.idade_em(data))
        if not clinica.possui_profissional(profissional):
            raise ProfissionalNaoVinculadoException(profissional.nome,
                                                    clinica.nome)
        for outro in self.atendimentos:
            if outro is ignorar or not outro.conflita_com(data, inicio, fim):
                continue
            if outro.profissional is profissional:
                raise ConflitoHorarioException(profissional.nome, data,
                                               outro.hora_inicio,
                                               outro.hora_fim)
            if outro.paciente is paciente:
                raise ConflitoHorarioException(paciente.nome, data,
                                               outro.hora_inicio,
                                               outro.hora_fim)

    def incluir_atendimento(self) -> None:
        try:
            dados_atendimento = self.__pega_dados_atendimento()
            if dados_atendimento is None:
                return
            cadastros = self.__busca_cadastros(dados_atendimento)
            self.__valida_regras(cadastros, dados_atendimento)
            atendimento = Atendimento(
                self.__proximo_codigo, cadastros["clinica"],
                cadastros["paciente"], cadastros["profissional"],
                cadastros["tipo"], dados_atendimento["data"],
                dados_atendimento["hora_inicio"],
                dados_atendimento["hora_fim"], dados_atendimento["valor"])
            self.__atendimento_dao.add(atendimento)
            self.__proximo_codigo += 1
            self.__tela_atendimento.mostra_mensagem(
                "Atendimento agendado com codigo {}!".format(
                    atendimento.codigo))
        except SistemaException as e:
            self.__tela_atendimento.mostra_mensagem("ATENCAO: {}".format(e))

    def alterar_atendimento(self) -> None:
        try:
            atendimento = self.__seleciona_atendimento()
            if atendimento is None:
                return
            novos_dados = self.__pega_dados_atendimento({
                "codigo_clinica": atendimento.clinica.codigo,
                "cpf_paciente": atendimento.paciente.cpf,
                "cpf_profissional": atendimento.profissional.cpf,
                "codigo_tipo": atendimento.tipo.codigo,
                "data": atendimento.data,
                "hora_inicio": atendimento.hora_inicio,
                "hora_fim": atendimento.hora_fim,
                "valor": "{:.2f}".format(atendimento.valor)})
            if novos_dados is None:
                return
            cadastros = self.__busca_cadastros(novos_dados)
            self.__valida_regras(cadastros, novos_dados, ignorar=atendimento)
            pagamentos = self.__controlador_sistema.controlador_pagamentos \
                .pagamentos_do_atendimento(atendimento)
            if any(p.data > novos_dados["data"] for p in pagamentos):
                raise PagamentoInvalidoException(
                    "ha pagamentos com data posterior a nova data do "
                    "atendimento")
            novo_total = novos_dados["valor"] + sum(
                p.custo for p in atendimento.procedimentos)
            if sum(p.valor_pago for p in pagamentos) > novo_total:
                raise PagamentoInvalidoException(
                    "o valor ja pago seria maior que o novo valor total")
            atendimento.define_horario(novos_dados["data"],
                                       novos_dados["hora_inicio"],
                                       novos_dados["hora_fim"])
            atendimento.valor = novos_dados["valor"]
            atendimento.clinica = cadastros["clinica"]
            atendimento.paciente = cadastros["paciente"]
            atendimento.profissional = cadastros["profissional"]
            atendimento.tipo = cadastros["tipo"]
            self.__atendimento_dao.update(atendimento)
            self.__tela_atendimento.mostra_mensagem("Atendimento alterado!")
        except SistemaException as e:
            self.__tela_atendimento.mostra_mensagem("ATENCAO: {}".format(e))

    def lista_atendimentos(self) -> None:
        try:
            if not self.atendimentos:
                raise ListaVaziaException("atendimento")
            self.__tela_atendimento.mostra_atendimentos(
                self.dados_atendimentos())
        except ListaVaziaException as e:
            self.__tela_atendimento.mostra_mensagem(e)

    def excluir_atendimento(self) -> None:
        try:
            atendimento = self.__seleciona_atendimento()
            if atendimento is None:
                return
            pagamentos = self.__controlador_sistema.controlador_pagamentos
            if pagamentos.pagamentos_do_atendimento(atendimento):
                raise RegistroEmUsoException(
                    "Atendimento", "possui pagamentos registrados")
            self.__atendimento_dao.remove(atendimento.codigo)
            self.__tela_atendimento.mostra_mensagem(
                "Atendimento e seus procedimentos excluidos!")
        except SistemaException as e:
            self.__tela_atendimento.mostra_mensagem("ATENCAO: {}".format(e))

    def retornar(self) -> None:
        self.__controlador_sistema.abre_tela()

    def abre_tela(self) -> None:
        lista_opcoes = {1: self.incluir_atendimento,
                        2: self.alterar_atendimento,
                        3: self.lista_atendimentos,
                        4: self.excluir_atendimento,
                        0: self.retornar}

        continua = True
        while continua:
            lista_opcoes[self.__tela_atendimento.tela_opcoes()]()
