import psycopg2

DB_CONFIG = {
    "host": "localhost",
    "database": "Auto_database",
    "user": "postgres",
    "password": "Vip$101101",
    "port": "5432"
}

def fetch_first_100_prices():

    conn = psycopg2.connect(**DB_CONFIG)
    cur = conn.cursor()

    # Получаем первые 100 значений из столбца price
    cur.execute("SELECT * FROM main")
    rows = cur.fetchall()
    print(rows)

if __name__ == "__main__":
    fetch_first_100_prices()
