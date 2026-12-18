import base64
import binascii
import hashlib
import hmac
import secrets
import sqlite3

ITERACOES_PBKDF2 = 600_000
TAMANHO_SALT = 16
TAMANHO_HASH = 32


def _gerar_hash_senha(senha):
    salt = secrets.token_bytes(TAMANHO_SALT)
    derivado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2, dklen=TAMANHO_HASH
    )
    salt_codificado = base64.urlsafe_b64encode(salt).decode("ascii").rstrip("=")
    hash_codificado = base64.urlsafe_b64encode(derivado).decode("ascii").rstrip("=")
    return f"pbkdf2_sha256${ITERACOES_PBKDF2}${salt_codificado}${hash_codificado}"


def _verificar_senha(senha, hash_armazenado):
    if not isinstance(senha, str) or not isinstance(hash_armazenado, str):
        return False

    partes = hash_armazenado.split("$")
    if len(partes) != 4:
        return False

    algoritmo, iteracoes, salt_codificado, hash_codificado = partes
    if (
        algoritmo != "pbkdf2_sha256"
        or iteracoes != str(ITERACOES_PBKDF2)
        or len(salt_codificado) != 22
        or len(hash_codificado) != 43
    ):
        return False

    try:
        salt = base64.urlsafe_b64decode(salt_codificado + "==")
        hash_esperado = base64.urlsafe_b64decode(hash_codificado + "=")
    except (ValueError, binascii.Error):
        return False

    if len(salt) != TAMANHO_SALT or len(hash_esperado) != TAMANHO_HASH:
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2, dklen=TAMANHO_HASH
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)


def migrar_senhas(caminho_banco="banco_de_dados.db"):
    """Migra senhas legadas em texto puro para hashes PBKDF2 com salt."""
    conexao = sqlite3.connect(caminho_banco)
    try:
        conexao.execute("PRAGMA secure_delete = ON")
        with conexao:
            colunas = {
                linha[1] for linha in conexao.execute("PRAGMA table_info(usuarios)")
            }
            if not {"username", "password"}.issubset(colunas):
                raise RuntimeError(
                    "A tabela usuarios precisa conter username e password."
                )

            if "password_hash" not in colunas:
                conexao.execute(
                    "ALTER TABLE usuarios ADD COLUMN password_hash TEXT"
                )

            usuarios = conexao.execute(
                "SELECT rowid, password, password_hash FROM usuarios"
            ).fetchall()
            for rowid, senha_legada, hash_atual in usuarios:
                if hash_atual:
                    if senha_legada not in (None, ""):
                        conexao.execute(
                            "UPDATE usuarios SET password = '' WHERE rowid = ?",
                            (rowid,),
                        )
                    continue

                if senha_legada in (None, ""):
                    continue
                if not isinstance(senha_legada, str):
                    raise RuntimeError("Foi encontrada uma senha legada inválida.")

                conexao.execute(
                    "UPDATE usuarios SET password_hash = ?, password = '' "
                    "WHERE rowid = ?",
                    (_gerar_hash_senha(senha_legada), rowid),
                )
    finally:
        conexao.close()


def fazer_login(usuario, senha, caminho_banco="banco_de_dados.db"):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    conexao = sqlite3.connect(caminho_banco)
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password_hash FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        )
        resultado = cursor.fetchone()
    finally:
        conexao.close()

    if resultado and _verificar_senha(senha, resultado[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."
