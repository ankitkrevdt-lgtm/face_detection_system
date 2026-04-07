import json
import pickle
import os
from typing import Dict

from core.config import NAMES_PKL
NAME_PKL = "names.pkl"
USERS_JSON = "users.json"
def load_users() -> Dict[int,str]:
    if os.path.exists(USERS_JSON):
        try:
            with open(USERS_JSON,'r') as f:
                users = json.load(f)
                print(f"Loaded {len(users)} users from JSON")
        except:
            pass
    if os.path.exists(NAMES_PKL):
        with open(NAME_PKL, 'rb') as f:
            users =  pickle.load(f)
            print(f"Loaded {len(users)} users from pickle")
            return users
    return {}
def save_users(users: Dict[int, str]):
    json_users = {str(k): v for k, v in users.items()}
    with open(USERS_JSON, 'w') as f:
        json.dump(json_users,f, indent=2)
    with open(NAMES_PKL, 'wb') as f:
        pickle.dump(users, f)
    print(f"Saved {len(users)} users -> pickle + JSON")
if os.path.exists(NAMES_PKL) and not os.path.exists(USERS_JSON):
    users = pickle.load(open(NAMES_PKL, 'rb'))
    save_users(users)
    print("Auto migrated pickle JSON + pickle")
