import os
import sqlite3
from tracker.models import Workout, Exercise


def get_connection(db_path):
    folder = os.path.dirname(db_path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
        

def init_db(db_path):
    conn = get_connection(db_path)
    cursor = conn.cursor()

#maakt een db als het nog niet bestaat
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            title TEXT NOT NULL,
            notes TEXT DEFAULT ''
        )
        """
    )

#maakt tweede db aan
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS exercises (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            workout_id INTEGER NOT NULL,
            name TEXT NOT NULL,
            sets INTEGER NOT NULL,
            reps INTEGER NOT NULL,
            weight REAL NOT NULL,
            FOREIGN KEY (workout_id) REFERENCES workouts (id) ON DELETE CASCADE
        )
        """
    )

    conn.commit()
    conn.close()
    
#workout toevoegen
def add_workout(db_path, workout):
    conn = get_connection(db_path)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO workouts (date, title, notes) VALUES (?, ?, ?)",
        (workout.date, workout.title, workout.notes),
    )
    workout.id = cursor.lastrowid
    conn.commit()
    conn.close()
    return workout.id

#al workout terugkrijgen
def get_all_workouts(db_path):
    conn = get_connection(db_path)
    cursor = conn.cursor()

    cursor.execute("SELECT id, date, title, notes FROM workouts ORDER BY date DESC, id DESC")
    rows = cursor.fetchall()
    conn.close()

    workouts = []
    for row in rows:
        item = Workout(
            date=row[1],
            title=row[2],
            notes=row[3],
            workout_id=row[0],
        )
        workouts.append(item)
    return workouts

def update_workout_notes(db_path, workout_id, new_notes):
    conn = get_connection(db_path)
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE workouts SET notes = ? WHERE id = ?",
        (new_notes, workout_id),
    )
    updated = cursor.rowcount

    conn.commit()
    conn.close()
    return updated > 0

def delete_workout(db_path, workout_id):
    conn = get_connection(db_path)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM workouts WHERE id = ?", (workout_id,))
    deleted = cursor.rowcount

    conn.commit()
    conn.close()
    return deleted > 0

def add_exercise(db_path, exercise):
    conn = get_connection(db_path)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO exercises (workout_id, name, sets, reps, weight)
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            exercise.workout_id,
            exercise.name,
            exercise.sets,
            exercise.reps,
            exercise.weight,
        ),
    )
    exercise.id = cursor.lastrowid

    conn.commit()
    conn.close()
    return exercise.id

def get_exercises_for_workout(db_path, workout_id):
    conn = get_connection(db_path)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, workout_id, name, sets, reps, weight
        FROM exercises
        WHERE workout_id = ?
        ORDER BY id ASC
        """,
        (workout_id,),
    )
    rows = cursor.fetchall()
    conn.close()

    exercises = []
    for row in rows:
        item = Exercise(
            workout_id=row[1],
            name=row[2],
            sets=row[3],
            reps=row[4],
            weight=row[5],
            exercise_id=row[0],
        )
        exercises.append(item)
    return exercises

def find_exercises_by_name(db_path, query):
    conn = get_connection(db_path)
    cursor = conn.cursor()

    pattern = "%" + query + "%"
    cursor.execute(
        """
        SELECT e.id, e.workout_id, e.name, e.sets, e.reps, e.weight, w.date, w.title
        FROM exercises e
        JOIN workouts w ON e.workout_id = w.id
        WHERE LOWER(e.name) LIKE LOWER(?)
        ORDER BY w.date ASC, e.id ASC
        """,
        (pattern,),
    )
    rows = cursor.fetchall()
    conn.close()

    results = []
    for row in rows:
        record = {
            "exercise_id": row[0],
            "workout_id": row[1],
            "name": row[2],
            "sets": row[3],
            "reps": row[4],
            "weight": row[5],
            "date": row[6],
            "workout_title": row[7],
        }
        results.append(record)
    return results

def update_exercise(db_path, exercise_id, sets, reps, weight):
    conn = get_connection(db_path)
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE exercises
        SET sets = ?, reps = ?, weight = ?
        WHERE id = ?
        """,
        (sets, reps, weight, exercise_id),
    )
    updated = cursor.rowcount

    conn.commit()
    conn.close()
    return updated > 0

def delete_exercise(db_path, exercise_id):
    conn = get_connection(db_path)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM exercises WHERE id = ?", (exercise_id,))
    deleted = cursor.rowcount

    conn.commit()
    conn.close()
    return deleted > 0
