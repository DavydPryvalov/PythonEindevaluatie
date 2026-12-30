import os
from tracker.db import add_exercise, add_workout, init_db
from tracker.models import Exercise, Workout

DB_PATH = "sample_fitness.db"


def main():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    init_db(DB_PATH)

    w1 = add_workout(DB_PATH, Workout("2026-12-01", "Upper Body A", "Baseline session"))
    w2 = add_workout(DB_PATH, Workout("2026-12-04", "Lower Body A", "Focus on depth"))
    w3 = add_workout(DB_PATH, Workout("2026-12-08", "Push Day", "Good energy"))
    w4 = add_workout(DB_PATH, Workout("2026-12-10", "Pull Day", "Felt strong"))
    w5 = add_workout(DB_PATH, Workout("2026-12-12", "Leg Day", ""))
    w6 = add_workout(DB_PATH, Workout("2026-12-15", "Rest / Mobility", "Empty workout for export test"))

    add_exercise(DB_PATH, Exercise(w1, "Bench Press", 4, 8, 60.0))
    add_exercise(DB_PATH, Exercise(w1, "Barbell Row", 4, 8, 57.5))
    add_exercise(DB_PATH, Exercise(w1, "Overhead Press", 3, 10, 35.0))

    add_exercise(DB_PATH, Exercise(w2, "Squat", 4, 6, 85.0))
    add_exercise(DB_PATH, Exercise(w2, "Romanian Deadlift", 3, 10, 70.0))

    add_exercise(DB_PATH, Exercise(w3, "Bench Press", 4, 8, 65.0))
    add_exercise(DB_PATH, Exercise(w3, "Overhead Press", 3, 10, 40.0))
    add_exercise(DB_PATH, Exercise(w3, "Triceps Pushdown", 3, 12, 25.0))

    add_exercise(DB_PATH, Exercise(w4, "Barbell Row", 4, 8, 62.5))
    add_exercise(DB_PATH, Exercise(w4, "Lat Pulldown", 3, 12, 55.0))

    add_exercise(DB_PATH, Exercise(w5, "Squat", 4, 6, 95.0))
    add_exercise(DB_PATH, Exercise(w5, "Bench Press", 3, 6, 70.0))

    print(f"Created {DB_PATH} with 6 workouts (1 empty) and 12 exercises.")


if __name__ == "__main__":
    main()