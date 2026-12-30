from tracker.db import add_exercise, add_workout, init_db
from tracker.models import Exercise, Workout

DB_PATH = "sample_fitness.db"


def main():
    init_db(DB_PATH)

    w1 = add_workout(DB_PATH, Workout("2026-12-10", "Push Day", "Good energy"))
    w2 = add_workout(DB_PATH, Workout("2026-12-12", "Pull Day", "Felt strong"))
    w3 = add_workout(DB_PATH, Workout("2026-12-15", "Leg Day", ""))

    add_exercise(DB_PATH, Exercise(w1, "Bench Press", 4, 8, 70.0))
    add_exercise(DB_PATH, Exercise(w1, "Overhead Press", 3, 10, 40.0))
    add_exercise(DB_PATH, Exercise(w2, "Barbell Row", 4, 8, 65.0))
    add_exercise(DB_PATH, Exercise(w2, "Lat Pulldown", 3, 12, 55.0))
    add_exercise(DB_PATH, Exercise(w3, "Squat", 4, 6, 95.0))

    print(f"Created {DB_PATH} with 3 workouts and 5 exercises.")


if __name__ == "__main__":
    main()