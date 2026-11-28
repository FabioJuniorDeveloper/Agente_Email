# Decisões do projeto

Status: **decidido**, ou **aberto**. O plano completo está em [`plano-de-construcao.md`](plano-de-construcao.md).

## Decididas

| # | Decisão | Quando |
|---|---|---|
| 1 | O projeto fica numa pasta e num repositório separados do Laboratório de Memória | 28/11/2026 |
| 2 | Caixa dos testes: **Gmail pessoal**, pela Gmail API | 28/11/2026 |
| 3 | O Outlook da faculdade foi tentado e descartado: o Azure CLI não pode receber a permissão de e-mail (veja [`fase-01-resultado.md`](fase-01-resultado.md)) | 28/11/2026 |
| 4 | O e-mail do trabalho nunca é usado | 28/11/2026 |
| 5 | **Só ler e relatar** primeiro (`gmail.readonly`). Organizar é uma fase posterior, com permissão e aprovação próprias, só o que for reversível | 28/11/2026 |
| 6 | **Enviar, responder, encaminhar e apagar não existem** como tools | 28/11/2026 |
| 7 | O agente usa **tools próprias de leitura**, não o conector pronto do claude.ai e não o terminal | 28/11/2026 |
| 8 | As tools chegam ao agente por um **servidor MCP** pequeno | 28/11/2026 |
| 9 | Testes com e-mails **inventados**, incluindo um com tentativa de injeção de prompt | 28/11/2026 |
| 10 | Nenhum e-mail real, relatório, token ou credencial entra no Git. As credenciais ficam **fora** da pasta do projeto | 28/11/2026 |

## Em aberto

- **Visibilidade do repositório** no GitHub (privado ou público).
- **Linha `Co-Authored-By`** nas mensagens de commit: manter ou tirar.
- **Permissão da Fase 7** (organizar): qual é a menor permissão do Gmail que basta e como limitar a nossa tool.

## Por que tools próprias, e não o conector pronto

O conector do Gmail do claude.ai oferece tools de enviar, encaminhar e apagar. Seria preciso bloqueá-las uma a uma, e a credencial por trás provavelmente permite mais do que precisamos. Com tools próprias, o agente só conhece as funções que escrevemos, e o código é fixo. É a mesma ideia da aula sobre banco de dados: **tool só de leitura + permissão só de leitura**.

## O que aprendemos de outros projetos e vale aqui

- No Laboratório de Memória, o hook escrito no arquivo do agente funcionou no chat e **não rodou** no Agent SDK. Toda trava deste projeto precisa ser testada no ambiente em que o agente vai rodar de verdade, tentando burlar.
- No teste do Outlook, o token do Azure CLI tinha muita permissão de administração e nenhuma de e-mail. Pedir **só a permissão necessária** é a regra.
