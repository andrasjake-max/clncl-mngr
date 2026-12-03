# Sistema de Clínicas - INE5605, Trabalho 2

Sistema para gerenciar clínicas: cadastra pacientes, profissionais de saúde,
clínicas e tipos de atendimento, registra atendimentos, procedimentos e
pagamentos, e emite relatórios.

Feito em Python, orientado a objetos, no padrão MVC. Nesta segunda entrega o
sistema ganhou interface gráfica e passou a guardar os dados em arquivo.

## Como rodar

Instale a dependência (FreeSimpleGUI):

```
python -m pip install -r requirements.txt
```

Depois é só iniciar:

```
python main.py
```

Na primeira execução o programa cria os arquivos `.pkl` na pasta de onde foi
chamado. Tudo que for cadastrado fica salvo e volta a aparecer quando o
programa é aberto de novo.

## Testes

```
python -m unittest discover -s tests
```

Os testes cobrem as regras do enunciado (idade do paciente, horário da
clínica, data e valor do pagamento) e o comportamento das telas (conversão
dos campos, cancelamento e listagens).

## Organização do código

| Pasta           | O que tem                                                   |
|-----------------|-------------------------------------------------------------|
| `entidade/`     | As classes do domínio (paciente, clínica, atendimento...)   |
| `limite/`       | As telas                                                    |
| `controle/`     | Os controladores, que ligam telas, entidades e persistência |
| `persistencia/` | Os DAOs, que gravam e leem os arquivos                      |
| `exceptions/`   | As exceções do sistema                                      |
| `tests/`        | Os testes                                                   |
| `UML/`          | Os diagramas de classes                                     |

A tela nunca mexe em entidade: ela só entrega e recebe dicionários, códigos e
CPFs. Quem cria e altera os objetos é o controlador.

## Interface gráfica

Todas as telas herdam de `TelaAbstrata`, que tem o que é comum a elas: o menu
de botões, o formulário com Salvar e Cancelar, a janela de listagem e as
mensagens.

Para alterar ou excluir um registro, o sistema mostra primeiro a lista e
depois pede o CPF ou o código. Em qualquer ponto dá para cancelar; nesse caso
a tela lança `EntradaCancelada`, o controlador trata e volta para o menu sem
mudar nada.

## Persistência

Cada cadastro tem o seu DAO e o seu arquivo:

| DAO                  | Arquivo                 |
|----------------------|-------------------------|
| `PacienteDAO`        | `pacientes.pkl`         |
| `ProfissionalDAO`    | `profissionais.pkl`     |
| `ClinicaDAO`         | `clinicas.pkl`          |
| `TipoAtendimentoDAO` | `tipos_atendimento.pkl` |
| `AtendimentoDAO`     | `atendimentos.pkl`      |
| `PagamentoDAO`       | `pagamentos.pkl`        |

Todos herdam da classe abstrata `DAO`, que mantém os objetos em um dicionário
e grava o arquivo com `pickle` sempre que algo é incluído, alterado ou
excluído. Não existe botão de salvar.

Os procedimentos não têm DAO próprio: como fazem parte do atendimento, são
gravados junto com ele.

O `ControladorSistema` é um Singleton. Quando o programa abre, ele religa os
objetos lidos de arquivos diferentes, para que o paciente de um atendimento
seja o mesmo objeto que está no cadastro de pacientes.

## Diagramas de classes

| Figura                    | O que mostra                                           |
|---------------------------|--------------------------------------------------------|
| `UML/0_visao_geral.png`   | Todas as classes e como se relacionam                  |
| `UML/1_entidades.png`     | As entidades, com atributos, getters e setters         |
| `UML/2_mvc_paciente.png`  | Controlador principal e o controlador, a tela e o DAO de Paciente |
| `UML/3_controladores.png` | Todos os controladores                                 |
| `UML/4_telas.png`         | Todas as telas                                         |
| `UML/5_persistencia.png`  | O `DAO` abstrato e os DAOs de cada cadastro            |
| `UML/6_excecoes.png`      | As exceções                                            |

Nos diagramas, `«get»` e `«set»` indicam getters e setters, `«create»` indica
construtor, itálico indica abstrato e sublinhado indica membro de classe. Os
diagramas da primeira entrega estão em `UML/T1/`.

## Regras de negócio

1. Paciente menor de 18 anos só é atendido se tiver um responsável maior de
   idade.
2. O atendimento precisa caber no horário de funcionamento da clínica.
3. O pagamento tem que ser feito até a data do atendimento.
4. O pagamento pode ser em dinheiro, PIX (com CPF do pagador) ou cartão (com
   número e bandeira).
5. Pode pagar em partes. O sistema calcula quanto falta: valor do atendimento
   mais os procedimentos, menos o que já foi pago.

Além do que o enunciado pede, o sistema também não deixa:

- agendar com um profissional que não está vinculado à clínica;
- marcar dois atendimentos no mesmo horário para o mesmo paciente ou
  profissional;
- excluir um cadastro que está sendo usado em outro registro.

## Conceitos de orientação a objetos

- **Herança e classe abstrata:** `Pessoa` é a base de `Paciente` e
  `ProfissionalSaude`; `Pagamento` é a base dos três tipos de pagamento;
  `TelaAbstrata`, `DAO` e `SistemaException` são as bases das telas, dos DAOs
  e das exceções.
- **Composição:** o atendimento cria seus procedimentos, e eles deixam de
  existir junto com ele.
- **Agregação:** a clínica tem profissionais, mas o profissional existe sem
  ela e pode atender em mais de uma.
- **Associação:** o atendimento aponta para clínica, paciente, profissional e
  tipo; o pagamento aponta para o atendimento; o paciente menor aponta para o
  responsável.
