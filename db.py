
import psycopg2
from config import DB_CONFIG


def get_connection():

    required_fields = [
        "host",
        "port",
        "dbname",
        "user",
        "password"
    ]

    missing = [
        field for field in required_fields
        if not DB_CONFIG.get(field)
    ]

    if missing:
        raise RuntimeError(
            "Missing database configuration: "
            + ", ".join(missing)
        )
    print("DB HOST:", DB_CONFIG["host"])
    print("DB NAME:", DB_CONFIG["dbname"])
    print("DB USER:", DB_CONFIG["user"])
    return psycopg2.connect(
        host=DB_CONFIG["host"],
        port=DB_CONFIG["port"],
        dbname=DB_CONFIG["dbname"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        sslmode=DB_CONFIG.get("sslmode", "require"),
        connect_timeout=15
    )
