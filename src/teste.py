import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "database", "censo.db")

def testar_banco():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    
    cur.execute("SELECT COUNT(*) FROM escolas;")
    total = cur.fetchone()[0]
    print("Total de registros na tabela 'escolas':", total)

   
    print("\nRegistros por estado:")
    cur.execute("SELECT SG_UF, COUNT(*) FROM escolas GROUP BY SG_UF;")
    for uf, qtd in cur.fetchall():
        print(f"{uf}: {qtd}")

    conn.close()

if __name__ == "__main__":
    testar_banco()
