import sqlite3
import bcrypt

def registrar_usuario(usuario, senha):
    senha_hash = bcrypt.hashpw(senha.encode('utf-8'), bcrypt.gensalt())
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO usuarios (username, password) VALUES (?, ?)", (usuario, senha_hash))
    conexao.commit()
    conexao.close()

def fazer_login(usuario, senha):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()
    cursor.execute("SELECT password FROM usuarios WHERE username = ?", (usuario,))
    resultado = cursor.fetchone()
    conexao.close()

    if resultado and bcrypt.checkpw(senha.encode('utf-8'), resultado[0]):
        return "Acesso Permitido."
    else:
        return "Acesso Negado."
