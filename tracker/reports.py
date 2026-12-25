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