import sqlite3
import bcrypt
import os

# Banco fica no mesmo diretório do app; em produção, prefira um diretório
# restrito com permissões de acesso adequadas.
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'banco_de_dados.db')

# Hash bcrypt válido, usado apenas para igualar o tempo de resposta quando o
# usuário não existe (prevenção de enumeração por timing, CWE-208).
HASH_DUMMY = bcrypt.hashpw(b'password-ficticia', bcrypt.gensalt())


def criar_tabela_banco(conexao):
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            username TEXT PRIMARY KEY,
            password TEXT NOT NULL
        )
    """)
    conexao.commit()


def registrar_usuario(usuario, senha):
    if not usuario or not senha:
        raise ValueError("Usuário e senha são obrigatórios.")
    if len(usuario) > 50 or len(senha) > 100:
        raise ValueError("Tamanho inválido para usuário ou senha.")
    senha_hash = bcrypt.hashpw(senha.encode('utf-8'), bcrypt.gensalt())
    # Verifica se o banco já existia ANTES do connect: o connect cria o
    # arquivo na hora, então essa checagem precisa ser prévia.
    banco_eh_novo = not os.path.exists(DB_PATH)
    conexao = sqlite3.connect(DB_PATH)
    try:
        if banco_eh_novo:
            try:
                # Unix: restringe o arquivo ao dono. No Windows, o controle
                # real é por ACL do sistema de arquivos.
                os.chmod(DB_PATH, 0o600)
            except OSError:
                pass
        criar_tabela_banco(conexao)
        cursor = conexao.cursor()
        # PRIMARY KEY em username impede registro duplicado (CWE-889).
        cursor.execute("INSERT INTO usuarios (username, password) VALUES (?, ?)", (usuario, senha_hash))
        conexao.commit()
    except sqlite3.Error:
        # Mensagem genérica: não vaza detalhe interno (CWE-209).
        raise ValueError("Não foi possível registrar o usuário.") from None
    finally:
        conexao.close()


def fazer_login(usuario, senha):
    if not usuario or not senha:
        return "Acesso Negado."
    conexao = sqlite3.connect(DB_PATH)
    try:
        criar_tabela_banco(conexao)
        cursor = conexao.cursor()
        cursor.execute("SELECT password FROM usuarios WHERE username = ?", (usuario,))
        resultado = cursor.fetchone()

        # Timing-safe: quando o usuário não existe, rodamos bcrypt contra um
        # hash dummy para que o tempo de resposta não revele a existência da
        # conta (CWE-208).
        hash_a_testar = resultado[0] if resultado else HASH_DUMMY
        if bcrypt.checkpw(senha.encode('utf-8'), hash_a_testar) and resultado:
            return "Acesso Permitido."
        return "Acesso Negado."
    except sqlite3.Error:
        return "Acesso Negado."
    finally:
        conexao.close()
