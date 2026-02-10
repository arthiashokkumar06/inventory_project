import oracledb

DB_USER = "pro"
DB_PASSWORD = "pro123"
DB_DSN = "192.168.14.109/ORCL"

def get_connection():
    return oracledb.connect(
        user=DB_USER,
        password=DB_PASSWORD,
        dsn=DB_DSN
    )
