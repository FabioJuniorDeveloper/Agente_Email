# Fase 1: conectar ao Gmail (só leitura)

28/11/2026. Depois que o Outlook da faculdade não funcionou ([`fase-01-resultado.md`](fase-01-resultado.md)), a conexão foi feita com a Gmail API, na conta pessoal.

**Resultado:** o script `tools/login_gmail.py` fez o login uma vez, salvou o token, conferiu que a permissão é só de leitura e a API respondeu com a contagem de mensagens. Nenhum assunto, remetente ou conteúdo foi lido ou exibido.

## Por que é preciso um cadastro no Google Cloud

O Google só deixa um programa ler o Gmail se o programa estiver cadastrado. O cadastro dá três coisas: **uma identidade** (o `credentials.json`), **a tela de consentimento** (onde o dono da caixa aprova) e **a permissão escolhida** (`gmail.readonly`). Não é hospedagem, não custa nada e os e-mails não vão para o Google Cloud. Com o Azure CLI isso não deu certo porque o app era da Microsoft, e só ela podia mudar as permissões dele.

## O que foi feito

| # | Passo | Escolha |
|---|---|---|
| 1 | Entrar no Google Cloud | Conta **pessoal**. A tela mostrava "Nenhuma organização", como esperado para conta pessoal. Sem teste gratuito e sem cartão |
| 2 | Criar o projeto | Um projeto novo, só para este app |
| 3 | Ativar a **Gmail API** | A única API ligada |
| 4 | Tela de consentimento (Google Auth Platform) | Tipo **Externo**, nome do app e e-mail de suporte da conta pessoal |
| 5 | Público-alvo | Status **Testando**. Único usuário de teste: a conta pessoal. O app **não foi publicado** |
| 6 | Acesso a dados | Só o escopo **`gmail.readonly`**, na tabela de escopos restritos. As outras tabelas ficaram vazias |
| 7 | Cliente OAuth | Tipo **App para computador**. A opção "Usar este cliente para um agente com tecnologia de IA" ficou desmarcada: ela é para clientes que usam as ferramentas MCP do Google, e o nosso é um script próprio |
| 8 | Guardar a credencial | O JSON baixado foi movido para `%USERPROFILE%\.agente-email\credentials.json`, **fora** do projeto |
| 9 | Ambiente | `.venv` na pasta do projeto, com versões fixadas em `requirements.txt` |
| 10 | Login | `python tools/login_gmail.py`: navegador, aviso de app não verificado, lista de permissões conferida, aprovação |

## Cuidados que valeram

- **Escopos parecidos, poderes diferentes.** O painel do Google lista 38 escopos, e vários têm nome quase igual ao de leitura: `gmail.drafts.readonly` lê só rascunhos, `gmail.messages` apaga, `gmail.modify` e `gmail.compose` enviam, e `mail.google.com` é acesso total. A regra para conferir foi ler a descrição: a certa só diz "Ver".
- **Duas travas de leitura.** O Google só concede `gmail.readonly`, e o script ainda confere o token salvo e aborta se houver qualquer outra permissão.
- **Credenciais fora do Git.** `credentials.json` e `token.json` ficam em `%USERPROFILE%\.agente-email\`, e o `.gitignore` tem uma segunda proteção. Conferido: não há nenhum arquivo de credencial dentro do projeto.
- **O script não imprime e-mails.** O teste mostra só quantas mensagens a caixa tem.

## O que esperar daqui para frente

- **O login expira.** Enquanto o app estiver em modo de teste, o token costuma expirar em cerca de 7 dias. Quando acontecer, `python tools/login_gmail.py --relogin` refaz o login.
- **Revogar o acesso:** em https://myaccount.google.com/permissions, a conta pessoal lista os apps com acesso, e dá para remover o `Agente De Email`.
- **Aviso de app não verificado:** é normal para um app em modo de teste que só a própria pessoa usa.

## Próxima fase

Fase 2: as tools `listar_emails` e `ler_email`, só leitura, com limites fixos e testes com respostas inventadas da API.
