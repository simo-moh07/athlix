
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

def update_workout_log(user_id: int, log_id: int, workout):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT id
            FROM workout_logs
            WHERE id = %s AND user_id = %s
            """,
            (log_id, user_id)
        )

        if not cursor.fetchone():
            return False

        cursor.execute(
            """
            UPDATE workout_logs
            SET
                workout_name = %s,
                workout_date = %s,
                duration_minutes = %s,
                notes = %s
            WHERE id = %s AND user_id = %s
            """,
            (
                workout.workout_name,
                workout.workout_date,
                workout.duration_minutes,
                workout.notes,
                log_id,
                user_id
            )
        )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()

def delete_workout_log(user_id: int, log_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor()

        cursor.execute(
            """
            DELETE FROM workout_logs
            WHERE id = %s AND user_id = %s
            """,
            (log_id, user_id)
        )

        connection.commit()
        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


def get_workout_statistics(user_id: int):
    connection = get_db_connection()

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT
                COUNT(*) AS total_workouts,
                COALESCE(SUM(duration_minutes), 0) AS total_minutes,
                MIN(workout_date) AS first_workout
            FROM workout_logs
            WHERE user_id = %s
            """,
            (user_id,)
        )

        stats = cursor.fetchone()

        cursor.execute(
            """
            SELECT COUNT(*) AS workouts_this_week
            FROM workout_logs
            WHERE user_id = %s
              AND workout_date >= DATE_SUB(CURDATE(), INTERVAL 6 DAY)
              AND workout_date <= CURDATE()
            """,
            (user_id,)
        )

        weekly = cursor.fetchone()

        total_workouts = stats["total_workouts"]
        first_workout = stats["first_workout"]

        if first_workout and total_workouts:
            from datetime import date
            days = (date.today() - first_workout).days + 1
            weeks = max(1, (days + 6) // 7)
            average = round(total_workouts / weeks, 1)
        else:
            average = 0

        return {
            "total_workouts": total_workouts,
            "total_minutes": stats["total_minutes"],
            "total_hours": round(stats["total_minutes"] / 60, 1),
            "average_workouts_per_week": average,
            "workouts_this_week": weekly["workouts_this_week"]
        }

    finally:
        connection.close()
