from app.database.connection import get_db_connection
from app.models.training import TrainingProgramCreate


def create_training_program(
    athlete_profile_id: int,
    created_by_user_id: int,
    program: TrainingProgramCreate
):
    connection = get_db_connection()

    cursor = None

    try:
        cursor = connection.cursor()

        # 1. Create the training program.
        cursor.execute(
            """
            INSERT INTO training_programs (
                athlete_profile_id,
                created_by_user_id,
                title,
                description,
                duration_weeks
            )
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                athlete_profile_id,
                created_by_user_id,
                program.title,
                program.description,
                program.duration_weeks
            )
        )

        program_id = cursor.lastrowid

        # 2. Create the training days.
        for day in program.days:
            cursor.execute(
                """
                INSERT INTO training_days (
                    program_id,
                    day_number,
                    title,
                    description
                )
                VALUES (%s, %s, %s, %s)
                """,
                (
                    program_id,
                    day.day_number,
                    day.title,
                    day.description
                )
            )

            training_day_id = cursor.lastrowid

            # 3. Create the exercises for each day.
            for exercise in day.exercises:
                cursor.execute(
                    """
                    INSERT INTO exercises (
                        training_day_id,
                        exercise_name,
                        sets,
                        repetitions,
                        rest_seconds,
                        exercise_order,
                        notes
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        training_day_id,
                        exercise.exercise_name,
                        exercise.sets,
                        exercise.repetitions,
                        exercise.rest_seconds,
                        exercise.exercise_order,
                        exercise.notes
                    )
                )

        connection.commit()

        return program_id

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def get_training_programs_for_user(user_id: int):
    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT
                tp.id AS program_id,
                tp.title AS program_title,
                tp.description AS program_description,
                tp.duration_weeks,
                tp.created_at,

                td.id AS training_day_id,
                td.day_number,
                td.title AS day_title,
                td.description AS day_description,

                e.id AS exercise_id,
                e.exercise_name,
                e.sets,
                e.repetitions,
                e.rest_seconds,
                e.exercise_order,
                e.notes

            FROM training_programs tp

            LEFT JOIN athlete_profiles ap
                ON tp.athlete_profile_id = ap.id

            LEFT JOIN training_days td
                ON tp.id = td.program_id

            LEFT JOIN exercises e
                ON td.id = e.training_day_id

            WHERE ap.user_id = %s

            ORDER BY
                tp.id,
                td.day_number,
                e.exercise_order
            """,
            (user_id,)
        )

        rows = cursor.fetchall()

        programs = {}
        days = {}

        for row in rows:
            program_id = row["program_id"]

            if program_id not in programs:
                programs[program_id] = {
                    "id": program_id,
                    "title": row["program_title"],
                    "description": row["program_description"],
                    "duration_weeks": row["duration_weeks"],
                    "created_at": row["created_at"],
                    "days": []
                }

            if row["training_day_id"] is not None:
                day_id = row["training_day_id"]

                if day_id not in days:
                    day = {
                        "id": day_id,
                        "day_number": row["day_number"],
                        "title": row["day_title"],
                        "description": row["day_description"],
                        "exercises": []
                    }

                    days[day_id] = day
                    programs[program_id]["days"].append(day)

                if row["exercise_id"] is not None:
                    days[day_id]["exercises"].append({
                        "id": row["exercise_id"],
                        "exercise_name": row["exercise_name"],
                        "sets": row["sets"],
                        "repetitions": row["repetitions"],
                        "rest_seconds": row["rest_seconds"],
                        "exercise_order": row["exercise_order"],
                        "notes": row["notes"]
                    })

        return list(programs.values())

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def get_training_program_by_id(user_id: int, program_id: int):
    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            """
            SELECT
                tp.id AS program_id,
                tp.title AS program_title,
                tp.description AS program_description,
                tp.duration_weeks,
                tp.created_at,

                td.id AS training_day_id,
                td.day_number,
                td.title AS day_title,
                td.description AS day_description,

                e.id AS exercise_id,
                e.exercise_name,
                e.sets,
                e.repetitions,
                e.rest_seconds,
                e.exercise_order,
                e.notes

            FROM training_programs tp

            LEFT JOIN athlete_profiles ap
                ON tp.athlete_profile_id = ap.id

            LEFT JOIN training_days td
                ON tp.id = td.program_id

            LEFT JOIN exercises e
                ON td.id = e.training_day_id

            WHERE ap.user_id = %s
            AND tp.id = %s

            ORDER BY
                td.day_number,
                e.exercise_order
            """,
            (user_id, program_id)
        )

        rows = cursor.fetchall()

        if not rows:
            return None

        program = {
            "id": rows[0]["program_id"],
            "title": rows[0]["program_title"],
            "description": rows[0]["program_description"],
            "duration_weeks": rows[0]["duration_weeks"],
            "created_at": rows[0]["created_at"],
            "days": []
        }

        days = {}

        for row in rows:
            if row["training_day_id"] is not None:
                day_id = row["training_day_id"]

                if day_id not in days:
                    day = {
                        "id": day_id,
                        "day_number": row["day_number"],
                        "title": row["day_title"],
                        "description": row["day_description"],
                        "exercises": []
                    }

                    days[day_id] = day
                    program["days"].append(day)

                if row["exercise_id"] is not None:
                    days[day_id]["exercises"].append({
                        "id": row["exercise_id"],
                        "exercise_name": row["exercise_name"],
                        "sets": row["sets"],
                        "repetitions": row["repetitions"],
                        "rest_seconds": row["rest_seconds"],
                        "exercise_order": row["exercise_order"],
                        "notes": row["notes"]
                    })

        return program

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def update_training_program(
    user_id: int,
    program_id: int,
    program: TrainingProgramCreate
):
    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        # 1. Check that the program belongs to this user.
        cursor.execute(
            """
            SELECT tp.id
            FROM training_programs tp
            JOIN athlete_profiles ap
                ON tp.athlete_profile_id = ap.id
            WHERE tp.id = %s
            AND ap.user_id = %s
            """,
            (program_id, user_id)
        )

        existing_program = cursor.fetchone()

        if not existing_program:
            return False

        # 2. Update the main program information.
        cursor.execute(
            """
            UPDATE training_programs
            SET title = %s,
                description = %s,
                duration_weeks = %s
            WHERE id = %s
            """,
            (
                program.title,
                program.description,
                program.duration_weeks,
                program_id
            )
        )

        # 3. Delete the old training days.
        # Their exercises are deleted automatically through ON DELETE CASCADE.
        cursor.execute(
            """
            DELETE FROM training_days
            WHERE program_id = %s
            """,
            (program_id,)
        )

        # 4. Insert the updated training days and exercises.
        for day in program.days:
            cursor.execute(
                """
                INSERT INTO training_days (
                    program_id,
                    day_number,
                    title,
                    description
                )
                VALUES (%s, %s, %s, %s)
                """,
                (
                    program_id,
                    day.day_number,
                    day.title,
                    day.description
                )
            )

            training_day_id = cursor.lastrowid

            for exercise in day.exercises:
                cursor.execute(
                    """
                    INSERT INTO exercises (
                        training_day_id,
                        exercise_name,
                        sets,
                        repetitions,
                        rest_seconds,
                        exercise_order,
                        notes
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        training_day_id,
                        exercise.exercise_name,
                        exercise.sets,
                        exercise.repetitions,
                        exercise.rest_seconds,
                        exercise.exercise_order,
                        exercise.notes
                    )
                )

        connection.commit()

        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def delete_training_program(user_id: int, program_id: int):
    connection = get_db_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        # 1. Delete only if the program belongs to this user.
        cursor.execute(
            """
            DELETE tp
            FROM training_programs tp
            JOIN athlete_profiles ap
                ON tp.athlete_profile_id = ap.id
            WHERE tp.id = %s
            AND ap.user_id = %s
            """,
            (program_id, user_id)
        )

        connection.commit()

        # 2. Check whether a program was deleted.
        return cursor.rowcount > 0

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()