from database.db import get_connection
from utils.hash_utils import generate_hash


def insert_data(name, email):

    conn = get_connection()
    cursor = conn.cursor()

    data_string = name + email
    data_hash = generate_hash(data_string)

    cursor.execute(
        "INSERT INTO records(name,email,data_hash) VALUES(?,?,?)",
        (name, email, data_hash)
    )

    conn.commit()
    conn.close()