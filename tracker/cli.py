import os
from tracker.db import (
    add_exercise,
    add_workout,
    delete_exercise,
    delete_workout,
    find_exercises_by_name,
    get_all_workouts,
    get_exercises_for_workout,
    update_exercise,
    update_workout_notes,
)
from tracker.models import Exercise, Workout
from tracker.reports import (
    calculate_exercise_stats,
    export_progress_csv,
    export_workouts_csv,
    get_unique_exercise_names,
)

def read_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Enter a valid integer.")

def read_float(prompt):
    while True:
        raw = input(prompt).strip().replace(",", ".")
        try:
            return float(raw)
        except ValueError:
            print("Enter a valid number.")