
# ATHLIX - Personalized Training Recommendation Engine

LEVEL_SETTINGS = {
    "Beginner": {
        "sets": 2,
        "rest_adjustment_seconds": 30,
        "description": "A beginner-friendly schedule focused on learning technique and building consistency."
    },
    "Intermediate": {
        "sets": 3,
        "rest_adjustment_seconds": 0,
        "description": "A balanced schedule focused on improving fitness, strength and performance."
    },
    "Advanced": {
        "sets": 4,
        "rest_adjustment_seconds": -15,
        "description": "A challenging schedule focused on developing performance and training capacity."
    }
}


TRAINING_PLANS = {
    "Boxing": [
        {
            "title": "Boxing Fundamentals",
            "focus": "Technique, coordination and footwork",
            "exercises": [
                ("Shadow Boxing", "3 rounds x 2 minutes", 60),
                ("Jump Rope", "5 minutes", 60),
                ("Footwork Drills", "3 rounds x 2 minutes", 60),
                ("Push-ups", "10-15 repetitions", 60)
            ]
        },
        {
            "title": "Boxing Conditioning",
            "focus": "Cardiovascular endurance and conditioning",
            "exercises": [
                ("Jump Rope", "5 minutes", 60),
                ("Shadow Boxing", "3 rounds x 2 minutes", 60),
                ("Bodyweight Squats", "15 repetitions", 60),
                ("Plank", "30 seconds", 60)
            ]
        },
        {
            "title": "Boxing Strength and Speed",
            "focus": "Strength, speed and coordination",
            "exercises": [
                ("Push-ups", "10-15 repetitions", 60),
                ("Squats", "15 repetitions", 60),
                ("Shadow Boxing", "3 rounds x 2 minutes", 60),
                ("Mountain Climbers", "20 repetitions", 60)
            ]
        }
    ],

    "Football": [
        {
            "title": "Football Skills",
            "focus": "Ball control, passing and coordination",
            "exercises": [
                ("Ball Control Drills", "10 minutes", 60),
                ("Passing Practice", "10 minutes", 60),
                ("Dribbling Drills", "10 minutes", 60),
                ("Bodyweight Squats", "15 repetitions", 60)
            ]
        },
        {
            "title": "Football Conditioning",
            "focus": "Endurance, speed and agility",
            "exercises": [
                ("Light Jogging", "10 minutes", 60),
                ("Shuttle Runs", "5 repetitions", 90),
                ("High Knees", "30 seconds", 60),
                ("Plank", "30 seconds", 60)
            ]
        },
        {
            "title": "Football Strength",
            "focus": "Lower-body strength and stability",
            "exercises": [
                ("Squats", "15 repetitions", 60),
                ("Reverse Lunges", "10 repetitions per leg", 60),
                ("Calf Raises", "15 repetitions", 60),
                ("Glute Bridges", "15 repetitions", 60)
            ]
        }
    ],

    "Cycling": [
        {
            "title": "Endurance Ride",
            "focus": "Aerobic endurance",
            "exercises": [
                ("Steady Cycling", "20 minutes", 120),
                ("Easy Cycling", "5 minutes", 60),
                ("Plank", "30 seconds", 60)
            ]
        },
        {
            "title": "Cycling Intervals",
            "focus": "Cardiovascular fitness and speed",
            "exercises": [
                ("Warm-up Cycling", "5 minutes", 60),
                ("Moderate Cycling", "3 rounds x 3 minutes", 120),
                ("Easy Cycling", "5 minutes", 60)
            ]
        },
        {
            "title": "Cycling Strength",
            "focus": "Leg strength and core stability",
            "exercises": [
                ("Bodyweight Squats", "15 repetitions", 60),
                ("Reverse Lunges", "10 repetitions per leg", 60),
                ("Glute Bridges", "15 repetitions", 60),
                ("Plank", "30 seconds", 60)
            ]
        }
    ]
}


def generate_recommendation(profile: dict) -> dict:
    """
    Generate a personalized weekly training recommendation
    using the athlete's saved profile.
    """

    sport = profile["sport"]
    level = profile["level"]
    training_days = profile["training_days"]

    if sport not in TRAINING_PLANS:
        raise ValueError("Unsupported sport.")

    if level not in LEVEL_SETTINGS:
        raise ValueError("Unsupported training level.")

    if not isinstance(training_days, int) or not 1 <= training_days <= 7:
        raise ValueError("Training days must be between 1 and 7.")

    level_settings = LEVEL_SETTINGS[level]
    available_sessions = TRAINING_PLANS[sport]

    # Spread training sessions across a seven-day week.
    training_positions = [
        round(i * 7 / training_days)
        for i in range(training_days)
    ]

    schedule = []
    session_count = 0

    for week_day in range(7):
        if week_day not in training_positions:
            continue

        session = available_sessions[session_count % len(available_sessions)]
        exercises = []

        for name, repetitions, session_rest in session["exercises"]:
            exercises.append({
                "exercise_name": name,
                "sets": level_settings["sets"],
                "repetitions": repetitions,
                "rest_seconds": max(
                    30,
                    session_rest + level_settings["rest_adjustment_seconds"]
                ),
            })

        schedule.append({
            "day_number": week_day + 1,
            "is_rest_day": False,
            "title": session["title"],
            "focus": session["focus"],
            "exercises": exercises,
        })

        session_count += 1

    # Add explicit rest days to complete the weekly schedule.
    training_schedule = {day["day_number"]: day for day in schedule}

    weekly_schedule = []

    for day_number in range(1, 8):
        if day_number in training_schedule:
            weekly_schedule.append(training_schedule[day_number])
        else:
            weekly_schedule.append({
                "day_number": day_number,
                "is_rest_day": True,
                "title": "Rest Day",
                "focus": "Recovery and muscle repair",
                "exercises": [],
            })

    return {
        "sport": sport,
        "level": level,
        "training_days": training_days,
        "description": level_settings["description"],
        "schedule": weekly_schedule,
        "safety_note": (
            "Start each session with a warm-up and finish with a cool-down. "
            "Adjust exercise intensity to your fitness level and allow recovery "
            "between demanding sessions. Rest days are included when your "
            "selected training frequency allows them."
        )
    }
