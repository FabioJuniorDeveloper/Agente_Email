# Fase 1: resultado

28/11/2026. Objetivo: descobrir se `az login` + Microsoft Graph consegue ler e-mail da conta institucional da faculdade.

**Resposta: não.** O login funciona, mas o Azure CLI não pode receber a permissão de ler e-mail. Nenhum e-mail foi lido nem exibido; só o nome do perfil apareceu, no teste ③.

## O que testamos

| # | Teste | Resultado |
|---|---|---|
| ① | `az --version` | Não estava instalado. Instalado com `winget install -e --id Microsoft.AzureCLI` (versão 2.93.0) |
| ② | `az login --allow-no-subscriptions --output none` | Funcionou. A instituição não tem assinatura do Azure, então o acesso é "de instituição" |
| ③ | `az rest` em `/me` | Funcionou: o crachá é válido |
| ④ | `az rest` em `/me/messages` | **Forbidden** (`ErrorAccessDenied`) |
| ⑤ | `az login --scope https://graph.microsoft.com/Mail.Read` | **AADSTS65002** |

## O que cada resultado significa

### ④ Forbidden: o crachá do `az` não tem permissão de e-mail

A resposta do Graph listou o que o token tem: permissões de administração de diretório (`Application.ReadWrite.All`, `Directory.AccessAsUser.All`, `Group.ReadWrite.All`, `User.ReadWrite.All` e outras) e **nenhuma** `Mail.*`. É o contrário do que queremos: muito poder de administração e nada de e-mail. Um bom exemplo de por que a regra é dar **só a permissão necessária**.

### ⑤ AADSTS65002: o caminho está fechado para qualquer um

O Azure CLI é um aplicativo da própria Microsoft. A mensagem diz que um app da Microsoft só pode pedir tokens para outra API da Microsoft se a **pré-autorização** estiver configurada pelo dono da API. Ou seja:

- Não é uma regra da faculdade.
- Nem o administrador da Mackenzie poderia liberar.
- Pedir a permissão ao próprio `az` não funciona em nenhuma conta.

### A tela "Não foi possível habilitar o gerenciamento de dispositivos"

Apareceu durante o login. O Windows tentou cadastrar o computador no sistema de gerenciamento da instituição, e a instituição recusou (código `0x80180014`, que costuma indicar que o tipo de dispositivo não é aceito). Não tem relação com o pedido de e-mail. Conferido só lendo: `AzureAdJoined`, `DomainJoined` e `WorkplaceJoined` estão todos em `NO`, então **o computador não ficou registrado na faculdade**.

## Lições técnicas

- `az` é um arquivo `.cmd`, e o `cmd` do Windows se confunde com **parênteses** em `--query`. Usar consultas sem parênteses.
- Em URLs com `&`, usar `--url-parameters` em vez de montar a URL inteira. No PowerShell, `$top` exige aspas **simples**.
- `az login` imprime dados da conta: usar `--output none`.
- Dá para ver as permissões de um token sem mostrá-lo: decodificar a parte do meio do JWT e imprimir só o campo `scp`.
- Testar e ver executando ensinou mais que ler: dois erros mostraram o que é token, permissão e pré-autorização.

## Caminhos que restam

| | O que é | Avaliação |
|---|---|---|
| **B** | Registrar um app nosso no Entra ID com `Mail.Read` | Provavelmente bloqueado: exige permissão para registrar apps e para o usuário consentir, e as duas costumam estar desligadas em conta de faculdade |
| **C** | **Gmail pessoal** com a Gmail API | Conta só nossa, e a trava `gmail.readonly` é do próprio Google. Recomendado |

## Limpeza

`az logout` executado no fim: não há login ativo neste computador.
