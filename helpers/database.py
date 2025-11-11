try:
    from helpers.databaselogic import dbModel
except:
    from databaselogic import dbModel


PARTICIPANTS = dbModel(
    db_name="databases/gainit3002025.db",
    table_name="gainit300",
    col_names=["discord_username","lichess_username","timecontrol","starting_rating"],
    col_type=["TEXT PRIMARY KEY","TEXT UNIQUE","TEXT","TEXT"]
)
"""columns: \n
| discord_username | lichess_username | timecontrol | starting_rating | \n
| joedoe1234 | joedoechess | blitz | 1844 |
"""
