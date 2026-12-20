import logging
import secrets
import sqlite3
from contextlib import closing
from hashlib import pbkdf2_hmac
from pathlib import Path

BANCO = Path(__file__).resolve().with_name("banco_de_dados.db")
NEGADO = "Acesso Negado."
PERMITIDO = "Acesso Permitido!"
LOG = logging.getLogger(__name__)

ITERACOES = 600_000
TAMANHO_SALT = 16
TAMANHO_HASH = 32
REGISTRO_FICTICIO = secrets.token_bytes(TAMANHO_SALT + TAMANHO_HASH)


def derivar_hash(senha, salt):
    return pbkdf2_hmac("sha256", senha, salt, ITERACOES, TAMANHO_HASH)


def gerar_hash_senha(senha):
    """Use no cadastro ou na redefinição. Grave o retorno como BLOB."""
    senha_bytes = senha.encode("utf-8")
    if not 1 <= len(senha_bytes) <= 1024:
        raise ValueError("Tamanho de senha inválido.")
    salt = secrets.token_bytes(TAMANHO_SALT)
    return salt + derivar_hash(senha_bytes, salt)


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return NEGADO
    if not 1 <= len(usuario) <= 255 or not 1 <= len(senha) <= 1024:
        return NEGADO

    try:
        usuario.encode("utf-8")
        senha_bytes = senha.encode("utf-8")
    except UnicodeEncodeError:
        return NEGADO
    if len(senha_bytes) > 1024:
        return NEGADO

    try:
        with closing(sqlite3.connect(f"{BANCO.as_uri()}?mode=ro", uri=True)) as con:
            linha = con.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?",
                (usuario,),
            ).fetchone()
    except sqlite3.Error:
        LOG.error("Banco de autenticação indisponível ou inválido.")
        return NEGADO

    registro = linha[0] if linha else None
    valido = isinstance(registro, bytes) and len(registro) == len(REGISTRO_FICTICIO)
    if not valido:
        registro = REGISTRO_FICTICIO

    salt = registro[:TAMANHO_SALT]
    esperado = registro[TAMANHO_SALT:]
    confere = secrets.compare_digest(derivar_hash(senha_bytes, salt), esperado)
    return PERMITIDO if valido and confere else NEGADO