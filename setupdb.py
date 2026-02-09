import subprocess
import time
import psycopg2

DB_NAME = "osztaly"
DB_USER = "osztaly"
DB_PASS = "osztaly"
DB_PORT = 5432
CONTAINER_NAME = "osztaly_postgres"


def start_postgres():
    print("Starting PostgreSQL Docker container...")

    subprocess.run([
        "docker", "run", "-d",
        "--name", CONTAINER_NAME,
        "-e", f"POSTGRES_USER={DB_USER}",
        "-e", f"POSTGRES_PASSWORD={DB_PASS}",
        "-e", f"POSTGRES_DB={DB_NAME}",
        "-p", f"{DB_PORT}:5432",
        "postgres:15-alpine"
    ])

    # wait for DB to be ready
    print("Waiting for PostgreSQL to be ready...")
    while True:
        try:
            conn = psycopg2.connect(
                dbname=DB_NAME,
                user=DB_USER,
                password=DB_PASS,
                host="localhost",
                port=DB_PORT
            )
            conn.close()
            break
        except:
            time.sleep(1)
    print("PostgreSQL is ready!")


if __name__ == "__main__":
    start_postgres()
