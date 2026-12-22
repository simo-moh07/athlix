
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


        cursor.execute("""
            CREATE TABLE IF NOT EXISTS training_programs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                athlete_profile_id INT NOT NULL,
                created_by_user_id INT NOT NULL,
                title VARCHAR(150) NOT NULL,
                description TEXT,
                duration_weeks INT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                CONSTRAINT fk_training_programs_athlete
                    FOREIGN KEY (athlete_profile_id)
                    REFERENCES athlete_profiles(id)
                    ON DELETE CASCADE,

                CONSTRAINT fk_training_programs_creator
                    FOREIGN KEY (created_by_user_id)
                    REFERENCES users(id)
                    ON DELETE CASCADE,

                CHECK (duration_weeks BETWEEN 1 AND 52)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS training_days (
                id INT AUTO_INCREMENT PRIMARY KEY,
                program_id INT NOT NULL,
                day_number INT NOT NULL,
                title VARCHAR(150) NOT NULL,
                description TEXT,

                CONSTRAINT fk_training_days_program
                    FOREIGN KEY (program_id)
                    REFERENCES training_programs(id)
                    ON DELETE CASCADE,

                UNIQUE (program_id, day_number),

                CHECK (day_number BETWEEN 1 AND 7)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS exercises (
                id INT AUTO_INCREMENT PRIMARY KEY,
                training_day_id INT NOT NULL,
                exercise_name VARCHAR(150) NOT NULL,
                sets INT NOT NULL,
                repetitions VARCHAR(50) NOT NULL,
                rest_seconds INT NOT NULL,
                exercise_order INT NOT NULL,
                notes TEXT,

                CONSTRAINT fk_exercises_training_day
                    FOREIGN KEY (training_day_id)
                    REFERENCES training_days(id)
                    ON DELETE CASCADE,

                CHECK (sets BETWEEN 1 AND 20),
                CHECK (rest_seconds BETWEEN 0 AND 600),
                CHECK (exercise_order >= 1),

                UNIQUE (training_day_id, exercise_order)
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS workout_logs (
                id INT AUTO_INCREMENT PRIMARY KEY,
                user_id INT NOT NULL,
                workout_name VARCHAR(150) NOT NULL,
                workout_date DATE NOT NULL,
                duration_minutes INT NOT NULL,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                CONSTRAINT fk_workout_logs_user
                    FOREIGN KEY (user_id)
                    REFERENCES users(id)
                    ON DELETE CASCADE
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

def get_athlete_profile_by_user_id(user_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT id, user_id, sport, level, training_days
            FROM athlete_profiles
            WHERE user_id = %s
            """,
            (user_id,)
        )

        profile = cursor.fetchone()
        cursor.close()

        return profile

    finally:
        connection.close()
