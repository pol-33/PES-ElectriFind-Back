import pandas as pd
from sodapy import Socrata
from typing import List, Set
from src.users.models import UserData
from src.users.models import UserManager 

def delete_user(email: str) -> None:
    try:
        user = UserData.objects.get(email=email)
        user.delete()
    except UserData.DoesNotExist:
        raise ValueError("User does not exist")
    except Exception as e:
        raise e


def change_password(user_email: str, old: str, new: str) -> bool:
    user = UserData.objects.get(email=user_email)

    if user.check_password(old):
        user.set_password(new)
        user.save()
        return True
    else:
        return False
        
def edit_profile(user_email: str, nom: str) -> bool:
    user = UserData.objects.get(email=user_email)

    if nom is not None:
        user.name = nom
        user.save()
        return True
    else:
        return False
