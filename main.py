import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
from tabulate import tabulate
from helpers.database import PARTICIPANTS
from helpers.standing import get_users_rating
from helpers.register import register_user, withdraw_registration



load_dotenv()
token = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)



@bot.event
async def on_ready():
    print(f"We are ready to go in, {bot.user.name}")


@bot.command()
async def standing(ctx):
    table = tabulate(get_users_rating(),headers=["username","current_rating ","missing_rating"],tablefmt="psql")
    await ctx.send(f"""
```
{table}                   
```
""")


@bot.command()
async def register(ctx,*args):
    if len(args) < 2:
        
        await ctx.send("That commands does not look right, example useage: !register ishallwooopyoass blitz")

    else:
        # registration here
        if len(args) == 2:
            res = register_user(discord_username=ctx.message.author,lichess_username=args[0],timecontrol=args[1])
        else:
            res = register_user(discord_username=ctx.message.author,lichess_username=args[0],timecontrol=args[1],fixed_start=args[2])
        if res:
            await ctx.send(f"User {args[0]}, have registered to win GainIt300, with time control {args[1]}")
        else:
            await ctx.send(f"Your registration failed, maybe you already registered ?")
            
@bot.command()
async def withdraw(ctx):
    withdraw_registration(ctx.message.author)
    await ctx.send("you have withdrawn from GainIt300")

bot.run(token)