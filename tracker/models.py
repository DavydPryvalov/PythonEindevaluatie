class Workout:
    def __init__(self, date, title, notes="", workout_id=None):
        self.id = workout_id
        self.date = date
        self.title = title
        self.notes = notes
    
    def __str__(self):
        text = "Training #" + str(self.id) + ": " + self.date + " - " + self.title
        if self.notes:
            text = text + " (Note: " + self.notes + ")"
        return text
    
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
    
    def __str__(self):
        volume = round(self.total_volume(), 1)
        return (
            "Exercise #" + str(self.id) + ": " + self.name
            + " | " + str(self.sets) + " sets x " + str(self.reps) + " reps"
            + " | " + str(self.weight) + " kg"
            + " | Total: " + str(volume) + " kg"
        )