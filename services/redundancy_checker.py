from database.db import get_connection
from utils.hash_utils import generate_hash


def is_duplicate(name, email):

    conn = get_connection()
    cursor = conn.cursor()

    data_string = name + email
    data_hash = generate_hash(data_string)

    cursor.execute(
        "SELECT * FROM records WHERE data_hash=?",
        (data_hash,)
    )

    result = cursor.fetchone()

    conn.close()

    if result:
        return True
    else:
        return False