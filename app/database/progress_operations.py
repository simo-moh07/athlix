
from app.database.connection import get_db_connection


def create_workout_log(user_id: int, workout):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO workout_logs (
                user_id,
                workout_name,
                workout_date,
                duration_minutes,
                notes
            )
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                user_id,
                workout.workout_name,
                workout.workout_date,
                workout.duration_minutes,
                workout.notes
            )
        )

        connection.commit()
        return cursor.lastrowid

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_workout_logs(user_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT
                id,
                workout_name,
                workout_date,
                duration_minutes,
                notes,
                created_at
            FROM workout_logs
            WHERE user_id = %s
            ORDER BY workout_date DESC, id DESC
            """,
            (user_id,)
        )

        return cursor.fetchall()

    finally:
        connection.close()
