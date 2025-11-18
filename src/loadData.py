import sqlite3
import os
import pandas as pd

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "database", "censo.db")
CSV_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "microdados.csv")


ESTADOS_NE = ["MA", "PI", "CE", "RN", "PB", "PE", "AL", "SE", "BA"]

def load_data():
    conn = sqlite3.connect(DB_PATH)


    chunksize = 5000  
    total_inserted = 0

    for chunk in pd.read_csv(CSV_PATH, sep=";", encoding="latin1", chunksize=chunksize, dtype=str):

       
        chunk = chunk[chunk["SG_UF"].isin(ESTADOS_NE)]

       
        colunas = [
            "NU_ANO_CENSO",
            "NO_REGIAO",
            "CO_REGIAO",
            "NO_UF",
            "SG_UF",
            "CO_UF",
            "NO_MUNICIPIO",
            "CO_MUNICIPIO",
            "NO_ENTIDADE",
            "CO_ENTIDADE",
            "TP_DEPENDENCIA",
            "TP_LOCALIZACAO"
        ]

        chunk = chunk[colunas]

      
        chunk.to_sql("escolas", conn, if_exists="append", index=False)
        total_inserted += len(chunk)

        print(f"{total_inserted} registros inseridos...")

    conn.close()
    print("Carga finalizada com sucesso!")

if __name__ == "__main__":
    load_data()
