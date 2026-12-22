class Workout:
    def __init__(self, date, title, notes="", workout_id=None):
        self.id = workout_id
        self.date = date
        self.title = title
        self.notes = notes
    
    def __str__(self):
        if self.notes:
            return f"[{self.id}] {self.date} - {self.title} | {self.notes}"
        return f"[{self.id}] {self.date} - {self.title}"
    
class Exercise:
    def __init__(self, workout_id, name, sets, reps, weight, exercise_id=None):
        self.id = exercise_id
        self.workout_id = workout_id
        self.name = name
        self.sets = sets
        self.reps = reps
        self.weight = weight
        
    def total_volume(self):
        return self.sets * self.reps * self.weight