# Plano de estudo: Agentes IA

Os 10 blocos, como aparecem no Notion (estado da última edição, 18/11/2026).

| # | Bloco | Status | Ideia central |
|---|---|---|---|
| 01 | Base: como um LLM funciona | Concluído | Todo LLM é, no fundo, um adivinhador do próximo pedaço de texto |
| 02 | Como um agente funciona | Concluído | Chatbot responde, agente age. Agente = LLM + harness |
| 03 | Tools e skills | Estudando | O modelo nunca executa nada: ele pede, e o código faz |
| **04** | **Prática: agente de e-mails** | **Próximo** | **Um agente que lê a minha caixa de e-mail** |
| 05 | Configurar o agente | Não iniciado | Um bom agente começa pelas regras |
| 06 | Memória | Não iniciado | Agente sem memória comete o mesmo erro |
| 07 | Subagentes | Não iniciado | Quando a tarefa é grande demais, divida |
| 08 | MCP | Não iniciado | O cabo que liga a IA a sistemas externos |
| 09 | SDK e loop | Não iniciado | O mesmo agente, rodando sozinho |
| 10 | Verificar e avaliar | Não iniciado | Agente sem teste é só uma aposta |

## O que já foi visto na prática

Os blocos 05 a 10 já apareceram, de outra forma, no [Laboratório de Memória](https://github.com/FabioJuniorDeveloper/laboratorio-de-memoria):

| Bloco | No Laboratório de Memória |
|---|---|
| 05 · Configurar | Instruções dos agentes em `.claude/agents/`, permissões e hook de trava |
| 06 · Memória | `MEMORY.md` + notas, e o dreaming para revisar |
| 07 · Subagentes | Prisioneiro, revisor, projetista e avaliador |
| 09 · SDK e loop | `rodar_experimento.py` rodando partidas sozinho |
| 10 · Avaliar | Linha de base, gabarito e teste automático do jogo |

Aqui o foco muda: o bloco 03 (tools e skills) ainda não tinha uma prática própria, e o e-mail traz algo que o jogo não tinha: **ações sem volta** e **conteúdo não confiável**.

## Outros materiais

- Página de estudo com os dois artigos da Anthropic, o Agent SDK e vídeos: https://claude.ai/artifact/5coGDPKjQ6SrwrY9Zt9r4G
- Mapa dos blocos 1 e 2: https://claude.ai/artifact/NEPPaiMvGDgkiA47zh8eug
