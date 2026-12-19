import hashlib
import hmac
import os
import sqlite3

BANCO_DE_DADOS = "banco_de_dados.db"
ITERACOES_PBKDF2 = 600_000
TAMANHO_SAL = 16
TAMANHO_CHAVE = 32


def gerar_hash(senha):
    """Gera um hash PBKDF2-HMAC-SHA256 com salt aleatório por senha."""
    sal = os.urandom(TAMANHO_SAL)
    chave = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, ITERACOES_PBKDF2, dklen=TAMANHO_CHAVE
    )
    return f"pbkdf2_sha256${ITERACOES_PBKDF2}${sal.hex()}${chave.hex()}"


def verificar_hash(senha, hash_armazenado):
    """Compara a senha informada com o hash armazenado, em tempo constante."""
    try:
        algoritmo, iteracoes, sal_hex, chave_hex = hash_armazenado.split("$")
        if algoritmo != "pbkdf2_sha256" or int(iteracoes) != ITERACOES_PBKDF2:
            return False
        sal = bytes.fromhex(sal_hex)
        esperada = bytes.fromhex(chave_hex)
    except (AttributeError, ValueError):
        return False

    calculada = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, ITERACOES_PBKDF2, dklen=len(esperada)
    )
    return hmac.compare_digest(calculada, esperada)


# Hash descartável: quando o usuário não existe, ainda executamos uma
# verificação para que o tempo de resposta não revele contas válidas.
_HASH_VAZIO = gerar_hash("senha-aleatoria-nao-utilizada")


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if len(usuario) > 150 or len(senha) > 1024:
        return "Acesso Negado."

    conexao = sqlite3.connect(BANCO_DE_DADOS)
    try:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password_hash FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()
    finally:
        conexao.close()

    if linha is None:
        verificar_hash(senha, _HASH_VAZIO)
        return "Acesso Negado."

    if not verificar_hash(senha, linha[0]):
        return "Acesso Negado."

    return "Acesso Permitido!"