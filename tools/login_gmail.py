"""
Login no Gmail, só leitura. Faz o login UMA vez, salva o token e testa a conexão.

Uso (na pasta do projeto, com o ambiente virtual ativo):
    python tools/login_gmail.py            # usa o token salvo ou abre o navegador para o login
    python tools/login_gmail.py --relogin  # força um login novo

Os arquivos de credencial ficam FORA do projeto, em C:\\Users\\<você>\\.agente-email\\
(ou na pasta indicada pela variável de ambiente AGENTE_EMAIL_SEGREDOS):
    credentials.json  baixado do Google Cloud (a identidade do app)
    token.json        criado por este script depois que você aprova no navegador (o "crachá")

O teste não mostra nenhum e-mail: só quantas mensagens a caixa tem.
"""

import argparse
import json
import os
import sys
from pathlib import Path

from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# A única permissão que o app pede: ver as mensagens. Não existe enviar nem apagar.
ESCOPO_LEITURA = "https://www.googleapis.com/auth/gmail.readonly"
SCOPES = [ESCOPO_LEITURA]

PASTA_SEGREDOS = Path(os.environ.get("AGENTE_EMAIL_SEGREDOS", Path.home() / ".agente-email"))
ARQUIVO_CREDENCIAL = PASTA_SEGREDOS / "credentials.json"
ARQUIVO_TOKEN = PASTA_SEGREDOS / "token.json"


def salvar_token(creds):
    PASTA_SEGREDOS.mkdir(parents=True, exist_ok=True)
    ARQUIVO_TOKEN.write_text(creds.to_json(), encoding="utf-8")


def obter_credenciais(forcar_login=False):
    """Devolve credenciais válidas: usa o token salvo, renova, ou pede o login."""
    creds = None
    if ARQUIVO_TOKEN.exists() and not forcar_login:
        creds = Credentials.from_authorized_user_file(str(ARQUIVO_TOKEN), SCOPES)

    if creds and creds.valid:
        return creds

    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            salvar_token(creds)
            return creds
        except RefreshError:
            print("O token expirou ou foi revogado. Vou pedir o login de novo.")

    if not ARQUIVO_CREDENCIAL.exists():
        sys.exit(f"Não encontrei {ARQUIVO_CREDENCIAL}. Baixe o JSON do Google Cloud e coloque lá.")

    fluxo = InstalledAppFlow.from_client_secrets_file(str(ARQUIVO_CREDENCIAL), SCOPES)
    creds = fluxo.run_local_server(
        port=0,
        authorization_prompt_message="Abrindo o navegador para você aprovar o acesso de LEITURA...",
        success_message="Pronto! Pode fechar esta janela e voltar ao terminal.",
    )
    salvar_token(creds)
    return creds


def conferir_escopos():
    """Trava: o token salvo só pode ter a permissão de leitura. Qualquer outra aborta."""
    salvos = set(json.loads(ARQUIVO_TOKEN.read_text(encoding="utf-8")).get("scopes") or [])
    if salvos != {ESCOPO_LEITURA}:
        sys.exit("ATENÇÃO: o token tem permissões além da leitura: "
                 f"{sorted(salvos)}. Apague o token.json e refaça o login com --relogin.")


def testar(creds):
    """Chama a API e mostra só contagens, nenhum conteúdo."""
    servico = build("gmail", "v1", credentials=creds, cache_discovery=False)
    perfil = servico.users().getProfile(userId="me").execute()
    print(f"Conexão ok. Mensagens na caixa: {perfil['messagesTotal']}  |  "
          f"Conversas: {perfil['threadsTotal']}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Login no Gmail, só leitura.")
    parser.add_argument("--relogin", action="store_true", help="força um login novo")
    args = parser.parse_args()

    creds = obter_credenciais(forcar_login=args.relogin)
    conferir_escopos()
    print("Permissão conferida: só leitura (gmail.readonly).")
    testar(creds)


if __name__ == "__main__":
    main()
