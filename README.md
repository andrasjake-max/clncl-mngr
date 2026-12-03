# Sistema de Atendimento em Clinicas - INE5605 Trabalho 2

Sistema orientado a objetos em Python (MVC) para gerenciar clinicas,
pacientes, profissionais de saude, atendimentos, procedimentos e pagamentos,
com interface grafica (FreeSimpleGUI) e persistencia em arquivo (padrao DAO
com `pickle`).

## Como executar

```
pip install FreeSimpleGUI
python main.py
```

Os dados sao gravados em arquivos `.pkl` na pasta em que o sistema e
executado (um arquivo por DAO) e recuperados na proxima execucao.

## Testes

Testes automatizados das 4 regras do enunciado (idade, horario da clinica,
data do pagamento e pagamentos parciais) e da persistencia (gravacao,
recuperacao e religacao das referencias), com `unittest`:

```
python -m unittest -v
```

## Estrutura (MVC)

| Pacote        | Papel                                                            |
|---------------|------------------------------------------------------------------|
| `entidade/`   | Modelo: classes de dominio e validacao dos dados                 |
| `limite/`     | Visao: telas graficas (janelas FreeSimpleGUI)                    |
| `controle/`   | Controladores: regras de negocio, ligam telas e entidades        |
| `exceptions/` | Excecoes do sistema (todas herdam de `SistemaException`)         |
| `persistencia/` | DAOs: `DAO` abstrato + um DAO por entidade gravada em arquivo  |
| `UML/`        | Diagramas de classes UML (fonte `.mmd` + PNG; `T1/` = entrega 1) |

## Interface grafica

Cada tela herda de `TelaAbstrata` e segue o padrao visto em aula:
`init_components()` monta o layout e cria a janela, `open()` le o botao e os
valores, `close()` fecha a janela. O controlador trata o retorno da tela.
As telas so recebem e devolvem dados simples (dicionarios, codigos e CPFs),
nunca entidades.

## Persistencia

`DAO` (abstrata) mantem um cache em dicionario e grava/le o arquivo com
`pickle` (`add`, `update`, `get`, `remove`, `get_all`). Cada controlador de
cadastro possui o seu DAO: `PacienteDAO`, `ProfissionalDAO`, `ClinicaDAO`,
`TipoAtendimentoDAO`, `AtendimentoDAO` (os procedimentos sao gravados junto
com o atendimento, por composicao) e `PagamentoDAO`. Ao iniciar, o
`ControladorSistema` (Singleton) religa as referencias entre os objetos
carregados de arquivos diferentes.

## Diagramas de classes

| Figura                         | Conteudo                                        |
|--------------------------------|-------------------------------------------------|
| `UML/0_visao_geral.png`        | Todas as classes e relacionamentos (sem membros) |
| `UML/1_entidades.png`          | Modelo completo, com getters e setters          |
| `UML/2_mvc_paciente.png`       | Controlador principal + controlador, tela e DAO de Paciente |
| `UML/3_controladores.png`      | Todos os controladores                          |
| `UML/4_telas.png`              | Todas as telas                                  |
| `UML/5_persistencia.png`       | DAO abstrato e DAOs concretos                   |
| `UML/6_excecoes.png`           | Excecoes do sistema                             |

Nos diagramas, `«get»` e `«set»` marcam os getters e setters (`@property`),
`«create»` os construtores, italico = abstrato e sublinhado = de classe.

## Conceitos de OO usados

- **Heranca + classe abstrata:** `Pessoa` -> `Paciente`, `ProfissionalSaude`;
  `Pagamento` -> `PagamentoDinheiro`, `PagamentoPix`, `PagamentoCartao`;
  `TelaAbstrata` -> todas as telas; `SistemaException` -> excecoes do sistema.
- **Composicao:** `Atendimento` <>-- `Procedimento` (o procedimento e criado pelo
  atendimento e excluido junto com ele).
- **Agregacao:** `Clinica` <>-- `ProfissionalSaude` (o profissional existe sem
  a clinica e pode atender em varias).
- **Associacao:** `Atendimento` -> `Clinica`, `Paciente`, `ProfissionalSaude`,
  `TipoAtendimento`; `Pagamento` -> `Atendimento`; `Paciente` -> responsavel.

## Regras de negocio implementadas

1. Paciente menor de 18 anos so e atendido se tiver responsavel maior de idade.
2. Atendimento deve estar dentro do horario de funcionamento da clinica.
3. Pagamento deve ser feito ate a data do atendimento.
4. Pagamento em dinheiro, PIX (CPF do pagador) ou cartao (numero e bandeira).
5. Pagamentos parciais permitidos; o valor restante e calculado
   (valor do atendimento + custo dos procedimentos - total pago).
6. Extras: profissional precisa estar vinculado a clinica; sem conflito de
   horario para profissional/paciente; nao exclui registros em uso.
