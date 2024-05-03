import pandas as pd
from sodapy import Socrata
from typing import List, Set
from src.users.models import UserData

def delete_user(email: str) -> None:
    try:
        user = UserData.objects.get(email=email)
        user.delete()
    except UserData.DoesNotExist:
        raise ValueError("User does not exist")
    except Exception as e:
        raise e