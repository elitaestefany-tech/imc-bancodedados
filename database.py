import sqlite3

# Função para conectar ao banco
def conectar():
    return sqlite3.connect("imc.db")

# Criar a tabela se ainda não existir
def criar_tabela():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pacientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        peso REAL,
        altura REAL,
        imc REAL,
        classificacao TEXT
    )
    """)

    conn.commit()
    conn.close()

# Salvar os dados do paciente
def salvar(nome, peso, altura, imc, classificacao):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO pacientes (nome, peso, altura, imc, classificacao)
    VALUES (?, ?, ?, ?, ?)
    """, (nome, peso, altura, imc, classificacao))

    conn.commit()
    conn.close()

# Mostrar pacientes já registrados
def listar():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM pacientes")
    dados = cursor.fetchall()

    conn.close()
    return dados
