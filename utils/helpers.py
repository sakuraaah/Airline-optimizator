import random
from datetime import datetime, timedelta

def get_random_date(start_date: datetime, end_date: datetime) -> datetime:
    delta_seconds = int((end_date - start_date).total_seconds())
    random_seconds = random.randint(0, delta_seconds)

    return start_date + timedelta(seconds=random_seconds)
