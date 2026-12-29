# ATHLIX - Sport- and level-specific training recommendations
#
# These are general fitness templates, not individualized medical or coaching
# prescriptions. Athletes should adapt intensity to their ability and recover
# between demanding sessions.

LEVEL_SETTINGS = {
    "Beginner": {
        "description": "Build technique, movement quality and consistency with manageable training volume.",
        "intensity": "Low to moderate",
    },
    "Intermediate": {
        "description": "Develop sport-specific fitness, technical consistency and strength with progressive workload.",
        "intensity": "Moderate to challenging",
    },
    "Advanced": {
        "description": "Develop performance with higher-quality technical work, demanding intervals and greater training volume.",
        "intensity": "Challenging; prioritize recovery",
    },
}


def exercise(name: str, sets: int, repetitions: str, rest_seconds: int) -> dict:
    return {
        "exercise_name": name,
        "sets": sets,
        "repetitions": repetitions,
        "rest_seconds": rest_seconds,
    }


# Three different sessions per sport and level. The sessions rotate across
# the athlete's selected training days instead of repeating one generic plan.
TRAINING_PLANS = {
    "Boxing": {
        "Beginner": [
            {
                "title": "Boxing Basics and Footwork",
                "focus": "Stance, guard, balance and basic movement",
                "duration_minutes": 35,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "5 minutes", 30),
                    exercise("Boxing Stance and Guard Practice", 3, "2 minutes", 60),
                    exercise("Basic Forward, Backward and Lateral Footwork", 3, "2 minutes", 60),
                    exercise("Shadow Boxing - Jab and Cross", 3, "2-minute rounds", 60),
                    exercise("Easy Cool-down and Mobility", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Boxing Coordination and Conditioning",
                "focus": "Coordination, basic combinations and aerobic fitness",
                "duration_minutes": 35,
                "exercises": [
                    exercise("Dynamic Warm-up and Light Skipping", 1, "5 minutes", 30),
                    exercise("Jump Rope - Easy Rhythm", 3, "2 minutes", 60),
                    exercise("Shadow Boxing - Jab, Cross and Reset", 3, "2-minute rounds", 60),
                    exercise("Bodyweight Squats", 2, "10-12 repetitions", 60),
                    exercise("Front Plank", 2, "20-30 seconds", 45),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Boxing Technique and Full-body Basics",
                "focus": "Controlled punching technique and foundational strength",
                "duration_minutes": 35,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "5 minutes", 30),
                    exercise("Shadow Boxing - Technique Focus", 3, "2-minute rounds", 60),
                    exercise("Push-ups (use an incline if needed)", 2, "6-10 repetitions", 60),
                    exercise("Reverse Lunges", 2, "8 repetitions per leg", 60),
                    exercise("Dead Bug", 2, "8 repetitions per side", 45),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
        ],
        "Intermediate": [
            {
                "title": "Boxing Combinations and Movement",
                "focus": "Combination flow, defensive movement and ring footwork",
                "duration_minutes": 45,
                "exercises": [
                    exercise("Dynamic Warm-up and Skipping", 1, "7 minutes", 30),
                    exercise("Jump Rope", 3, "3-minute rounds", 60),
                    exercise("Shadow Boxing - 3-4 Punch Combinations", 4, "3-minute rounds", 60),
                    exercise("Slip, Roll and Step-out Drills", 3, "2-minute rounds", 60),
                    exercise("Push-ups", 3, "12-15 repetitions", 60),
                    exercise("Cool-down and Shoulder Mobility", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Boxing Conditioning Intervals",
                "focus": "Repeat-effort conditioning and punch output",
                "duration_minutes": 45,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "7 minutes", 30),
                    exercise("Jump Rope Intervals", 4, "2 minutes on / 1 minute easy", 60),
                    exercise("Shadow Boxing - High/Low Pace Rounds", 4, "3-minute rounds", 60),
                    exercise("Mountain Climbers", 3, "30 seconds", 45),
                    exercise("Squat to Calf Raise", 3, "15 repetitions", 60),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Boxing Strength and Core",
                "focus": "Whole-body strength, trunk control and punch stability",
                "duration_minutes": 45,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "7 minutes", 30),
                    exercise("Push-ups", 3, "12-18 repetitions", 60),
                    exercise("Reverse Lunges", 3, "10 repetitions per leg", 60),
                    exercise("Glute Bridges", 3, "15 repetitions", 45),
                    exercise("Side Plank", 3, "30 seconds per side", 45),
                    exercise("Shadow Boxing - Relaxed Technique", 3, "2-minute rounds", 60),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
        ],
        "Advanced": [
            {
                "title": "Advanced Boxing Skill and Defense",
                "focus": "High-quality combinations, defensive reactions and angles",
                "duration_minutes": 55,
                "exercises": [
                    exercise("Dynamic Warm-up and Skipping", 1, "8 minutes", 30),
                    exercise("Jump Rope - Varied Footwork", 4, "3-minute rounds", 45),
                    exercise("Shadow Boxing - Combination and Angle Changes", 5, "3-minute rounds", 60),
                    exercise("Slip, Roll, Counter and Exit Drills", 4, "2-minute rounds", 60),
                    exercise("Fast Technical Shadow Boxing", 3, "1-minute rounds", 60),
                    exercise("Cool-down", 1, "6 minutes", 30),
                ],
            },
            {
                "title": "Advanced Boxing Conditioning",
                "focus": "High-intensity repeat efforts while maintaining technique",
                "duration_minutes": 50,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "8 minutes", 30),
                    exercise("Jump Rope Intervals", 5, "3 minutes brisk / 1 minute easy", 60),
                    exercise("Shadow Boxing - Competition Pace", 5, "3-minute rounds", 75),
                    exercise("Burpees", 3, "10-12 repetitions", 75),
                    exercise("Mountain Climbers", 3, "40 seconds", 45),
                    exercise("Cool-down", 1, "6 minutes", 30),
                ],
            },
            {
                "title": "Advanced Boxing Strength and Power",
                "focus": "Explosive bodyweight strength, trunk stability and control",
                "duration_minutes": 50,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "8 minutes", 30),
                    exercise("Explosive Push-ups (or standard push-ups)", 4, "6-10 repetitions", 90),
                    exercise("Split Squats", 4, "10 repetitions per leg", 75),
                    exercise("Single-leg Glute Bridges", 3, "10 repetitions per leg", 60),
                    exercise("Side Plank with Reach", 3, "35 seconds per side", 45),
                    exercise("Shadow Boxing - Speed with Relaxed Form", 3, "2-minute rounds", 60),
                    exercise("Cool-down", 1, "6 minutes", 30),
                ],
            },
        ],
    },
    "Football": {
        "Beginner": [
            {
                "title": "Football Ball Mastery",
                "focus": "Comfort on the ball, balance and basic control",
                "duration_minutes": 35,
                "exercises": [
                    exercise("Light Jog and Dynamic Warm-up", 1, "5 minutes", 30),
                    exercise("Ball Touches - Inside and Outside of Both Feet", 3, "1 minute", 45),
                    exercise("Straight-line Dribbling", 4, "20 metres", 45),
                    exercise("Wall Passing - Both Feet", 3, "10 passes per foot", 45),
                    exercise("Bodyweight Squats", 2, "10 repetitions", 60),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Football Passing and First Touch",
                "focus": "Passing accuracy, receiving and scanning",
                "duration_minutes": 35,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "5 minutes", 30),
                    exercise("Wall Pass and First Touch", 4, "10 passes per foot", 45),
                    exercise("Receive Across the Body", 3, "8 repetitions per side", 45),
                    exercise("Dribble and Stop Under Control", 3, "2 minutes", 45),
                    exercise("Front Plank", 2, "20-30 seconds", 45),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Football Movement and Basic Fitness",
                "focus": "Coordination, safe acceleration and lower-body foundations",
                "duration_minutes": 35,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "5 minutes", 30),
                    exercise("Low-speed Shuttle Runs", 4, "10 metres out and back", 60),
                    exercise("Lateral Shuffle", 3, "20 seconds", 45),
                    exercise("Reverse Lunges", 2, "8 repetitions per leg", 60),
                    exercise("Calf Raises", 2, "12 repetitions", 45),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
        ],
        "Intermediate": [
            {
                "title": "Football Technical Development",
                "focus": "First touch, close control and passing under movement",
                "duration_minutes": 45,
                "exercises": [
                    exercise("Dynamic Warm-up with Ball", 1, "7 minutes", 30),
                    exercise("Cone Dribbling - Both Feet", 4, "45 seconds", 45),
                    exercise("Wall Passing - One and Two Touch", 4, "12 passes per foot", 45),
                    exercise("First Touch into Space", 3, "10 repetitions per side", 45),
                    exercise("Juggling or Ball Control Challenge", 3, "2 minutes", 45),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Football Speed and Agility",
                "focus": "Acceleration, deceleration and change of direction",
                "duration_minutes": 45,
                "exercises": [
                    exercise("Dynamic Running Warm-up", 1, "8 minutes", 30),
                    exercise("Acceleration Runs", 5, "15 metres at fast controlled pace", 90),
                    exercise("5-10-5 Shuttle Drill", 4, "1 repetition", 90),
                    exercise("Lateral Shuffle and Turn", 3, "20 seconds", 60),
                    exercise("Single-leg Calf Raises", 3, "12 repetitions per leg", 45),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Football Strength and Stability",
                "focus": "Unilateral leg strength, posterior chain and core control",
                "duration_minutes": 45,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "7 minutes", 30),
                    exercise("Split Squats", 3, "10 repetitions per leg", 75),
                    exercise("Single-leg Romanian Deadlift (bodyweight)", 3, "8 repetitions per leg", 60),
                    exercise("Glute Bridges", 3, "15 repetitions", 60),
                    exercise("Calf Raises", 3, "15 repetitions", 45),
                    exercise("Side Plank", 3, "25 seconds per side", 45),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
        ],
        "Advanced": [
            {
                "title": "Advanced Football Technical Speed",
                "focus": "Fast ball control, scanning and execution under fatigue",
                "duration_minutes": 55,
                "exercises": [
                    exercise("Dynamic Warm-up with Ball", 1, "8 minutes", 30),
                    exercise("Tight-space Dribbling", 4, "60 seconds", 45),
                    exercise("One-touch and Two-touch Passing", 5, "15 passes per foot", 45),
                    exercise("Receive, Turn and Accelerate", 4, "8 repetitions per side", 60),
                    exercise("Dribble and Finish Simulation", 4, "45 seconds", 60),
                    exercise("Cool-down", 1, "6 minutes", 30),
                ],
            },
            {
                "title": "Advanced Football Speed and Repeat Efforts",
                "focus": "High-quality acceleration and repeated sprint ability",
                "duration_minutes": 50,
                "exercises": [
                    exercise("Dynamic Sprint Warm-up", 1, "10 minutes", 30),
                    exercise("Acceleration Sprints", 6, "20 metres", 120),
                    exercise("Change-of-direction Shuttle", 4, "1 repetition", 120),
                    exercise("Repeated Runs", 4, "30 seconds fast / 60 seconds walk", 90),
                    exercise("Lateral Bounds (controlled landing)", 3, "8 repetitions per side", 75),
                    exercise("Cool-down", 1, "6 minutes", 30),
                ],
            },
            {
                "title": "Advanced Football Strength and Injury Resilience",
                "focus": "Single-leg strength, hamstring and calf capacity, trunk stability",
                "duration_minutes": 50,
                "exercises": [
                    exercise("Dynamic Warm-up", 1, "8 minutes", 30),
                    exercise("Split Squats", 4, "8-10 repetitions per leg", 90),
                    exercise("Single-leg Hip Hinge", 3, "10 repetitions per leg", 75),
                    exercise("Hamstring Walkouts", 3, "8 repetitions", 75),
                    exercise("Single-leg Calf Raises", 4, "12 repetitions per leg", 60),
                    exercise("Side Plank", 3, "40 seconds per side", 45),
                    exercise("Cool-down", 1, "6 minutes", 30),
                ],
            },
        ],
    },
    "Cycling": {
        "Beginner": [
            {
                "title": "Cycling Aerobic Foundation",
                "focus": "Comfortable endurance and steady pacing",
                "duration_minutes": 35,
                "exercises": [
                    exercise("Easy Cycling Warm-up", 1, "5 minutes", 30),
                    exercise("Steady Easy Ride", 1, "20 minutes at conversational pace", 60),
                    exercise("Easy Spin", 1, "5 minutes", 30),
                    exercise("Mobility and Cool-down", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Cycling Cadence and Control",
                "focus": "Smooth pedaling and comfortable cadence changes",
                "duration_minutes": 30,
                "exercises": [
                    exercise("Easy Cycling Warm-up", 1, "5 minutes", 30),
                    exercise("Comfortable Cadence Blocks", 4, "2 minutes smooth / 2 minutes easy", 60),
                    exercise("Easy Cycling", 1, "10 minutes", 30),
                    exercise("Cool-down", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Cycling Mobility and Basic Strength",
                "focus": "Core and leg foundations to support riding",
                "duration_minutes": 30,
                "exercises": [
                    exercise("Easy Cycling", 1, "8 minutes", 30),
                    exercise("Bodyweight Squats", 2, "10 repetitions", 60),
                    exercise("Reverse Lunges", 2, "8 repetitions per leg", 60),
                    exercise("Glute Bridges", 2, "12 repetitions", 45),
                    exercise("Front Plank", 2, "20-30 seconds", 45),
                    exercise("Easy Spin and Cool-down", 1, "5 minutes", 30),
                ],
            },
        ],
        "Intermediate": [
            {
                "title": "Cycling Endurance Ride",
                "focus": "Aerobic endurance and steady effort control",
                "duration_minutes": 55,
                "exercises": [
                    exercise("Easy Cycling Warm-up", 1, "10 minutes", 30),
                    exercise("Steady Endurance Ride", 1, "35 minutes at conversational to moderate pace", 60),
                    exercise("Easy Spin", 1, "10 minutes", 30),
                ],
            },
            {
                "title": "Cycling Tempo Intervals",
                "focus": "Sustained moderate-hard efforts and pacing",
                "duration_minutes": 45,
                "exercises": [
                    exercise("Easy Cycling Warm-up", 1, "10 minutes", 30),
                    exercise("Tempo Intervals", 3, "6 minutes comfortably hard / 3 minutes easy", 90),
                    exercise("Easy Spin", 1, "8 minutes", 30),
                ],
            },
            {
                "title": "Cycling Strength and Stability",
                "focus": "Leg strength, hip stability and trunk endurance",
                "duration_minutes": 40,
                "exercises": [
                    exercise("Easy Cycling", 1, "8 minutes", 30),
                    exercise("Split Squats", 3, "10 repetitions per leg", 75),
                    exercise("Hip Hinge (bodyweight)", 3, "12 repetitions", 60),
                    exercise("Glute Bridges", 3, "15 repetitions", 45),
                    exercise("Dead Bug", 3, "10 repetitions per side", 45),
                    exercise("Easy Spin", 1, "5 minutes", 30),
                ],
            },
        ],
        "Advanced": [
            {
                "title": "Advanced Cycling Endurance",
                "focus": "Longer aerobic work and disciplined pacing",
                "duration_minutes": 75,
                "exercises": [
                    exercise("Easy Cycling Warm-up", 1, "15 minutes", 30),
                    exercise("Steady Endurance Ride", 1, "50 minutes at controlled endurance pace", 60),
                    exercise("Easy Spin", 1, "10 minutes", 30),
                ],
            },
            {
                "title": "Advanced Cycling Threshold Intervals",
                "focus": "Sustained hard efforts with controlled recovery",
                "duration_minutes": 60,
                "exercises": [
                    exercise("Progressive Cycling Warm-up", 1, "15 minutes", 30),
                    exercise("Threshold Intervals", 4, "8 minutes hard and controlled / 4 minutes easy", 120),
                    exercise("Easy Spin", 1, "5 minutes", 30),
                ],
            },
            {
                "title": "Advanced Cycling Strength and Core",
                "focus": "Single-leg strength, hip control and trunk stability",
                "duration_minutes": 50,
                "exercises": [
                    exercise("Easy Cycling", 1, "10 minutes", 30),
                    exercise("Split Squats", 4, "8-10 repetitions per leg", 90),
                    exercise("Single-leg Glute Bridges", 3, "10 repetitions per leg", 60),
                    exercise("Single-leg Calf Raises", 3, "15 repetitions per leg", 60),
                    exercise("Side Plank", 3, "40 seconds per side", 45),
                    exercise("Easy Spin", 1, "5 minutes", 30),
                ],
            },
        ],
    },
}


def generate_recommendation(profile: dict) -> dict:
    """Generate a sport- and level-specific seven-day training schedule."""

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
    available_sessions = TRAINING_PLANS[sport][level]

    # Spread selected sessions across the week and rotate through distinct
    # session types (rather than repeating the same workout every day).
    training_positions = [
        round(i * 7 / training_days)
        for i in range(training_days)
    ]

    weekly_schedule = []
    session_count = 0

    for day_number in range(1, 8):
        if day_number not in [position + 1 for position in training_positions]:
            weekly_schedule.append({
                "day_number": day_number,
                "is_rest_day": True,
                "title": "Rest and Recovery",
                "focus": "Allow your body to recover before the next training session.",
                "exercises": [],
            })
            continue

        session = available_sessions[session_count % len(available_sessions)]
        weekly_schedule.append({
            "day_number": day_number,
            "is_rest_day": False,
            "title": session["title"],
            "focus": session["focus"],
            "duration_minutes": session["duration_minutes"],
            "intensity": level_settings["intensity"],
            "exercises": session["exercises"],
        })
        session_count += 1

    return {
        "sport": sport,
        "level": level,
        "training_days": training_days,
        "description": level_settings["description"],
        "schedule": weekly_schedule,
        "safety_note": (
            "These are general training suggestions. Begin at a comfortable "
            "effort, prioritize correct technique, and increase workload gradually. "
            "Warm up before training and cool down afterward. Keep rest days for "
            "recovery; stop if you feel pain, dizziness or unusual discomfort. "
            "For cycling intervals, use a safe route or stationary bike."
        ),
    }
