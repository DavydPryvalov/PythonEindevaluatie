import csv
import os
from tracker.db import find_exercises_by_name, get_all_workouts, get_exercises_for_workout


def get_unique_exercise_names(db_path):
    workouts = get_all_workouts(db_path)
    names = set()

    for workout in workouts:
        exercises = get_exercises_for_workout(db_path, workout.id)
        for ex in exercises:
            names.add(ex.name)

    result = list(names)
    result.sort()
    return result

def calculate_exercise_stats(records):
    if not records:
        return {
            "sessions": 0,
            "max_weight": 0,
            "total_volume": 0,
            "latest_weight": 0,
        }

    max_weight = 0
    total_volume = 0

    for row in records:
        weight = row["weight"]
        volume = row["sets"] * row["reps"] * weight
        if weight > max_weight:
            max_weight = weight
        total_volume = total_volume + volume

    latest_weight = records[-1]["weight"]

    return {
        "sessions": len(records),
        "max_weight": max_weight,
        "total_volume": round(total_volume, 1),
        "latest_weight": latest_weight,
    }


def export_workouts_csv(db_path, output_path):
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    workouts = get_all_workouts(db_path)

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow([
            "workout_id",
            "date",
            "workout_title",
            "notes",
            "exercise_id",
            "exercise_name",
            "sets",
            "reps",
            "weight",
            "total_volume",
        ])

        for workout in workouts:
            exercises = get_exercises_for_workout(db_path, workout.id)
            if not exercises:
                writer.writerow([
                    workout.id,
                    workout.date,
                    workout.title,
                    workout.notes,
                    "",
                    "",
                    "",
                    "",
                    "",
                    0,
                ])
            else:
                for ex in exercises:
                    writer.writerow([
                        workout.id,
                        workout.date,
                        workout.title,
                        workout.notes,
                        ex.id,
                        ex.name,
                        ex.sets,
                        ex.reps,
                        ex.weight,
                        round(ex.total_volume(), 1),
                    ])

    return output_path


def export_progress_csv(db_path, exercise_name, output_path):
    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    records = find_exercises_by_name(db_path, exercise_name)

    with open(output_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file, delimiter=";")
        writer.writerow([
            "date",
            "workout_title",
            "exercise_name",
            "sets",
            "reps",
            "weight",
            "total_volume",
        ])

        for row in records:
            volume = row["sets"] * row["reps"] * row["weight"]
            writer.writerow([
                row["date"],
                row["workout_title"],
                row["name"],
                row["sets"],
                row["reps"],
                row["weight"],
                round(volume, 1),
            ])

    return output_path