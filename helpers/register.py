"""puts the user in the database if they are not alredy inside it, """


allowed_time_controls = ["blitz","bullet","rapid",""]
try:

    from helpers.database import PARTICIPANTS
except:
    from database import PARTICIPANTS

try:

    from helpers.standing import pull_from_api
except:
    from standing import pull_from_api


def register_user(discord_username,lichess_username,timecontrol,fixed_start=None):
    userdata = pull_from_api(lichess_username)

    starting_rating = str(userdata["perfs"][timecontrol]["rating"])
    if fixed_start:
        starting_rating = fixed_start

    res = PARTICIPANTS.create_new_entry(
        {
            "discord_username":str(discord_username),
            "lichess_username":str(lichess_username),
            "timecontrol":str(timecontrol),
            "starting_rating":starting_rating
        }
    )
    if res:
        return f"{lichess_username} has registered with [{timecontrol}]  [ OK ]"
    else:
        return f"you are already registered for gain in 300 [ NOT OK ]"
    
def withdraw_registration(discord_username):
    """removes the user you registered with from the competition"""
    if PARTICIPANTS.delete(conditions=["discord_username = ?"],values=[str(discord_username)]):
        return "you have withdrawn from GainIt300"
    else:
        return "some error prevented you from withdrawing"
