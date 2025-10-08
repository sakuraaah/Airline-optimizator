import random
from datetime import datetime, timedelta

def get_random_date(start_date: datetime, end_date: datetime) -> datetime:
    delta_seconds = int((end_date - start_date).total_seconds())
    random_seconds = random.randint(0, delta_seconds)

    return start_date + timedelta(seconds=random_seconds)

def sliding_tuples(lst, n=2):
    return [tuple(lst[i:i+n]) for i in range(len(lst)-n+1)]
