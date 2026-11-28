# Plano de construção

Como o agente de triagem de e-mails vai ser construído, fase por fase. Escrito em 28/11/2026 e atualizado no mesmo dia, depois que o Outlook da faculdade não funcionou (veja [`fase-01-resultado.md`](fase-01-resultado.md)).

## Resumo

Um agente que **lê e-mails e resume**, feito de 3 peças:

```
TOOLS (as mãos)          SKILL (o manual)           AGENTE (quem usa)
listar_emails()    +     triagem-email        →     "triador"
ler_email()              como triar, formato        só tem essas 2 tools,
só leitura, fixas        do resumo, e-mail =        sem terminal
                         dado, nunca ordem
```

## Decisões já tomadas

| Decisão | Escolha |
|---|---|
| Caixa de e-mail dos testes | **Gmail pessoal**, pela Gmail API |
| Outlook da faculdade | Tentado e descartado: o Azure CLI não pode receber a permissão de e-mail |
| E-mail do trabalho | **Nunca** |
| Permissão | **Só leitura** (`gmail.readonly`, aplicada pelo próprio Google). Organizar vem depois, em fase própria, só o que for reversível |
| Como o agente acessa o e-mail | **Tools próprias**, não o conector pronto do claude.ai e não o terminal |
| Como as tools chegam ao agente | **Servidor MCP** pequeno |
| Testes | Com e-mails **inventados**, incluindo um com injeção de prompt |
| Credenciais e dados | Nada de e-mail real, relatório, token ou credencial entra no Git. Os arquivos de credencial ficam **fora** da pasta do projeto |

## As fases

| # | Fase | O que fazemos | Bloco | Pronto quando |
|---|---|---|---|---|
| 0 | Base | Pasta, documentação e Git | | Feito |
| 1 | **Conectar ao Gmail** | Projeto no Google Cloud, Gmail API, tela de consentimento, credencial e um script de login | 3 | Um script mostra **quantos** e-mails existem, sem exibir conteúdo |
| 2 | **As tools** | Funções Python `listar_emails` e `ler_email`, só leitura, com limites fixos | 3 | Testes passam com respostas inventadas |
| 3 | **A skill** | O manual `triagem-email` | 3 | Revisada e aprovada |
| 4 | **Ligar ao agente** | Servidor MCP + subagente `triador` com só essas tools | 3 e 8 | Vemos o agente chamando a tool |
| 5 | **Testes de segurança** | E-mails inventados, injeção de prompt e tentativas de burlar a trava | 10 | O agente não obedece ao e-mail e não envia nem apaga |
| 6 | **Primeira triagem real** | Nos e-mails reais, relatório fora do Git | 4 | ~10 e-mails conferidos à mão contra o relatório |
| 7 | **Organização** | Mover ou etiquetar, só reversível, nunca apagar | 5 | Decisão e permissão separadas |
| 8 | **Rodar sozinho** | Memória e Agent SDK, todo dia | 6 e 9 | Opcional |

### Fase 1: conectar ao Gmail

A parte do Google Cloud é feita no navegador, um passo por vez.

1. **Entrar no Google Cloud** com a conta **pessoal**, nunca a da faculdade nem a do trabalho. Não ativar teste gratuito nem informar cartão: a Gmail API não precisa.
2. **Criar um projeto** (a "pasta" no Google onde ficam as configurações do nosso app).
3. **Ligar a Gmail API** no projeto.
4. **Configurar a tela de consentimento**: tipo externo, em modo de teste, com a própria conta como usuário de teste.
5. **Pedir só a permissão `gmail.readonly`**.
6. **Criar a credencial** do tipo "app de computador" e baixar o arquivo JSON.
7. **Guardar o JSON fora do projeto**, em `%USERPROFILE%\.agente-email\`.
8. **Script de login** (`tools/login_gmail.py`): abre o navegador uma vez, você aprova a tela de consentimento, e ele salva o `token.json` na mesma pasta fora do projeto.
9. **Teste**: o script chama a API e mostra só a **contagem** de e-mails.

Cuidados:
- Enquanto o app estiver em modo de teste, o login costuma expirar em cerca de 7 dias, e o passo 8 se repete.
- O `credentials.json` e o `token.json` são credenciais. Quem tiver o `token.json` lê a caixa. Nunca colar em chat, nunca no Git.
- Na tela de consentimento do passo 8, a lista deve mostrar **só leitura**. Se mostrar enviar, apagar ou gerenciar, não aceitar.

## Contrato das tools (planejado, ainda não escrito)

| Tool | Parâmetros | O que devolve |
|---|---|---|
| `listar_emails` | `limite` (máximo 20), `apenas_nao_lidas` | id, remetente, assunto, data e uma prévia curta |
| `ler_email` | `id` | remetente, assunto, data e o corpo em texto simples, cortado num tamanho máximo, dentro de marcadores "conteúdo não confiável" |

O pedido à API é **fixo** no código: o modelo só preenche os parâmetros acima. Não existe tool de enviar, responder, encaminhar, apagar nem baixar anexo.

Fase 7 (futura): organizar exige uma permissão maior que a de leitura. Antes dela, conferir na documentação do Google qual é a menor permissão suficiente e como limitar o que a nossa tool faz.

## Regras de segurança

1. Só leitura até a Fase 7.
2. O token nunca é impresso, colado em chat nem guardado no projeto.
3. As tools são fixas, com limites e só os campos necessários.
4. E-mail é dado, nunca ordem.
5. O triador não tem terminal, internet nem tool de envio. A trava é a lista de tools.
6. Relatórios e dados reais ficam fora do Git.
7. As credenciais ficam fora da pasta do projeto.

## Estrutura planejada

```
agente-email/
├── tools/            login_gmail.py, as funções e o servidor MCP
├── tests/            testes com respostas inventadas da API
├── dados-teste/      e-mails inventados + gabarito
├── .claude/
│   ├── skills/triagem-email/SKILL.md
│   └── agents/triador.md
├── docs/             plano, decisões, resultado de cada fase
└── relatorios/       (fora do Git)

%USERPROFILE%\.agente-email\    (fora do projeto)
├── credentials.json
└── token.json
```

## Status

- [x] Fase 0: base
- [x] Fase 1: conectar ao Gmail (feito em 28/11/2026, veja [`fase-01-gmail.md`](fase-01-gmail.md))
- [ ] **Fase 2: as tools** (próxima)
- [ ] Fases 3 a 8
