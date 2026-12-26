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
def handle_add_exercise(db_path):
    workout_id = read_int("Workout ID: ")
    name = input("Exercise name: ").strip()
    sets = read_int("Sets: ")
    reps = read_int("Reps: ")
    weight = read_float("Weight (kg): ")

    if not name:
        print("Exercise name is required.")
        return

    exercise = Exercise(
        workout_id=workout_id,
        name=name,
        sets=sets,
        reps=reps,
        weight=weight,
    )
    ex_id = add_exercise(db_path, exercise)
    exercise.id = ex_id
    print("Added: " + str(exercise))


def handle_progress(db_path):
    names = get_unique_exercise_names(db_path)
    if names:
        print("Known exercises: " + ", ".join(names))

    query = input("Exercise name to search: ").strip()
    if not query:
        print("Search query cannot be empty.")
        return

    records = find_exercises_by_name(db_path, query)
    if not records:
        print("No matching exercise records found.")
        return

    for row in records:
        volume = round(row["sets"] * row["reps"] * row["weight"], 1)
        line = (
            row["date"]
            + " | "
            + row["workout_title"]
            + " | "
            + row["name"]
            + " | "
            + str(row["sets"])
            + "x"
            + str(row["reps"])
            + " @ "
            + str(row["weight"])
            + " kg | Total: "
            + str(volume)
            + " kg"
        )
        print(line)

    stats = calculate_exercise_stats(records)
    print(
        "Summary -> Sessions: "
        + str(stats["sessions"])
        + ", Max: "
        + str(stats["max_weight"])
        + " kg, Latest: "
        + str(stats["latest_weight"])
        + " kg, Volume: "
        + str(stats["total_volume"])
        + " kg"
    )


def handle_update_workout_notes(db_path):
    workout_id = read_int("Workout ID: ")
    notes = input("New notes: ").strip()
    if update_workout_notes(db_path, workout_id, notes):
        print("Workout notes updated.")
    else:
        print("Workout not found.")


def handle_update_exercise(db_path):
    ex_id = read_int("Exercise ID: ")
    sets = read_int("New sets: ")
    reps = read_int("New reps: ")
    weight = read_float("New weight (kg): ")

    if update_exercise(db_path, ex_id, sets, reps, weight):
        print("Exercise updated.")
    else:
        print("Exercise not found.")


def handle_delete_workout(db_path):
    workout_id = read_int("Workout ID to delete: ")
    if delete_workout(db_path, workout_id):
        print("Workout deleted.")
    else:
        print("Workout not found.")


def handle_delete_exercise(db_path):
    ex_id = read_int("Exercise ID to delete: ")
    if delete_exercise(db_path, ex_id):
        print("Exercise deleted.")
    else:
        print("Exercise not found.")


def handle_export(db_path, reports_dir):
    print("1. Export all workouts to CSV")
    print("2. Export exercise progress to CSV")
    choice = input("Choose: ").strip()

    if choice == "1":
        path = os.path.join(reports_dir, "workouts_report.csv")
        export_workouts_csv(db_path, path)
        print("Exported to " + path)
    elif choice == "2":
        name = input("Exercise name: ").strip()
        if not name:
            print("Exercise name is required.")
            return
        safe_name = name.lower().replace(" ", "_")
        path = os.path.join(reports_dir, "progress_" + safe_name + ".csv")
        export_progress_csv(db_path, name, path)
        print("Exported to " + path)
    else:
        print("Unknown option.")


def print_menu():
    print("\n=== Workout Tracker ===")
    print("1. Add workout")
    print("2. Show all workouts")
    print("3. Add exercise to workout")
    print("4. Search exercise progress")
    print("5. Update workout notes")
    print("6. Update exercise")
    print("7. Delete workout")
    print("8. Delete exercise")
    print("9. Export CSV")
    print("0. Exit")


def run_cli(db_path, reports_dir):
    while True:
        print_menu()
        choice = input("Choice: ").strip()

        if choice == "1":
            handle_add_workout(db_path)
        elif choice == "2":
            handle_list_workouts(db_path)
        elif choice == "3":
            handle_add_exercise(db_path)
        elif choice == "4":
            handle_progress(db_path)
        elif choice == "5":
            handle_update_workout_notes(db_path)
        elif choice == "6":
            handle_update_exercise(db_path)
        elif choice == "7":
            handle_delete_workout(db_path)
        elif choice == "8":
            handle_delete_exercise(db_path)
        elif choice == "9":
            handle_export(db_path, reports_dir)
        elif choice == "0":
            print("Bye.")
            break
        else:
            print("Invalid choice.")