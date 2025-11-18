import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "database", "censo.db")

def create_tables():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS escolas (
            NU_ANO_CENSO INTEGER,
            NO_REGIAO TEXT,
            CO_REGIAO INTEGER,
            NO_UF TEXT,
            SG_UF TEXT,
            CO_UF INTEGER,
            NO_MUNICIPIO TEXT,
            CO_MUNICIPIO INTEGER,
            NO_ENTIDADE TEXT,
            CO_ENTIDADE INTEGER,
            TP_DEPENDENCIA INTEGER,
            TP_LOCALIZACAO INTEGER
        );
    """)

    conn.commit()
    conn.close()
    print("Tabelas criadas com sucesso!")

if __name__ == "__main__":
    create_tables()
