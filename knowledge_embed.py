import json
import pandas as pd
import mysql.connector

from sentence_transformers import SentenceTransformer

# membuat instance untuk embedder

embedder = SentenceTransformer('BAAI/bge-m3')

db = mysql.connector.connect(
    host = "gateway01.eu-central-1.prod.aws.tidbcloud.com",
    port = 4000,
    user = "mi3fQyPy1G6E9Jx.root",
    password = "NKFZCVf7VuaM2WFv",
    database = "RAG",
    ssl_ca = "isrgrootx1.pem",
    ssl_verify_cert = True,
    ssl_verify_identity = True
)

curr = db.cursor()

# baca data knowledge
df = pd.read_csv('data_knowledge.csv')

for index, row in df.iterrows():
    text = str(row['question']) + " " + str(row['answer'])
    
    try:
        embedding_list = embedder.encode(text).tolist()
        embedding_str = json.dumps(embedding_list)

        sql_query = """INSERT INTO documents (text, embedding) VALUES (%s, %s)"""

        curr.execute(sql_query, (text, embedding_str))
        print(f"data index-{index} berhasil ditambah")
    except Exception as e:
        print(f"data index-{index} error: {e}")
        print(f"data index-{index} gagal ditambah")

db.commit()
curr.close()
print("data berhasil ditambahkan")