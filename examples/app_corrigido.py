import sqlite3

# Exemplo de código corrigido após análise do GuardAI (Mitigação de SQL Injection)
def login_seguro(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    
    # Uso de consulta parametrizada (Prepared Statement)
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    
    resultado = cursor.fetchone()
    conn.close()
    return resultado
