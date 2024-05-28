from random import randint
import pandas as pd
from sodapy import Socrata
from typing import List, Set
from src.users.models import UserData, UserManager , RecuperationCode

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

def generate_recuperate_code(user_email: str):
    user = UserData.objects.get(email=user_email)

    generated_code = str(randint(10**(5-1), (10**5)-1))
    
    try:
        rc = RecuperationCode.objects.get(user=user)
        rc.update_code(generated_code)
        #rc.save()
        print(generated_code)
    except RecuperationCode.DoesNotExist:
        rc = RecuperationCode(user=user, code=generated_code)
        rc.save()
        print(generated_code)
    #send mail to the user's 'email' with the generated code 'generated_code'

def forgot_password(user_email: str, code: str, new: str) -> bool:
    user = UserData.objects.get(email=user_email)
    rc = RecuperationCode.objects.get(user=user)
    if rc.code == code:
        user.set_password(new)
        user.save()
        rc.delete()
        return True
    else:
        return False
