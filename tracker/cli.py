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
            
def handle_add_workout(db_path):
    date = input("Date (YYYY-MM-DD): ").strip()
    title = input("Workout title: ").strip()
    notes = input("Notes (optional): ").strip()

    if not date or not title:
        print("Date and title are required.")
        return

    workout = Workout(date=date, title=title, notes=notes)
    workout_id = add_workout(db_path, workout)
    print("Saved: " + str(Workout(date=date, title=title, notes=notes, workout_id=workout_id)))
    
def handle_list_workouts(db_path):
    workouts = get_all_workouts(db_path)
    if not workouts:
        print("No workouts found.")
        return

    for workout in workouts:
        print(str(workout))
        exercises = get_exercises_for_workout(db_path, workout.id)
        for ex in exercises:
            print("   " + str(ex))
            