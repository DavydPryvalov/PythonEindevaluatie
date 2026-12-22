import os
from tracker.models import Workout, Exercise

def get_connection(db_path):
    folder = os.path.dirname(db_path)
    if folder:
        os.makedirs(folder, exist_ok=True)