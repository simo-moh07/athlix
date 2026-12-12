
from app.database.connection import get_db_connection


def initialize_database():
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS athlete_profiles (
                id INT AUTO_INCREMENT PRIMARY KEY,
                sport VARCHAR(50) NOT NULL,
                level VARCHAR(50) NOT NULL,
                training_days INT NOT NULL,
                CHECK (training_days BETWEEN 1 AND 7)
            )
        """)

        connection.commit()
        cursor.close()
        print("ATHLIX MySQL database is ready.")

    finally:
        connection.close()


def save_profile(sport: str, level: str, training_days: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO athlete_profiles
                (sport, level, training_days)
            VALUES (%s, %s, %s)
            """,
            (sport, level, training_days)
        )

        connection.commit()
        profile_id = cursor.lastrowid

        cursor.close()
        return profile_id

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_profile(profile_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id, sport, level, training_days
            FROM athlete_profiles
            WHERE id = %s
            """,
            (profile_id,)
        )

        profile = cursor.fetchone()
        cursor.close()

        return profile

    finally:
        connection.close()


def get_all_profiles():
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, sport, level, training_days
            FROM athlete_profiles
            ORDER BY id DESC
        """)

        profiles = cursor.fetchall()
        cursor.close()

        return profiles

    finally:
        connection.close()


def update_profile(
    profile_id: int,
    sport: str,
    level: str,
    training_days: int
):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE athlete_profiles
            SET sport = %s,
                level = %s,
                training_days = %s
            WHERE id = %s
            """,
            (sport, level, training_days, profile_id)
        )

        connection.commit()

        # Check whether the profile exists, even if its values didn't change.
        cursor.execute(
            "SELECT id FROM athlete_profiles WHERE id = %s",
            (profile_id,)
        )

        exists = cursor.fetchone() is not None

        cursor.close()
        return exists

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_profile(profile_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM athlete_profiles
            WHERE id = %s
            """,
            (profile_id,)
        )

        connection.commit()
        deleted = cursor.rowcount > 0

        cursor.close()
        return deleted

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()
