
from app.database.connection import get_db_connection


def initialize_database():
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS athlete_profiles (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                sport VARCHAR(50) NOT NULL,
                level VARCHAR(50) NOT NULL,
                training_days INT NOT NULL,
                CONSTRAINT fk_athlete_profiles_user
                    FOREIGN KEY (user_id) REFERENCES users(id)
                    ON DELETE CASCADE,
                CONSTRAINT uq_athlete_profiles_user
                    UNIQUE (user_id),
                CHECK (training_days BETWEEN 1 AND 7)
            )
        """)

        connection.commit()
        cursor.close()
        print("ATHLIX MySQL database is ready.")

    finally:
        connection.close()


def save_profile(user_id: int, sport: str, level: str, training_days: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO athlete_profiles
                (user_id, sport, level, training_days)
            VALUES (%s, %s, %s, %s)
            """,
            (user_id, sport, level, training_days)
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


def get_profile(profile_id: int, user_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id, sport, level, training_days
            FROM athlete_profiles
            WHERE id = %s AND user_id = %s
            """,
            (profile_id, user_id)
        )

        profile = cursor.fetchone()
        cursor.close()

        return profile

    finally:
        connection.close()


def get_all_profiles(user_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id, sport, level, training_days
            FROM athlete_profiles
            WHERE user_id = %s
            ORDER BY id DESC
            """,
            (user_id,)
        )

        profiles = cursor.fetchall()
        cursor.close()

        return profiles

    finally:
        connection.close()



def update_profile(
    profile_id: int,
    user_id: int,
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
            SET sport = %s, level = %s, training_days = %s
            WHERE id = %s AND user_id = %s
            """,
            (sport, level, training_days, profile_id, user_id)
        )

        connection.commit()

        # Check ownership and existence, even if no values changed.
        cursor.execute(
            """
            SELECT id
            FROM athlete_profiles
            WHERE id = %s AND user_id = %s
            """,
            (profile_id, user_id)
        )

        profile_exists = cursor.fetchone() is not None

        cursor.close()
        return profile_exists

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def delete_profile(profile_id: int, user_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM athlete_profiles
            WHERE id = %s AND user_id = %s
            """,
            (profile_id, user_id)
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
