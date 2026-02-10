#File for class models

class ExerciseEntry:
    def __init__(self, date, exercise, kind, value):
        self.date = date
        self.exercise = exercise
        self.value = value


class Exerise:
    def __init__(self, exercise, kind):
        self.exercise = exercise 
        self.kind = kind # "reps" or "duration"

