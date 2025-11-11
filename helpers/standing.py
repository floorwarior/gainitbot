"""pulls the data from the lichess api, updates the values
    pulls some data from the database

    table structure: 
    | username | starting rating | timecontrol |

"""
from tabulate import tabulate


import requests
try:
    from helpers.database import PARTICIPANTS
except:
    from database import PARTICIPANTS
import time


def pull_from_api(username):
    """gets all the user data, and in real time"""

    pull = requests.get(f"https://lichess.org/api/user/{username}")
    if pull.status_code == 429:
        time.sleep(65)
        return pull_from_api(username)
    else:
        return pull.json()

def get_users_rating():
    data = PARTICIPANTS.get_rows()
    standing_data = [[] for i in range(0,len(data))]
    for i,row in enumerate(data):
        _,lichess_username,timecontrol,starting_rating = row
        userdata = pull_from_api(lichess_username)
        current_rating = userdata["perfs"][timecontrol]["rating"]
        target_rating = int(starting_rating)+300  
        diff = target_rating- int(current_rating)
        standing_data[i] = [lichess_username,current_rating,diff]
    return sorted(standing_data, key=lambda x: x[-1])


def show_user(username):
    """retunrs a singular user"""
    theuser = PARTICIPANTS.find_where(col_name=PARTICIPANTS.col_names,conditions=["username = ?"],values=[username],getall=False)
    return tabulate(theuser,headers=PARTICIPANTS.col_names)


if __name__ == "__main__":
    res = get_users_rating()
    print(res)
