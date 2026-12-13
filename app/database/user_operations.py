from app.database.connection import get_db_connection


def create_user(
    full_name: str,
    email: str,
    password_hash: str,
    role: str = "athlete",
):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO users (full_name, email, password_hash, role)
            VALUES (%s, %s, %s, %s)
            """,
            (full_name, email, password_hash, role),
        )

        connection.commit()
        user_id = cursor.lastrowid

        cursor.close()
        return user_id

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_user_by_email(email: str):
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id, full_name, email, password_hash, role
            FROM users
            WHERE email = %s
            """,
            (email,),
        )

        user = cursor.fetchone()
        cursor.close()

        return user

    finally:
        connection.close()


def get_user_by_id(user_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id, full_name, email, role
            FROM users
            WHERE id = %s
            """,
            (user_id,),
        )

        user = cursor.fetchone()
        cursor.close()

        return user

    finally:
        connection.close()
