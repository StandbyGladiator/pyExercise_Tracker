#File for class models

class ExerciseEntry:
    def __init__(self, date, exercise, kind, value):
        self.date = date
        self.exercise = exercise
        self.kind = kind # "reps" or "duration"
        self.value = value
