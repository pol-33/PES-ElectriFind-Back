import pandas as pd
from sodapy import Socrata
from typing import List, Set
from src.users.models import UserManager 
from src.users.models import UserData

def changePassword(user_email: str, old: str, new: str) -> bool:
    user = UserData.objects.get(email=user_email)

    if (user.check_password(old)):
        user.set_password(new)
        user.save()
        return True
    else:
        return False
        
def editProfile(user_email: str, nom: str) -> bool:
    user = UserData.objects.get(email=user_email)

    if nom is not None:
        print('fet')
        user.name = nom
        user.save()
        print(user.name)
        return True
    else:
        print('no')
        return False
        
    
