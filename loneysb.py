import discord
from discord.ext import commands
import time
import random
import asyncio
import subprocess
import os
import string
import sys
import re  
import json
import requests
import aiohttp
import socket
import pytz
import psutil 
import io
import textwrap
from io import BytesIO
import re
from typing import Dict
import openai
from openai import OpenAIError
import ssl
import base64
import urllib.parse
import re
import phonenumbers
import pycountry
from phonenumbers import (
    carrier,
    geocoder,
    number_type as get_number_type,
    PhoneNumberFormat,
    PhoneNumberType
)
from phonenumbers.timezone import time_zones_for_number
from datetime import datetime
from pytz import timezone
from discord.ext import commands, tasks
from colorama import Fore
from bs4 import BeautifulSoup
from fuzzywuzzy import process
from pypresence import Presence
from gtts import gTTS
from typing import Optional, Dict
import platform
import openai
import json
from pathlib import Path
from discord import Attachment
import matplotlib.pyplot as plt
from io import BytesIO
from discord.ext import commands
import matplotlib.dates as mdates
from aiohttp import FormData
from datetime import datetime, timedelta

import datetime
import time

prefix = '$'
intents = discord.Intents.default()
intents.messages = True
intents = discord.Intents.all()
intents.typing = True
intents.presences = False
bot = commands.Bot(command_prefix=prefix, self_bot=True, intents=discord.Intents.default())
token = "MTI5MjQ1NTc0MzQ4NzczNzk0OQ.GqRCZ3.VhrQlnaSeWxJVx5RMZPlVmwa0YnLrjkjcQmxsg"
VSC_APP_ID = "1376796289454575696"
@bot.remove_command('help')


@bot.event
async def on_ready():
    os.system("cls" if os.name == "nt" else "clear")  

    me = bot.user
    self_data["last_username"] = me.name
    self_data["last_avatar"] = str(me.avatar)
    self_data["username_history"].append(me.name)
    self_data["pfp_history"].append(str(me.avatar))
    self_data["aliases"].add(me.name)

    print(f"""
 ██╗ ██╗ ███╗   ███╗██╗   ██╗██████╗ ██████╗ ███████╗██████╗     ███████╗██╗  ██╗██╗██████╗ ███████╗                                 
████████╗████╗ ████║██║   ██║██╔══██╗██╔══██╗██╔════╝██╔══██╗    ██╔════╝██║ ██╔╝██║██╔══██╗██╔════╝                                 
╚██╔═██╔╝██╔████╔██║██║   ██║██████╔╝██║  ██║█████╗  ██████╔╝    ███████╗█████╔╝ ██║██║  ██║███████╗                                 
████████╗██║╚██╔╝██║██║   ██║██╔══██╗██║  ██║██╔══╝  ██╔══██╗    ╚════██║██╔═██╗ ██║██║  ██║╚════██║                                 
╚██╔═██╔╝██║ ╚═╝ ██║╚██████╔╝██║  ██║██████╔╝███████╗██║  ██║    ███████║██║  ██╗██║██████╔╝███████║                                 
 ╚═╝ ╚═╝ ╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝  ╚═╝    ╚══════╝╚═╝  ╚═╝╚═╝╚═════╝ ╚══════╝                                 
                                                                                                                                     
 ██╗ ██╗ ██████╗ ██████╗  ██████╗ ██████╗ ██╗ ██████╗██╗   ██╗    ███╗   ███╗ █████╗ ██████╗ ███████╗    ████████╗██╗  ██╗██╗███████╗
████████╗██╔══██╗██╔══██╗██╔═══██╗██╔══██╗██║██╔════╝╚██╗ ██╔╝    ████╗ ████║██╔══██╗██╔══██╗██╔════╝    ╚══██╔══╝██║  ██║██║██╔════╝
╚██╔═██╔╝██████╔╝██████╔╝██║   ██║██║  ██║██║██║  ███╗╚████╔╝     ██╔████╔██║███████║██║  ██║█████╗         ██║   ███████║██║███████╗
████████╗██╔═══╝ ██╔══██╗██║   ██║██║  ██║██║██║   ██║ ╚██╔╝      ██║╚██╔╝██║██╔══██║██║  ██║██╔══╝         ██║   ██╔══██║██║╚════██║
╚██╔═██╔╝██║     ██║  ██║╚██████╔╝██████╔╝██║╚██████╔╝  ██║       ██║ ╚═╝ ██║██║  ██║██████╔╝███████╗       ██║   ██║  ██║██║███████║
 ╚═╝ ╚═╝ ╚═╝     ╚═╝  ╚═╝ ╚═════╝ ╚═════╝ ╚═╝ ╚═════╝   ╚═╝       ╚═╝     ╚═╝╚═╝  ╚═╝╚═════╝ ╚══════╝       ╚═╝   ╚═╝  ╚═╝╚═╝╚══════╝                                                                                         
                                                        signed in as  {bot.user}
""")


password = "lone"  # if you own this selfbot / paid change the password name to ur liking

# ------------------------------------------------------------------------------------------------------------------------- help catagorys



@bot.command(name='help')
async def help_menu(ctx):
    await ctx.message.delete()    
    xxx = await ctx.send("```enter password. skidproof```")
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel    
    try:
        password_msg = await bot.wait_for('message', check=check, timeout=30.0)
    except asyncio.TimeoutError:
        await ctx.send("```timed out please re enter password.```")
        return
    
    if password_msg.content != password:
        await ctx.send("```access denied incorrect password```")
        return    
    try:
        await password_msg.delete()        
    except:
        pass

    botstart1 = await ctx.send("""```unlocked```""")

    await asyncio.sleep(1.2)
    await xxx.delete()
    await botstart1.delete()
    bothelp1 = await ctx.send(f"""```js
"@lone <> menu [1/5] {commands} commands"
```""")
    bothelp2 = await ctx.send("""```js
                               
(01) rpcmenu <shows rpc menu>
(02) afk <reason>
(03) stopafk 
(04) purge <num>
(05) coinflip
(06) system
(07) whois <@user>
(08) serverinfo
(09) spam <num>
(10) jarvis
(11) call <channel id>
(12) callspam <channel id? 
(13) endcall <stops callspam>
(14) disconnect <stops call>
(15) quote <reply to a message>
    - "made by networth" -```""")  
    bothelp3 = await ctx.send("""```js                                                                

 ██▓     ▒█████   ███▄    █ ▓█████ 
▓██▒    ▒██▒  ██▒ ██ ▀█   █ ▓█   ▀ 
▒██░    ▒██░  ██▒▓██  ▀█ ██▒▒███   
▒██░    ▒██   ██░▓██▒  ▐▌██▒▒▓█  ▄ 
░██████▒░ ████▓▒░▒██░   ▓██░░▒████▒
░ ▒░▓  ░░ ▒░▒░▒░ ░ ▒░   ▒ ▒ ░░ ▒░ ░
░ ░ ▒  ░  ░ ▒ ▒░ ░ ░░   ░ ▒░ ░ ░  ░
  ░ ░   ░ ░ ░ ▒     ░   ░ ░    ░   
    ░  ░    ░ ░           ░    ░  ░
        
        "@lone <&> selfbot"```""")






@bot.command(aliases=['help2'])
async def help_men2(ctx):
    await ctx.message.delete()
    xxx = await ctx.send("```enter password. skidproof```")    
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel    
    try:
        password_msg = await bot.wait_for('message', check=check, timeout=30.0)
    except asyncio.TimeoutError:
        await ctx.send("```timed out please re enter password.```")
        return
    
    if password_msg.content != password:
        await ctx.send("```access denied incorrect password```")
        return    
    try:
        await password_msg.delete()
    except:
        pass

    botstart1 = await ctx.send("""```unlocked```""")

    
    await asyncio.sleep(1.2)
    await xxx.delete()
    await botstart1.delete()

    bothelp1 = await ctx.send(f"""```js
"@lone <> menu [2/5] {commands} commands"
```""")
    bothelp2 = await ctx.send("""```js
 
(01) editsnipe / <es> 
(02) reactionsnipe / <rs>
(03) snipe / <s>
(04) userid <@user>
(05) massdm
(06) massgc
(07) roblox <name>
(08) instagram <name>
(09) tiktok <name>
(10) youtube <name>
(11) image <name>
(12) gif <caption>
(13) selfinfo <ur acc info>
(14) block <userid>
(15) unblock <userid>
(16) host <for menu> 
(17) watch <name>
(18) listen <name>
(19) endpresence <ends all rpcs>
(20) gcname <name>
(21) addrole
(22) removerole
(23) ban
(24) lock
(25) unlock
    - "made by networth" - ```""")  
    bothelp3 = await ctx.send("""```js                             

 ██▓     ▒█████   ███▄    █ ▓█████ 
▓██▒    ▒██▒  ██▒ ██ ▀█   █ ▓█   ▀ 
▒██░    ▒██░  ██▒▓██  ▀█ ██▒▒███   
▒██░    ▒██   ██░▓██▒  ▐▌██▒▒▓█  ▄ 
░██████▒░ ████▓▒░▒██░   ▓██░░▒████▒
░ ▒░▓  ░░ ▒░▒░▒░ ░ ▒░   ▒ ▒ ░░ ▒░ ░
░ ░ ▒  ░  ░ ▒ ▒░ ░ ░░   ░ ▒░ ░ ░  ░
  ░ ░   ░ ░ ░ ▒     ░   ░ ░    ░   
    ░  ░    ░ ░           ░    ░  ░
                                   
        "@lone <&> selfbot"```""")




@bot.command(aliases=['help3'])
async def help_menu3(ctx):
    await ctx.message.delete()
    xxx = await ctx.send("```enter password. skidproof```")    
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel    
    try:
        password_msg = await bot.wait_for('message', check=check, timeout=30.0)
    except asyncio.TimeoutError:
        await ctx.send("```timed out please re enter password.```")
        return
    
    if password_msg.content != password:
        await ctx.send("```access denied incorrect password```")
        return    
    try:
        await password_msg.delete()
    except:
        pass

    botstart1 = await ctx.send("""```unlocked```""")
    
    await asyncio.sleep(1.3)
    await xxx.delete()
    await botstart1.delete()


    bothelp1 = await ctx.send(f"""```js
"@lone <> menu [3/5] {commands} commands"
```""")
    bothelp2 = await ctx.send("""```js
                               
(01) crypto <coin>
(02) vape/juulhit
(03) weed/blaze
(04) weed list
(05) weed <strain>
(06) bong 
(07) bong <strain>
(08) bong <list>
(09) dance
(10) shoot <@user>
(11) tiktokfyp/fyp
(12) react <@user>
(13) unreact <@user>
(14) pfp <@user>
(15) banner <@user>
(16) rstatus <status>
(17) remoji <emoji>
(18) stopstatus 
(19) stopemoji 
(20) playing <name>
(21) phcomment <@user> <wrd>
(22) tweet <name>,<wrd>
(23) tts <word>
(24) mimic <@user>
    - "made by networth" -```""")  
    bothelp3 = await ctx.send("""```js
                                                                  
 ██▓     ▒█████   ███▄    █ ▓█████ 
▓██▒    ▒██▒  ██▒ ██ ▀█   █ ▓█   ▀ 
▒██░    ▒██░  ██▒▓██  ▀█ ██▒▒███   
▒██░    ▒██   ██░▓██▒  ▐▌██▒▒▓█  ▄ 
░██████▒░ ████▓▒░▒██░   ▓██░░▒████▒
░ ▒░▓  ░░ ▒░▒░▒░ ░ ▒░   ▒ ▒ ░░ ▒░ ░
░ ░ ▒  ░  ░ ▒ ▒░ ░ ░░   ░ ▒░ ░ ░  ░
  ░ ░   ░ ░ ░ ▒     ░   ░ ░    ░   
    ░  ░    ░ ░           ░    ░  ░
                                   
        "@lone <&> selfbot"```""")
    
@bot.command(aliases=['help4'])
async def help_menu4(ctx):
    await ctx.message.delete()
    xxx = await ctx.send("```enter password. skidproof```")    
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel    
    try:
        password_msg = await bot.wait_for('message', check=check, timeout=30.0)
    except asyncio.TimeoutError:
        await ctx.send("```timed out please re enter password.```")
        return
    
    if password_msg.content != password:
        await ctx.send("```access denied incorrect password```")
        return    
    try:
        await password_msg.delete()
    except:
        pass

    botstart1 = await ctx.send("""```unlocked```""")
    
    await asyncio.sleep(1.3)
    await xxx.delete()
    await botstart1.delete()


    bothelp1 = await ctx.send(f"""```js
"@lone <> menu [4/5] {commands} commands"
```""")
    bothelp2 = await ctx.send("""```js
                               
(01) fadd <userid>
(02) fremove <@user>
(03) freqlist <shows reqlist>
(04) facceptall <accepts reqs>
(05) frejectall <rejects rqs>
(06) fsearch <name>
(07) fstatus <frind status>
(08) friendlog <logs>
(09) urban <word>
(10) spotify
(11) note <message>
(12) notes <opens notes>
(13) muteme <mutes urself>
(14) deafen <deafens urself>
(15) ip <address>
(16) binlookup <bin>
(17) groupinfo 
(18) maclookup <mac>
(19) portscan <ip>
(20) discordlookup <id>
(21) userhunt <username>
(22) breach <email>
(23) nmaplite <ip>
(24) sslscan <ip>
(25) smslookup <number>
(26) namehunt <name>
(27) autobump <server>
(28) autobumpoff
(29) rape <@user>
(30) pat <@user>
(31) kiss <@user>
(32) hug <@user>
(33) slap <@user>
(34) cuddle <@user>
(35) smug <@user>
    - "made by networth" -```""")  
    bothelp3 = await ctx.send("""```js                                                                  

 ██▓     ▒█████   ███▄    █ ▓█████ 
▓██▒    ▒██▒  ██▒ ██ ▀█   █ ▓█   ▀ 
▒██░    ▒██░  ██▒▓██  ▀█ ██▒▒███   
▒██░    ▒██   ██░▓██▒  ▐▌██▒▒▓█  ▄ 
░██████▒░ ████▓▒░▒██░   ▓██░░▒████▒
░ ▒░▓  ░░ ▒░▒░▒░ ░ ▒░   ▒ ▒ ░░ ▒░ ░
░ ░ ▒  ░  ░ ▒ ▒░ ░ ░░   ░ ▒░ ░ ░  ░
  ░ ░   ░ ░ ░ ▒     ░   ░ ░    ░   
    ░  ░    ░ ░           ░    ░  ░
                                   
        "@lone <&> selfbot"```""")
    
@bot.command(aliases=['help5'])
async def help_menu5(ctx):
    await ctx.message.delete()
    xxx = await ctx.send("```enter password. skidproof```")    
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel    
    try:
        password_msg = await bot.wait_for('message', check=check, timeout=30.0)
    except asyncio.TimeoutError:
        await ctx.send("```timed out please re enter password.```")
        return
    
    if password_msg.content != password:
        await ctx.send("```access denied incorrect password```")
        return    
    try:
        await password_msg.delete()
    except:
        pass

    botstart1 = await ctx.send("""```unlocked```""")
    
    await asyncio.sleep(1.3)
    await xxx.delete()
    await botstart1.delete()


    bothelp1 = await ctx.send(f"""```js
"@lone <> menu [5/5] {commands} commands"
```""")
    bothelp2 = await ctx.send("""```js
                               
(01) outlast <@user>
(02) endlast <@user>                                                                                                                             
    - "made by networth" -```""")  
    bothelp3 = await ctx.send("""```js                                                                

 ██▓     ▒█████   ███▄    █ ▓█████ 
▓██▒    ▒██▒  ██▒ ██ ▀█   █ ▓█   ▀ 
▒██░    ▒██░  ██▒▓██  ▀█ ██▒▒███   
▒██░    ▒██   ██░▓██▒  ▐▌██▒▒▓█  ▄ 
░██████▒░ ████▓▒░▒██░   ▓██░░▒████▒
░ ▒░▓  ░░ ▒░▒░▒░ ░ ▒░   ▒ ▒ ░░ ▒░ ░
░ ░ ▒  ░  ░ ▒ ▒░ ░ ░░   ░ ▒░ ░ ░  ░
  ░ ░   ░ ░ ░ ▒     ░   ░ ░    ░   
    ░  ░    ░ ░           ░    ░  ░
                                   
        "@lone <&> selfbot"```""")
#──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── help catagorys
start_time = time.time()
BOT_VERSION = "1.0.1"
edit_snipes = {}
reaction_snipes = {}
sniped_messages = {}
self_data = {
    "messages_sent": 0,
    "username_history": [],
    "pfp_history": [],
    "aliases": set(),
    "last_username": None,
    "last_avatar": None
}
abc = {}
call_spam_active = False
status_changing_task = None
status_rotation_active = False
emoji_rotation_active = False
current_status = ""
current_emoji = ""
massgc_task = None
notes = "notes.json"
bump_task = None
mimicked_users = set()
#──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── commands #destroy lonely


#──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── coding notes
# @bot.command(aliases=['s']) how to make command aliases
#
# @bot.command()
# async def errormaking(ctx):
#     await ctx.message.delete()
#     if username is None:                                         usage to make error messages if the command was only sent and not used propely.
#       return await ctx.send("```incorrect. usage: reason```")
#──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── coding notes

channel_sessions = {}


base_delays = [0.08, 0.09, 0.1, 0.11, 0.12, 0.08, 0.09, 0.1, 0.11, 0.12, 0.08, 0.09, 0.1, 0.11, 0.12, 0.08, 0.09, 0.1, 0.11, 0.12, 0.08, 0.09, 0.1, 0.11, 0.12, 2.0, 3.0, 3.1, 3.2, 3.4, 3.5, 3.6 ,3.7, 0.08, 0.09, 0.1, 0.11, 0.12, 0.08, 0.09, 0.1, 0.11, 0.12, 0.08, 0.09, 0.1, 0.11, 0.12]


pack_lines = [
    "# boy did i say u can fucking speak to me nigga bow down faggot", "# stop fingering ur dads butthole and come pressure me on discord.com UR A FUCKING TROLL LOLLL", "# U BEEN A BITCH ALL UR LIFE NIGGA LOL IM UR OWNER NOW BEG FOR ME SLUT", "# nigga i took yo bitch yo mom and yo money u dumb broke faggot", "# ⛧⃝𓄃 HAIL networth ⛧⃝𓄃\n#      🜏\n# UR BITCHMADE NIGGA LOL",
    "# SPIN BACK LOW WPM DORK UR USELESS AGAINST ME NIGGA", "# u lost ur dignity when u tried stepping to me LOLLL", "# NIGGA U GOT HOED IN 2025 U DUMB FAGGOT", "# GET THE FUCK OUT MY FACE U WORTHLESS NIGGA U AINT WORTH SHIT U WASTING MY TIME LOL IM A WPM GOD UR GETTING CYBER BULLIED RN UR A ACTUAL JR UR FUCKING SAD NIGGA COME HAIL ME I RUN U DUMB FEMBOY MAKE ME A FANSIGN", "# UR MY FUCKING PROPERTY DONT DISSRESPECT ME NIGGA U TYPE AT A KINDERGARDEN LEVEL WITH UR MEATGLOVES",
    """# ⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡄
⢻⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣀⠤⠤⠴⢶⣶⡶⠶⠤⠤⢤⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣾⠁
⠀⠻⣯⡗⢶⣶⣶⣶⣶⢶⣤⣄⣀⣀⡤⠒⠋⠁⠀⠀⠀⠀⠚⢯⠟⠂⠀⠀⠀⠀⠉⠙⠲⣤⣠⡴⠖⣲⣶⡶⣶⣿⡟⢩⡴⠃⠀
⠀⠀⠈⠻⠾⣿⣿⣬⣿⣾⡏⢹⣏⠉⠢⣄⣀⣀⠤⠔⠒⠊⠉⠉⠉⠉⠑⠒⠀⠤⣀⡠⠚⠉⣹⣧⣝⣿⣿⣷⠿⠿⠛⠉⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠈⣹⠟⠛⠿⣿⣤⡀⣸⠿⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠾⣇⢰⣶⣿⠟⠋⠉⠳⡄⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢠⡞⠁⠀⠀⡠⢾⣿⣿⣯⠀⠈⢧⡀⠀⠀⠀⠀⠀⠀⠀⢀⡴⠁⢀⣿⣿⣯⢼⠓⢄⠀⢀⡘⣦⡀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣰⣟⣟⣿⣀⠎⠀⠀⢳⠘⣿⣷⡀⢸⣿⣶⣤⣄⣀⣤⢤⣶⣿⡇⢀⣾⣿⠋⢀⡎⠀⠀⠱⣤⢿⠿⢷⡀⠀⠀⠀⠀
⠀⠀⠀⠀⣰⠋⠀⠘⣡⠃⠀⠀⠀⠈⢇⢹⣿⣿⡾⣿⣻⣖⠛⠉⠁⣠⠏⣿⡿⣿⣿⡏⠀⡼⠀⠀⠀⠀⠘⢆⠀⠀⢹⡄⠀⠀⠀
⠀⠀⠀⢰⠇⠀⠀⣰⠃⠀⠀⣀⣀⣀⣼⢿⣿⡏⡰⠋⠉⢻⠳⣤⠞⡟⠀⠈⢣⡘⣿⡿⠶⡧⠤⠄⣀⣀⠀⠈⢆⠀⠀⢳⠀⠀⠀
⠀⠀⠀⡟⠀⠀⢠⣧⣴⣊⣩⢔⣠⠞⢁⣾⡿⢹⣷⠋⠀⣸⡞⠉⢹⣧⡀⠐⢃⢡⢹⣿⣆⠈⠢⣔⣦⣬⣽⣶⣼⣄⠀⠈⣇⠀⠀
⠀⠀⢸⠃⠀⠘⡿⢿⣿⣿⣿⣛⣳⣶⣿⡟⣵⠸⣿⢠⡾⠥⢿⡤⣼⠶⠿⡶⢺⡟⣸⢹⣿⣿⣾⣯⢭⣽⣿⠿⠛⠏⠀⠀⢹⠀⠀
⠀⠀⢸⠀⠀⠀⡇⠀⠈⠙⠻⠿⣿⣿⣿⣇⣸⣧⣿⣦⡀⠀⣘⣷⠇⠀⠄⣠⣾⣿⣯⣜⣿⣿⡿⠿⠛⠉⠀⠀⠀⢸⠀⠀⢸⡆⠀
⠀⠀⢸⠀⠀⠀⡇⠀⠀⠀⠀⣀⠼⠋⢹⣿⣿⣿⡿⣿⣿⣧⡴⠛⠀⢴⣿⢿⡟⣿⣿⣿⣿⠀⠙⠲⢤⡀⠀⠀⠀⢸⡀⠀⢸⡇⠀
⠀⠀⢸⣀⣷⣾⣇⠀⣠⠴⠋⠁⠀⠀⣿⣿⡛⣿⡇⢻⡿⢟⠁⠀⠀⢸⠿⣼⡃⣿⣿⣿⡿⣇⣀⣀⣀⣉⣓⣦⣀⣸⣿⣿⣼⠁⠀
⠀⠀⠸⡏⠙⠁⢹⠋⠉⠉⠉⠉⠉⠙⢿⣿⣅⠀⢿⡿⠦⠀⠁⠀⢰⡃⠰⠺⣿⠏⢀⣽⣿⡟⠉⠉⠉⠀⠈⠁⢈⡇⠈⠇⣼⠀⠀
⠀⠀⠀⢳⠀⠀⠀⢧⠀⠀⠀⠀⠀⠀⠈⢿⣿⣷⣌⠧⡀⢲⠄⠀⠀⢴⠃⢠⢋⣴⣿⣿⠏⠀⠀⠀⠀⠀⠀⠀⡸⠀⠀⢠⠇⠀⠀
⠀⠀⠀⠈⢧⠀⠀⠈⢦⠀⠀⠀⠀⠀⠀⠈⠻⣿⣿⣧⠐⠸⡄⢠⠀⢸⠀⢠⣿⣟⡿⠋⠀⠀⠀⠀⠀⠀⠀⡰⠁⠀⢀⡟⠀⠀⠀
⠀⠀⠀⠀⠈⢧⠀⠀⠀⠣⡀⠀⠀⠀⠀⠀⠀⠈⠛⢿⡇⢰⠁⠸⠄⢸⠀⣾⠟⠉⠀⠀⠀⠀⠀⠀⠀⢀⠜⠁⠀⢀⡞⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠈⢧⡀⠀⠀⠙⢄⠀⠀⠀⠀⠀⠀⠀⢨⡷⣜⠀⠀⠀⠘⣆⢻⠀⠀⠀⠀⠀⠀⠀⠀⡴⠋⠀⠀⣠⠎⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠑⢄⠀⠀⠀⠑⠦⣀⠀⠀⠀⠀⠈⣷⣿⣦⣤⣤⣾⣿⢾⠀⠀⠀⠀⠀⣀⠴⠋⠀⠀⢀⡴⠃⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠈⠑⢄⡀⢸⣶⣿⡑⠂⠤⣀⡀⠱⣉⠻⣏⣹⠛⣡⠏⢀⣀⠤⠔⢺⡧⣆⠀⢀⡴⠋⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠳⢽⡁⠀⠀⠀⠀⠈⠉⠙⣿⠿⢿⢿⠍⠉⠀⠀⠀⠀⠉⣻⡯⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠑⠲⠤⣀⣀⡀⠀⠈⣽⡟⣼⠀⣀⣀⣠⠤⠒⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠉⠉⢻⡏⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀""",
   """⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠔⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⡒⢄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡖⠁⣸⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣧⠈⢳⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡟⠀⠀⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀  ⁶⁶⁶⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⡄⠀⢹⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡿⠀⠀⢠⡗⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⢻⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⠁⠀⠀⢸⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⠈⣯⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⡞⠀⠀⠀⠈⢻⡀⠀⠀⠀⠀⠀⣀⣤⡴⠶⠞⠛⠛⠛⠛⠛⠻⠶⢶⣤⣀⠀⠀⠀⠀⠀⠀⣿⠃⠀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀⠀⠘⣷⡀⠀⣀⡴⢛⡉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⡛⢦⣄⠀⠀⣼⠇⠀⠀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢰⡀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠈⠳⣾⣭⢤⣄⠘⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠃⢀⡤⣈⣷⠞⠃⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀⡄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢸⢷⡀⠀⠈⣿⠀⠀⠀⠀⠀⠀⠀⠀⠈⢉⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡍⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⠃⠀⠀⡜⡇⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠈⣇⠱⣄⠀⠸⣧⠀⠀⠀⠀⠀⠄⣀⣀⣼⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢷⣀⣀⠠⠀⠀⠀⠀⠀⣰⠇⠀⢀⠞⢰⠃⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢿⠀⠈⢦⡀⠘⢷⣄⠀⢀⣀⡀⣀⡼⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢷⣀⣀⡀⢀⠀⣠⡼⠋⢀⡴⠁⠀⣹⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠸⡄⠑⡀⠉⠢⣀⣿⠛⠒⠛⠛⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠛⠒⠋⢻⣀⠴⠋⢀⠄⢀⡇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢣⠀⠈⠲⢄⣸⡇⠀⠀⠀⠠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢔⠀⠀⠀⠘⣏⣀⠔⠁⠂⡸⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠘⡄⠀⠀⠀⠉⢻⡄⠀⠀⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡾⠋⠀⠀⠀⢠⠇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢶⠀⠀⠀⢀⡿⠀⠤⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡠⠤⠀⢾⡀⠀⠀⠀⡴⠎⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢦⡀⣸⠇⠀⠀⠀⠈⠹⡑⠲⠤⣀⡀⠀⠀⢸⠀⠀⠀⠀⠀⠀⠀⣀⡤⠖⢊⠍⠃⠀⠀⠀⠘⣧⢀⡤⠊⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⣿⠀⠀⠀⠀⠀⠀⠈⠒⢤⠤⠙⠗⠦⠼⠀⠀⠀⠠⠴⠺⠟⠤⡤⠔⠁⠀⠀⠀⠀⠀⠀⢸⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢳⣄⠀⠀⡑⢯⡁⠀⠀⠀⠀⠀⠇⠀⠀⠀⠰⠀⠀⠀⠀⠀⢈⡩⢋⠀⠀⢠⡾⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⡆⠀⠈⠀⠻⢦⠀⠀⠀⡰⠀⠀⠀⠀⠀⢇⠀⠀⠀⡠⡛⠀⠁⠀⢰⡿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣇⠀⠀⠀⠀⢡⠑⠤⣀⠈⢢⠀⠀⠀⡴⠃⣀⠤⠊⡄⠀⠀⠀⠀⢸⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢶⣄⠀⠀⠀⠳⠀⢀⠉⠙⢳⠀⡜⠉⠁⡀⠀⠼⠀⠀⠀⣠⡴⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣦⠀⠘⣆⠐⠐⠌⠂⠚⠀⠡⠊⠀⢠⠃⠀⣠⠞⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣧⠠⠈⠢⣄⡀⠀⠀⠀⢀⣀⠴⠃⠀⣴⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢦⡁⠐⠀⠈⠉⠁⠈⠁⠀⠒⢀⡴⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⣦⠀⠀⠀⠀⠀⠀⠀⣰⠟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⢧⣄⣀⣀⣀⣀⣼⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠉⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀         ⠀⠀UR RAN BY networth⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀""",
"# FOLD AND GIVE UP DUMB NIGGA LOLOLLOLOLOLOLOL",
"# YO U SHITTY AS FUCK EW NIGGA U DISGUST ME DONT STEP AGAIN"
]


channel_names = [
    "! ⛥⛧ networth NEVER FOLDS ⛥⛧", 
    "! ⛥⛧ networth STEPS SOLO ⛥⛧", 
    "! ⛥⛧ WE WORSHIP networth ⛥⛧", 
    "! ⛥⛧ networth NEVER GETS OUTTYPED ⛥⛧", 
    "! ⛥⛧ networth OUTLASTS 24/7 ⛥⛧", 
    "! ⛥⛧ WANTED REMATCH? CONTACT networth ⛥⛧", 
    "! ⛥⛧ ALL HAIL networth ⛥⛧", 
    "! ⛥⛧ networth KNOWN STEPPER ⛥⛧", 
    "! ⛥⛧ networth BITCHED U ⛥⛧", 
    "! ⛥⛧ networth ONLY ACC & @networthDOESNTSKID DONT DM LARPS ⛥⛧", 
    "! ⛥⛧ networth CLIENT NEVER DIES ⛥⛧", 
    "! ⛥⛧ networth HOES RANDOMS 24/7 ⛥⛧", 
    "! ⛥⛧ networth KNOWN COM BOSS ⛥⛧"
]

def format_message(msg, count, user):
    return (
        f"{msg}\n"
        f"""```COUNTER: {count}0\n ⛥⛧ ur currently being hoed dont fold ⛥⛧\n ⛥⛧we Step for networth⛥⛧```\n{user.mention}""")

@bot.command()
async def outlast(ctx, user: discord.User):
    if ctx.channel.id in channel_sessions:
        await ctx.send("```outlast already running```")
        return

    alive = True
    counter = 1

    async def pack_task():
        nonlocal counter, alive
        last_send = 0

        while alive:
            try:
                delay = random.choice(base_delays)
                now = time.time()
                wait_time = delay - (now - last_send)
                if wait_time > 0:
                    await asyncio.sleep(wait_time)

                msg = format_message(random.choice(pack_lines), counter, user)
                await ctx.send(msg)

                last_send = time.time()
                counter += 1

                await asyncio.sleep(random.choice(base_delays))
            except asyncio.CancelledError:
                break
            except:
                await asyncio.sleep(0.5)

    async def rename_task():
        nonlocal alive
        rename_cycle = 0
        msg_cycle = 0

        while alive:
            try:
                if rename_cycle < 6:
                    await ctx.channel.edit(name=random.choice(channel_names))
                    rename_cycle += 1
                    await asyncio.sleep(random.choice(base_delays))
                elif msg_cycle < 4:
                    msg = format_message(random.choice(pack_lines), counter, user)
                    await ctx.send(msg)
                    msg_cycle += 1
                    await asyncio.sleep(random.choice(base_delays))
                else:
                    rename_cycle = 0
                    msg_cycle = 0
            except asyncio.CancelledError:
                break
            except:
                await asyncio.sleep(0.5)

    task1 = asyncio.create_task(pack_task())
    task2 = asyncio.create_task(rename_task())

    channel_sessions[ctx.channel.id] = {
        'alive': True,
        'tasks': [task1, task2]
    }

    await ctx.send("```outlast module: activated```")

@bot.command()
async def endlast(ctx):
    session = channel_sessions.get(ctx.channel.id)
    if not session:
        await ctx.send("```outlast is not running```")
        return

    session['alive'] = False
    for task in session['tasks']:
        task.cancel()

    del channel_sessions[ctx.channel.id]
    await ctx.send("```outlast ended```")

@bot.command(name="clone")
async def clone_everything(ctx, old_server: discord.Guild, new_server: discord.Guild):
    await ctx.send("🔁 Starting full server clone (roles → channels → settings)...")
    await ctx.send("🔹 Cloning roles...")
    role_map = {}
    old_roles = old_server.roles[::-1]

    for i, role in enumerate(old_roles):
        if role.is_default():
            continue

        new_role = await new_server.create_role(
            name=role.name,
            permissions=role.permissions,
            colour=role.colour,
            hoist=role.hoist,
            mentionable=role.mentionable
        )
        role_map[role.id] = new_role
        await asyncio.sleep(1.5)

    await ctx.send(f"✅ Cloned {len(role_map)} roles.")
    await ctx.send("🔹 Cloning channels and categories...")
    text_count = 0
    voice_count = 0

    for old_category in old_server.categories:
        new_category = await new_server.create_category_channel(
            name=old_category.name,
            overwrites=old_category.overwrites
        )

        for old_text in old_category.text_channels:
            await new_category.create_text_channel(
                name=old_text.name,
                overwrites=old_text.overwrites
            )
            text_count += 1
            await asyncio.sleep(1)

        for old_vc in old_category.voice_channels:
            await new_category.create_voice_channel(
                name=old_vc.name,
                overwrites=old_vc.overwrites
            )
            voice_count += 1
            await asyncio.sleep(1.5)

    await ctx.send(f"✅ Cloned {text_count} text channels and {voice_count} voice channels.")
    await ctx.send("🔹 Cloning server settings and permissions...")
    await new_server.edit(name=old_server.name)

    for old_category in old_server.categories:
        new_category = discord.utils.get(new_server.categories, name=old_category.name)
        if new_category:
            await clone_entity_permissions(old_category, new_category)

    for old_channel in old_server.text_channels:
        new_channel = discord.utils.get(new_server.text_channels, name=old_channel.name)
        if new_channel:
            await clone_entity_permissions(old_channel, new_channel)

    for old_vc in old_server.voice_channels:
        new_vc = discord.utils.get(new_server.voice_channels, name=old_vc.name)
        if new_vc:
            await clone_entity_permissions(old_vc, new_vc)

    await ctx.send("✅ Server settings and channel permissions cloned successfully!")
    await ctx.send("🎉 Server cloning completed!")


async def clone_entity_permissions(old_entity, new_entity):
    for role, old_overwrite in old_entity.overwrites.items():
        new_role = discord.utils.get(new_entity.guild.roles, name=role.name)
        if new_role:
            try:
                await new_entity.set_permissions(new_role, overwrite=old_overwrite)
                await asyncio.sleep(0.5)
            except discord.Forbidden:
                pass
    
# Lock Command
@bot.command(name="lock", aliases= ["l"])
@commands.has_permissions(manage_channels=True)
async def lock(ctx):
    try:
        # React with a lock emoji
        await ctx.message.add_reaction("🔒")

        # Update channel permissions to lock it
        overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
        overwrite.send_messages = False
        await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    except Exception as e:
        await ctx.send(f"❌ Failed to lock the channel: {e}")

# Unlock Command
@bot.command(name="unlock", aliases= ["ul"])
@commands.has_permissions(manage_channels=True)
async def unlock(ctx):
    try:
        # React with an unlock emoji
        await ctx.message.add_reaction("🔓")

        # Update channel permissions to unlock it
        overwrite = ctx.channel.overwrites_for(ctx.guild.default_role)
        overwrite.send_messages = True
        await ctx.channel.set_permissions(ctx.guild.default_role, overwrite=overwrite)
    except Exception as e:
        await ctx.send(f"❌ Failed to unlock the channel: {e}")
        
@bot.command(name="ban")
async def ban(ctx, member: discord.Member, *, reason="No reason provided"):
    try:
        await member.ban(reason=reason)
        await ctx.send(f"```Banned {member} ({member.id}) for: {reason}```")
    except Exception as e:
        await ctx.send(f"```Failed to ban user. Error: {str(e)}```")

@bot.command() 
async def tts(ctx, *, message: str):
    tts = gTTS(text=message, lang='en')
    audio_bytes = io.BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)
    await ctx.send(file=discord.File(audio_bytes, filename="tts_message.mp3"))
    await ctx.message.delete()

@bot.command()
async def tweet(ctx, username: str = None, *, message: str = None):
    await ctx.message.delete()
    if username is None or message is None:
        await ctx.send("missing parameters")
        return
    async with aiohttp.ClientSession() as cs:
        async with cs.get(f"https://nekobot.xyz/api/imagegen?type=tweet&username={username}&text={message}") as r:
            res = await r.json()
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.get(str(res['message'])) as resp:
                        image = await resp.read()
                with io.BytesIO(image) as file:
                    await ctx.send(file=discord.File(file, f"exeter_tweet.png"))
            except:
                await ctx.send(res['message'])  
                

@bot.command(aliases=["pornhubcomment", 'phc'])
async def phcomment(ctx, user: discord.User = None, *, args=None):
    await ctx.message.delete()
    if user is None or args is None:
        await ctx.send(f'[ERROR]: Invalid input! Command: phcomment <user> <message>')
        return

    avatar_url = user.avatar_url_as(format="png")

    endpoint = f"https://nekobot.xyz/api/imagegen?type=phcomment&text={args}&username={user.name}&image={avatar_url}"
    r = requests.get(endpoint)
    res = r.json()

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(res["message"]) as resp:
                image = await resp.read()
        with io.BytesIO(image) as file:
            await ctx.send(file=discord.File(file, f"{user.name}_pornhub_comment.png"))
    except Exception as e:
        await ctx.send(f"An error occurred: {str(e)}")
    

@bot.command()
async def pat(ctx, user: discord.User = None):
    await ctx.message.delete()

    if user is None:
        user = ctx.author

    r = requests.get("https://nekos.life/api/v2/img/pat")
    res = r.json()


    message = (
        f"{ctx.author.mention} pats {user.mention} "
        if user != ctx.author else
        f"{ctx.author.mention} pats themselves... you okay buddy? 😅"
    )

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(res['url']) as resp:
                image = await resp.read()
        with io.BytesIO(image) as file:
            await ctx.send(message, file=discord.File(file, "astraa_pat.gif"))
    except:
        em = discord.Embed(description=message)
        em.set_image(url=res['url'])
        await ctx.send(embed=em)

        
@bot.command()  
async def kiss(ctx, user: discord.User=None):
    await ctx.message.delete()
    await ctx.send(f"""{ctx.author.mention} **kisses** {user.mention} """)
    await ctx.send(f"""https://loneyuki.com/wp-content/uploads/2021/07/loneyuki-loneme-gif-kiss-15.gif""")

@bot.command()
async def smug(ctx, user: discord.User = None):
    await ctx.message.delete()

    if user is None:
        user = ctx.author

    r = requests.get("https://nekos.life/api/v2/img/smug")
    res = r.json()


    message = (
        f"{ctx.author.mention} smugs {user.mention}"
        if user != ctx.author else
        f"{ctx.author.mention} ew"
    )

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(res['url']) as resp:
                image = await resp.read()
        with io.BytesIO(image) as file:
            await ctx.send(message, file=discord.File(file, "astraa_smug.gif"))
    except:
        em = discord.Embed(description=message)
        em.set_image(url=res['url'])
        await ctx.send(embed=em)

        
        
@bot.command()
async def cuddle(ctx, user: discord.User = None):
    await ctx.message.delete()
    if user is None:
        user = ctx.author

    r = requests.get("https://nekos.life/api/v2/img/cuddle")
    res = r.json()

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(res['url']) as resp:
                image = await resp.read()
        with io.BytesIO(image) as file:
            await ctx.send(f"cuddles {user.mention}", file=discord.File(file, "astraa_cuddle.gif"))
    except:
        em = discord.Embed(description=f"cuddles {user.mention}")
        em.set_image(url=res['url'])
        await ctx.send(embed=em)
        
@bot.command()
async def hug(ctx, user: discord.User):
    await ctx.message.delete()
    r = requests.get("https://nekos.life/api/v2/img/hug")
    res = r.json()
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(res['url']) as resp:
                image = await resp.read()
        with io.BytesIO(image) as file:
            await ctx.send(f"{ctx.author.mention} hugs {user.mention}", file=discord.File(file, "exeter_hug.gif"))
    except:
        em = discord.Embed(description=f"{ctx.author.mention} hugs {user.mention}")
        em.set_image(url=res['url'])
        await ctx.send(embed=em)



@bot.command()
async def slap(ctx, user: discord.User = None):
    await ctx.message.delete()
    
    if user is None:
        user = ctx.author

    r = requests.get("https://nekos.life/api/v2/img/slap")
    res = r.json()

    message = (
        f"{ctx.author.mention} **slaps** {user.mention}"
        if user != ctx.author else
        f"{ctx.author.mention} tried to slap themselves... why tho?"
    )

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(res['url']) as resp:
                image = await resp.read()
        with io.BytesIO(image) as file:
            await ctx.send(message, file=discord.File(file, "astraa_slap.gif"))
    except:
        em = discord.Embed(description=message)
        em.set_image(url=res['url'])
        await ctx.send(embed=em)

@bot.command()
async def rape(ctx, user: discord.User):
    await ctx.message.delete()
    await ctx.send(f"Hey cutie kitten {user.mention}")  
    await ctx.send('my dearest kitten')
    await ctx.send('you have been running from ur daddy for too long.')
    await ctx.send('*slowly whips large meat out*')
    await ctx.send('get down on ur little knees my princess, daddy is mad.')
    await ctx.send('shhhh *puts fingers in mouth*')
    await ctx.send('*slowly pulls kittens pants down*')
    await ctx.send('are u ready for this big load my kitten?')
    await ctx.send('*puts fingers inside kittens tight little pussy')
    await ctx.send('mmm u like that right?')
    await ctx.send('moan for ur daddy')
    await ctx.send('good little princess')
    await ctx.send('*puts dick inside kittens ass*')
    await ctx.send('oops wrong hole i guess ill just keep it in there')
    await ctx.send('*keeps going while fingering kittens tight pussy*')
    await ctx.send('oh yeaa cum for your daddy')
    await ctx.send('wdym no? ARE U DISOBEYING DADDY?')
    await ctx.send('*starts pounding harder and rougher*')
    await ctx.send('yea thats what u get')
    await ctx.send('*sees blood coming out*')
    await ctx.send('good little kitten thats what u get')
    await ctx.send('*pulls out and licks the blood off the ass*')
    await ctx.send('mmmmm yea squirm for daddy')
    await ctx.send('*sticks bloody dick in kittens pussy*')
    await ctx.send('mmmmhmmm yea how does my little kitten like that')
    await ctx.send('*cum for daddy right now ugly little slut*')
    await ctx.send('did u just say no? are u disobeying me again... ykw?')
    await ctx.send('*for disobeying me fucks harder*')
    await ctx.send('beg me to stop fucking u harder')
    await ctx.send('*cums in that smooth pussy*')

@bot.command()
async def autobump(ctx):
    global bump_task
    
    if bump_task is not None:
        await ctx.send("```Auto bump is already running```")
        return
        
    headers = {
        "authority": "discord.com",
        "method": "PATCH",
        "scheme": "https",
        "accept": "*/*",
        "accept-encoding": "gzip, deflate, br",
        "accept-language": "en-US",
        "authorization": bot.http.token,
        "content-type": "application/json",
        "origin": "https://discord.com",
        "sec-ch-ua": '"Not/A)Brand";v="99", "Brave";v="115", "Chromium";v="115"',
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) discord/1.0.9020 Chrome/108.0.5359.215 Electron/22.3.26 Safari/537.36",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": '"Windows"',
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "X-Debug-Options": "bugReporterEnabled",
        "X-Discord-Locale": "en-US",
        "X-Discord-Timezone": "Asia/Calcutta",
        "X-Super-Properties": "eyJvcyI6IldpbmRvd3MiLCJicm93c2VyIjoiRGlzY29yZCBDbGllbnQiLCJyb2xlIjoiRGlzY29yZCBDbGllbnQiLCJyb2xlX2V2ZW50X3NvdXJjZSI6bnVsbH0="
    }

    payload = {
        "type": 2,
        "application_id": "302050872383242240", 
        "channel_id": str(ctx.channel.id),
        "guild_id": str(ctx.guild.id),
        "session_id": "".join(random.choices(string.ascii_letters + string.digits, k=32)),
        "data": {
            "version": "1051151064008769576", 
            "id": "947088344167366698",
            "name": "bump",
            "type": 1,
            "options": [],
            "application_command": {
                "id": "947088344167366698",
                "application_id": "302050872383242240", 
                "version": "1051151064008769576", 
                "name": "bump",
                "description": "Bump this server.", 
                "description_default": "Pushes your server to the top of all your server's tags and the front page",
                "dm_permission": True,
                "type": 1
            }
        }
    }

    async def bump():
        while True:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.post(
                        "https://discord.com/api/v9/interactions",
                        headers=headers,
                        json=payload
                    ) as resp:
                        if resp.status == 204:
                            print("Successfully bumped server")
                        else:
                            print(f"Failed to bump server: {resp.status}")
                
                await asyncio.sleep(7200) 
            except Exception as e:
                print(f"Error during bump: {e}")
                await asyncio.sleep(60)  

    await ctx.send("```Starting auto bump. run '.autobumpoff' to stop```")
    bump_task = bot.loop.create_task(bump())

@bot.command() 
async def autobumpoff(ctx):
    global bump_task
    
    if bump_task is None:
        await ctx.send("```Auto bump is not currently running```")
        return
        
    bump_task.cancel()
    bump_task = None
    await ctx.send("```Auto bump stopped```")

def get_country_flag(code):
    return ''.join(chr(127397 + ord(c)) for c in code.upper()) if code else ""

def get_number_type_str(ntype):
    return {
        PhoneNumberType.FIXED_LINE: "Fixed Line",
        PhoneNumberType.MOBILE: "Mobile",
        PhoneNumberType.FIXED_LINE_OR_MOBILE: "Fixed or Mobile",
        PhoneNumberType.TOLL_FREE: "Toll-Free",
        PhoneNumberType.PREMIUM_RATE: "Premium Rate",
        PhoneNumberType.SHARED_COST: "Shared Cost",
        PhoneNumberType.VOIP: "VoIP",
        PhoneNumberType.PERSONAL_NUMBER: "Personal Number",
        PhoneNumberType.PAGER: "Pager",
        PhoneNumberType.UAN: "UAN",
        PhoneNumberType.VOICEMAIL: "Voicemail",
        PhoneNumberType.UNKNOWN: "Unknown",
    }.get(ntype, "Unknown")

@bot.command()
async def smslookup(ctx, *, number: str):
    await ctx.message.delete()
    try:
        raw = re.sub(r"[^\d+]", "", number)

        if raw.startswith("00"):
            raw = "+" + raw[2:]

        if raw.startswith("+"):
            parsed = phonenumbers.parse(raw, None)
        else:
            regions = ["US", "GB", "IN", "DE", "FR", "CA", "AU", "NG", "BR", "PH", "MX"]
            parsed = None
            for region in regions:
                try:
                    temp = phonenumbers.parse(raw, region)
                    if phonenumbers.is_possible_number(temp):
                        parsed = temp
                        break
                except:
                    continue
            if not parsed:
                await ctx.send("```❌ Couldn't understand that number. Try with a country code.```")
                return

        # Validate
        is_valid = phonenumbers.is_valid_number(parsed)
        is_possible = phonenumbers.is_possible_number(parsed)
        possible_reason = phonenumbers.is_possible_number_with_reason(parsed)

        # Metadata
        region_code = phonenumbers.region_code_for_number(parsed)
        country = pycountry.countries.get(alpha_2=region_code)
        country_name = country.name if country else "Unknown"
        flag = get_country_flag(region_code)
        location = geocoder.description_for_number(parsed, "en") or "Unknown"
        map_link = f"https://www.google.com/maps/search/{urllib.parse.quote(location)}" if location != "Unknown" else "Unavailable"
        tz = ", ".join(time_zones_for_number(parsed)) or "Unknown"
        ntype = get_number_type_str(get_number_type(parsed))
        carrier_name = carrier.name_for_number(parsed, "en") or "Unknown"
        cc = f"+{parsed.country_code}"
        length = len(str(parsed.national_number))
        formatted_intl = phonenumbers.format_number(parsed, PhoneNumberFormat.INTERNATIONAL)
        formatted_nat = phonenumbers.format_number(parsed, PhoneNumberFormat.NATIONAL)
        formatted_e164 = phonenumbers.format_number(parsed, PhoneNumberFormat.E164)

        result = f"""\
Phone Number Intelligence Report
────────────────────────────────────
🌍 Country          : {country_name} {flag}
📞 Number Entered   : {number}
🌐 International    : {formatted_intl}
📛 E.164 Format     : {formatted_e164}
🏛 National Format  : {formatted_nat}
📡 Carrier          : {carrier_name}
🚦 Number Type      : {ntype}
📍 Location Hint    : {location}
⏰ Timezone(s)      : {tz}
🔢 Number Length    : {length} digits
📞 Country Code     : {cc}
🧠 Region Code      : {region_code or "Unknown"}
✅ Valid            : {"Yes ✅" if is_valid else "No ❌"}
🧐 Possible         : {"Yes" if is_possible else "No"}
ℹ️ Possibility Check: {possible_reason.name if hasattr(possible_reason, "name") else possible_reason}
🗺 Location Map     : {map_link}
"""

        await ctx.send(f"```{result}``` {map_link}")

    except Exception as e:
        await ctx.send(f"```❌ Error: {str(e)}```")

@bot.command()
async def namehunt(ctx, *, fullname: str):
    await ctx.message.delete()

    query = urllib.parse.quote_plus(fullname)
    query_raw = fullname.replace(" ", "")
    query_underscored = fullname.replace(" ", "_")

    sources = {
        "🌐 Social Media": [
            f"https://www.facebook.com/search/top?q={query}",
            f"https://www.instagram.com/{query_raw}/",
            f"https://www.twitter.com/search?q={query}",
            f"https://www.linkedin.com/search/results/people/?keywords={query}",
            f"https://www.tiktok.com/search?q={query}",
            f"https://www.reddit.com/search/?q={query}",
            f"https://www.threads.net/search?q={query}",
            f"https://www.quora.com/search?q={query}",
            f"https://www.snapchat.com/add/{query_raw}",
            f"https://www.pinterest.com/search/pins/?q={query}",
            f"https://www.tumblr.com/search/{query}",
            f"https://www.youtube.com/results?search_query={query}",
        ],
        "👾 Gaming / Tech Platforms": [
            f"https://discord.id/?username={query_raw}",
            f"https://github.com/{query_raw}",
            f"https://roblox.com/users/profile?username={query_raw}",
            f"https://fortnitetracker.com/profile/all/{query_raw}",
            f"https://namemc.com/profile/{query_raw}",  # Minecraft
            f"https://steamcommunity.com/id/{query_raw}",
            f"https://psnprofiles.com/{query_raw}",
            f"https://xboxgamertag.com/search/{query_raw}",
            f"https://stackoverflow.com/users?tab=Reputation&search={query}",
            f"https://replit.com/@{query_raw}",
            f"https://scratch.mit.edu/users/{query_raw}/",
            f"https://leetcode.com/{query_raw}/",
        ],
        "🎧 Music / Media Accounts": [
            f"https://open.spotify.com/user/{query_raw}",
            f"https://soundcloud.com/search?q={query}",
            f"https://music.youtube.com/search?q={query}",
            f"https://bandcamp.com/{query_raw}",
            f"https://last.fm/user/{query_raw}"
        ],
        "📁 People Search / OSINT": [
            f"https://www.peekyou.com/{query_underscored}",
            f"https://pipl.com/search/?q={query}",
            f"https://thatsthem.com/name/{query_underscored}",
            f"https://www.fastpeoplesearch.com/name/{query_underscored}",
            f"https://www.truepeoplesearch.com/results?name={query}",
            f"https://www.spokeo.com/{query_underscored}",
            f"https://www.whitepages.com/name/{query_underscored}",
            f"https://radaris.com/p/{query_underscored}",
            f"https://www.intelius.com/people-search/{query_underscored}",
            f"https://clustrmaps.com/persons/{query_underscored}",
            f"https://www.beenverified.com/people/{query_underscored}/"
        ],
        "🔎 Web & Search Dorks": [
            f"https://www.google.com/search?q={query}",
            f"https://www.bing.com/search?q={query}",
            f"https://yandex.com/search/?text={query}",
            f"https://duckduckgo.com/?q={query}",
            f"https://www.google.com/search?q=site%3Atruepeoplesearch.com+{query}",
            f"https://www.google.com/search?q=site%3Afamilytreenow.com+{query}"
        ],
        "🔞 Adult / NSFW (Optional)": [
            f"https://onlyfans.com/{query_raw}",
            f"https://fansly.com/{query_raw}",
            f"https://www.pornhub.com/users/{query_raw}",
            f"https://xvideos.com/profiles/{query_raw}",
            f"https://xhamster.com/users/{query_raw}",
            f"https://www.modelhub.com/{query_raw}",
            f"https://fancentro.com/{query_raw}",
            f"https://www.nudostar.com/{query_raw}",
            f"https://www.manyvids.com/Profile/{query_raw}"
        ]
    }

    result = f"🕵️ NameHunt Recon for: **{fullname}**\n"
    result += "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"

    for category, links in sources.items():
        result += f"\n{category}\n"
        for link in links:
            result += f"🔗 {link}\n"

    await ctx.send(result)


@bot.command()
async def sslscan(ctx, ip: str):
    await ctx.message.delete()
    try:
        context = ssl.create_default_context()
        with socket.create_connection((ip, 443), timeout=1) as sock:
            with context.wrap_socket(sock, server_hostname=ip) as ssock:
                cert = ssock.getpeercert()
                issuer = cert['issuer'][0][0][1]
                subject = cert['subject'][0][0][1]
                result = f"🔐 SSL Scan: {ip}\nIssuer: {issuer}\nSubject: {subject}\nExpires: {cert['notAfter']}"
    except Exception as e:
        result = f"❌ SSL scan failed: {e}"

    await ctx.send(f"```{result}```")

@bot.command()
async def breach(ctx, email: str):
    await ctx.message.delete()
    headers = {
        "hibp-api-key": "YOUR_HIBP_API_KEY",
        "User-Agent": "discord-selfbot"
    }
    url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{email}?truncateResponse=true"

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=headers) as res:
            if res.status == 200:
                breaches = await res.json()
                names = [b['Name'] for b in breaches]
                result = f"🛡️ Breaches for {email}:\n" + "\n".join(names)
            elif res.status == 404:
                result = f"✅ No breaches found for {email}."
            else:
                result = "❌ API Error or unauthorized."

    await ctx.send(f"```{result}```")

@bot.command()
async def nmaplite(ctx, ip: str):
    await ctx.message.delete()
    common_ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3306, 8080]
    open_ports = []

    for port in common_ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        try:
            s.connect((ip, port))
            open_ports.append(port)
        except:
            pass
        s.close()

    result = f"🛰️ Nmap Lite - {ip}\nOpen Ports: {', '.join(map(str, open_ports)) or 'None'}"
    await ctx.send(f"```{result}```")

@bot.command()
async def userhunt(ctx, username: str):
    await ctx.message.delete()
    platforms = ["github.com", "instagram.com", "twitter.com", "tiktok.com", "discord.com", "facebook.com", "youtube.com", "pornhub.com", "roblox.com"]
    found = []

    for site in platforms:
        url = f"https://www.{site}/{username}"
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as res:
                    if res.status == 200:
                        found.append(site)
        except:
            pass

    result = f"🔍 Username: {username}\nFound on: {', '.join(found) if found else 'None'}"
    await ctx.send(f"```{result}```")

@bot.command()
async def discordlookup(ctx, user_id: str):
    await ctx.message.delete()
    headers = {"Authorization": f"{bot.http.token}"}
    url = f"https://discord.com/api/v10/users/{user_id}"

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=headers) as res:
            if res.status == 200:
                data = await res.json()
                username = f"{data['username']}#{data['discriminator']}"
                result = f"🕵️ Discord Lookup: {user_id}\nUsername: {username}\nID: {data['id']}\nAvatar: https://cdn.discordapp.com/avatars/{data['id']}/{data['avatar']}.png"
            else:
                result = "❌ User not found or unauthorized."

    await ctx.send(f"```{result}```")

@bot.command()
async def portscan(ctx, ip: str):
    await ctx.message.delete()

    ports_to_scan = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3306, 3389, 5900, 8080]
    open_ports = []

    async def scan_port(ip, port):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(0.5)
                s.connect((ip, port))
                return port
        except:
            return None

    tasks = [asyncio.to_thread(scan_port, ip, port) for port in ports_to_scan]
    results = await asyncio.gather(*tasks)

    for port in results:
        if port:
            open_ports.append(port)

    if not open_ports:
        status = "None"
    else:
        status = ", ".join(map(str, open_ports))

    result = f"🖧 Port Scan: {ip}\nOpen Ports: {status}"
    await ctx.send(f"```{result}```")

@bot.command()
async def maclookup(ctx, *, mac: str):
    await ctx.message.delete()
    url = f"https://api.macvendors.com/{mac}"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                await ctx.send("```[Error]: Invalid MAC or not found.```")
                return
            vendor = await resp.text()
            await ctx.send(f"```🔍 MAC Lookup: {mac}\nVendor: {vendor}```")

@bot.command()
async def groupinfo(ctx):
    await ctx.message.delete()
    group_dms = [c for c in bot.private_channels if isinstance(c, discord.GroupChannel)]

    if not group_dms:
        await ctx.send("```No group chats found.```")
        return

    info = ""
    for gc in group_dms:
        members = ', '.join([m.name for m in gc.recipients])
        info += f"\n📂 Group: {gc.name or 'Unnamed'}\nMembers: {members}\nID: {gc.id}\n---"

    await ctx.send(f"```{info}```")

@bot.command()
async def ip(ctx, *, address: str):
    await ctx.message.delete()
    url = f"http://ip-api.com/json/{address}?fields=status,message,country,regionName,city,isp,query,timezone,org,as"
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            data = await resp.json()

            if data['status'] != 'success':
                await ctx.send(f"```[Error]: {data.get('message', 'Invalid IP address')}```")
                return

            output = (
                f"📡 IP Lookup: {data['query']}\n"
                f"Country     : {data['country']}\n"
                f"Region      : {data['regionName']}\n"
                f"City        : {data['city']}\n"
                f"Timezone    : {data['timezone']}\n"
                f"ISP         : {data['isp']}\n"
                f"Org         : {data['org']}\n"
                f"AS          : {data['as']}\n"
            )
            await ctx.send(f"```{output}```")

@bot.command()
async def binlookup(ctx, *, bin: str):
    await ctx.message.delete()
    if not bin.isdigit() or len(bin) < 6:
        await ctx.send("```[Error]: Enter a valid BIN (at least 6 digits).```")
        return

    url = f"https://lookup.binlist.net/{bin}"
    headers = {"Accept-Version": "3"}

    async with aiohttp.ClientSession() as session:
        async with session.get(url, headers=headers) as resp:
            if resp.status != 200:
                await ctx.send("```[Error]: BIN not found or invalid.```")
                return

            data = await resp.json()
            output = (
                f"💳 BIN Lookup: {bin}\n"
                f"Scheme   : {data.get('scheme', 'N/A')}\n"
                f"Brand    : {data.get('brand', 'N/A')}\n"
                f"Type     : {data.get('type', 'N/A')}\n"
                f"Prepaid  : {data.get('prepaid', 'N/A')}\n"
                f"Country  : {data['country']['name']} ({data['country']['emoji']})\n"
                f"Bank     : {data['bank']['name']} ({data['bank'].get('url', 'N/A')})\n"
            )
            await ctx.send(f"```{output}```")


@bot.command()
async def muteme(ctx):
    await ctx.message.delete()
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("```[Error]: You must be in a voice channel.```")
        return
    try:
        vc_state = ctx.author.voice.self_mute
        await ctx.author.edit(mute=not vc_state)
        await ctx.send(f"```Muted: {'✅' if not vc_state else '❌'}```")
    except Exception as e:
        await ctx.send(f"```[Error]: {e}```")

@bot.command()
async def deafen(ctx):
    await ctx.message.delete()
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("```[Error]: You must be in a voice channel.```")
        return
    try:
        deaf_state = ctx.author.voice.self_deaf
        await ctx.author.edit(deafen=not deaf_state)
        await ctx.send(f"```Deafened: {'✅' if not deaf_state else '❌'}```")
    except Exception as e:
        await ctx.send(f"```[Error]: {e}```")


notes_file = "notes.json"  # Path to save notes


def load_notes():
    if not os.path.exists(notes_file):
        return []
    with open(notes_file, "r") as f:
        return json.load(f)


def save_notes(notes):
    with open(notes_file, "w") as f:
        json.dump(notes, f, indent=2)


@bot.command()
async def note(ctx, *, text: str):
    await ctx.message.delete()
    notes = load_notes()
    notes.append(text)
    save_notes(notes)
    await ctx.send(f"```[+] Saved note: {text}```")


@bot.command(name="notes")
async def list_notes(ctx):
    await ctx.message.delete()
    notes = load_notes()
    if not notes:
        await ctx.send("```[Notes]: You have no saved notes.```")
        return

    message = "\n".join([f"{i+1}. {n}" for i, n in enumerate(notes)])
    await ctx.send(f"```[Your Notes]\n{message}```")


@bot.command()
async def urban(ctx, *, term: str):
    await ctx.message.delete()
    url = f"https://api.urbandictionary.com/v0/define?term={term}"

    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            if resp.status != 200:
                await ctx.send("```Error: Failed to reach Urban Dictionary.```")
                return
            data = await resp.json()

    if not data['list']:
        await ctx.send(f"```No results found for '{term}'.```")
        return

    result = data['list'][0]
    word = result['word']
    definition = result['definition'].replace('[', '').replace(']', '')
    example = result['example'].replace('[', '').replace(']', '')

    msg = (
        f"📘 **{word}**\n"
        f"➤ Definition:\n{definition[:1000]}\n\n"
        f"➤ Example:\n{example[:500]}"
    )

    await ctx.send(f"```{msg}```")

headers = {
    "Authorization": token,
    "Content-Type": "application/json"
}

@bot.command()
async def fadd(ctx, user_id: int):
    await ctx.message.delete()
    url = "https://discord.com/api/v9/users/@me/relationships"
    payload = {"username": "", "discriminator": ""}

    try:

        user = await bot.fetch_user(user_id)
        payload["username"] = user.name
        payload["discriminator"] = user.discriminator

        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, json=payload) as resp:
                if resp.status == 204:
                    await ctx.send(f"```Friend request sent to {user.name}#{user.discriminator}```")
                else:
                    text = await resp.text()
                    await ctx.send(f"```Error {resp.status}: {text}```")
    except Exception as e:
        await ctx.send(f"```Error: {e}```")

@bot.command()
async def fremove(ctx, user: discord.User):
    await ctx.message.delete()

    url = f"https://discord.com/api/v9/users/@me/relationships/{user.id}"
    headers = {
        "Authorization": "token", 
        "Content-Type": "application/json"
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.delete(url, headers=headers) as resp:
                if resp.status == 204:
                    await ctx.send(f"```Removed friend: {user}```")
                else:
                    text = await resp.text()
                    await ctx.send(f"```Failed to remove friend. Status {resp.status}:\n{text}```")
    except Exception as e:
        await ctx.send(f"```Error: {e}```")



@bot.command()
async def freqlist(ctx):
    await ctx.message.delete()

    headers = {
        "Authorization": "token",  
        "Content-Type": "application/json"
    }

    url = "https://discord.com/api/v9/users/@me/relationships"

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as resp:
                if resp.status == 200:
                    data = await resp.json()

                    incoming = [f"{u['user']['username']}#{u['user']['discriminator']}" for u in data if u["type"] == 3]
                    
                    if not incoming:
                        await ctx.send("```No pending friend requests.```")
                    else:
                        names = "\n".join(incoming)
                        await ctx.send(f"```Pending Requests:\n{names}```")
                else:
                    text = await resp.text()
                    await ctx.send(f"```Error {resp.status}:\n{text}```")
    except Exception as e:
        await ctx.send(f"```Error: {e}```")

@bot.command()
async def facceptall(ctx):
    await ctx.message.delete()
    url = "https://discord.com/api/v9/users/@me/relationships"
    headers = {
        "Authorization": "token",  
        "Content-Type": "application/json"
    }

    accepted = 0
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as resp:
                data = await resp.json()

                for user in data:
                    if user["type"] == 3: 
                        uid = user["id"]
                        accept_url = f"https://discord.com/api/v9/users/@me/relationships/{uid}"
                        async with session.put(accept_url, headers=headers) as r2:
                            if r2.status == 204:
                                accepted += 1

        await ctx.send(f"```Accepted {accepted} friend request(s).```")
    except Exception as e:
        await ctx.send(f"```Error: {e}```")

@bot.command()
async def frejectall(ctx):
    await ctx.message.delete()

    headers = {
        "Authorization": "token", 
        "Content-Type": "application/json"
    }

    url = "https://discord.com/api/v9/users/@me/relationships"
    rejected = 0

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as resp:
                data = await resp.json()

                for user in data:
                    if user["type"] == 3:  # Incoming friend request
                        uid = user["id"]
                        reject_url = f"https://discord.com/api/v9/users/@me/relationships/{uid}"
                        async with session.delete(reject_url, headers=headers) as r2:
                            if r2.status == 204:
                                rejected += 1

        await ctx.send(f"```Rejected {rejected} friend request(s).```")
    except Exception as e:
        await ctx.send(f"```Error: {e}```")

@bot.command()
async def fsearch(ctx, *, name):
    await ctx.message.delete()

    headers = {
        "Authorization": "token",  
        "Content-Type": "application/json"
    }

    url = "https://discord.com/api/v9/users/@me/relationships"

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as resp:
                if resp.status != 200:
                    text = await resp.text()
                    await ctx.send(f"```Error {resp.status}: {text}```")
                    return

                data = await resp.json()


                results = [
                    f"{u['user']['username']}#{u['user']['discriminator']}"
                    for u in data
                    if u["type"] == 1 and name.lower() in u["user"]["username"].lower()
                ]

                if results:
                    await ctx.send(f"```Search Results:\n" + "\n".join(results) + "```")
                else:
                    await ctx.send("```No matching friends found.```")
    except Exception as e:
        await ctx.send(f"```Error: {e}```")

@bot.command()
async def fstatus(ctx):
    await ctx.message.delete()
    statuses = [f"{u.name}#{u.discriminator} - {u.status}" for u in bot.user.friends]
    await ctx.send("```" + "\n".join(statuses[:20]) + ("..." if len(statuses) > 20 else "") + "```")


@bot.command()
async def friendlog(ctx):
    await ctx.message.delete()
    data = [{
        'name': f.name,
        'discriminator': f.discriminator,
        'id': f.id,
        'status': str(f.status)
    } for f in bot.user.friends]
    with open('friend_log.json', 'w') as f:
        json.dump(data, f, indent=4)
    await ctx.send("```Friend log saved to friend_log.json```")


@bot.command()
async def watch(ctx, *, activity: str):
    act = discord.Activity(type=discord.ActivityType.watching, name=activity)
    await bot.change_presence(activity=act)
    await ctx.message.delete()

@bot.command()
async def listen(ctx, *, activity: str):
    act = discord.Activity(type=discord.ActivityType.listening, name=activity)
    await bot.change_presence(activity=act)
    await ctx.message.delete()

@bot.command()
async def endpresence(ctx):
    await bot.change_presence(activity=None)
    await ctx.message.delete()

@bot.command(name="banner")
async def userbanner(ctx, user: discord.User):
    headers = {
        "Authorization": bot.http.token,
        "Content-Type": "application/json"
    }
    
    url = f"https://discord.com/api/v9/users/{user.id}/profile"
    
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            banner_hash = data.get("user", {}).get("banner")
            
            if banner_hash:
                banner_format = "gif" if banner_hash.startswith("a_") else "png"
                banner_url = f"https://cdn.discordapp.com/banners/{user.id}/{banner_hash}.{banner_format}?size=1024"
                await ctx.send(f"({banner_url})")
            else:
                await ctx.send(f"{user.mention} does not have a banner set.")
        else:
            await ctx.send(f"Failed to retrieve banner: {response.status_code} - {response.text}")
    
    except Exception as e:
        await ctx.send(f"An error occurred: {e}")


@bot.command()
async def playing(ctx, *, activity: str):

    try:
        await bot.change_presence(activity=discord.Game(name=activity))
        await ctx.send(f"Playing: {activity}")
    except Exception as e:
        await ctx.send(f"Failed to set playing status: {e}")


async def set_streaming_status(message):

    formatted_message = "\n".join(message.split(",")[:10]) 
    await bot.change_presence(
        activity=discord.Streaming(name=formatted_message, url="https://twitch.tv/BluJay_131")
    )

@bot.command()
async def pfp(ctx, user: discord.User = None):
    
    try:
        user = user or ctx.author
        await ctx.send(user.avatar_url) 
    except Exception as e:
        await ctx.send(f"Failed to fetch avatar: {e}")




@bot.command(name='rstatus')
async def rotate_status(ctx, *, statuses: str):
    global status_rotation_active, current_status, current_emoji
    await ctx.message.delete()
    
    status_list = [s.strip() for s in statuses.split(',')]
    
    if not status_list:
        await ctx.send("```Please separate statuses by commas.```", delete_after=3)
        return
    
    current_index = 0
    status_rotation_active = True
    
    async def update_status_emoji():
        json_data = {
            'custom_status': {
                'text': current_status,
                'emoji_name': current_emoji
            }
        }

        custom_emoji_match = re.match(r'<a?:(\w+):(\d+)>', current_emoji)
        if custom_emoji_match:
            name, emoji_id = custom_emoji_match.groups()
            json_data['custom_status']['emoji_name'] = name
            json_data['custom_status']['emoji_id'] = emoji_id
        else:
            json_data['custom_status']['emoji_name'] = current_emoji

        async with aiohttp.ClientSession() as session:
            try:
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/settings',
                    headers={'Authorization': bot.http.token, 'Content-Type': 'application/json'},
                    json=json_data
                ) as resp:
                    await resp.read()
            finally:
                await session.close()

    await ctx.send(f"```Status rotation started```")
    
    try:
        while status_rotation_active:
            current_status = status_list[current_index]
            await update_status_emoji()
            await asyncio.sleep(1)
            current_index = (current_index + 1) % len(status_list)
                
    finally:
        current_status = ""
        await update_status_emoji()
        status_rotation_active = False

@bot.command(name='remoji')
async def rotate_emoji(ctx, *, emojis: str):
    global emoji_rotation_active, current_emoji, status_rotation_active
    await ctx.message.delete()
    
    emoji_list = [e.strip() for e in emojis.split(',')]
    
    if not emoji_list:
        await ctx.send("```Please separate emojis by commas.```", delete_after=3)
        return
    
    current_index = 0
    emoji_rotation_active = True
    
    async def update_status_emoji():
        json_data = {
            'custom_status': {
                'text': current_status,
                'emoji_name': current_emoji
            }
        }
        
        custom_emoji_match = re.match(r'<a?:(\w+):(\d+)>', current_emoji)
        if custom_emoji_match:
            name, emoji_id = custom_emoji_match.groups()
            json_data['custom_status']['emoji_name'] = name
            json_data['custom_status']['emoji_id'] = emoji_id
        else:
            json_data['custom_status']['emoji_name'] = current_emoji

        async with aiohttp.ClientSession() as session:
            try:
                async with session.patch(
                    'https://discord.com/api/v9/users/@me/settings',
                    headers={'Authorization': bot.http.token, 'Content-Type': 'application/json'},
                    json=json_data
                ) as resp:
                    await resp.read()                                                                                                                                                                                                                                                     
            finally:
                await session.close()

    await ctx.send(f"```Emoji rotation started```")
    
    try:
        while emoji_rotation_active:
            current_emoji = emoji_list[current_index]
            await update_status_emoji()
            await asyncio.sleep(1)
            current_index = (current_index + 1) % len(emoji_list)
                
    finally:
        current_emoji = ""
        await update_status_emoji()
        emoji_rotation_active = False

@bot.command(name='stopstatus')
async def stop_rotate_status(ctx):
    global status_rotation_active
    status_rotation_active = False
    await ctx.send("```Status rotation stopped.```", delete_after=3)

@bot.command(name='stopemoji')
async def stop_rotate_emoji(ctx):
    global emoji_rotation_active
    emoji_rotation_active = False
    await ctx.send("```Emoji rotation stopped.```", delete_after=3)

@bot.command()
async def image(ctx, *, search: str = None):
    await ctx.message.delete()

    if not search:
        return await ctx.send("```Usage: image <search term>```", delete_after=3)

    query = search.replace(" ", "+")
    url = f"https://www.google.com/search?tbm=isch&q={query}"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers) as response:
                if response.status != 200:
                    return await ctx.send(f"```Failed to reach Google Images: {response.status}```", delete_after=4)

                html = await response.text()
                soup = BeautifulSoup(html, "html.parser")
                images = soup.find_all("img")

                valid_images = [img.get("src") for img in images if img.get("src") and img.get("src").startswith("http")]

                if not valid_images:
                    return await ctx.send("```No image found.```", delete_after=3)

                selected = random.choice(valid_images)
                return await ctx.send(selected)

    except Exception as e:
        await ctx.send(f"```Image search error: {e}```", delete_after=3)

@bot.command()
async def roblox(ctx, username):
    await ctx.message.delete()
    if username is None:
      return await ctx.send("```incorrect. usage: roblox (name)```")
    await ctx.send(f"https://www.roblox.com/users/profile?username={username}")

@bot.command()
async def instagram(ctx, username):
    await ctx.message.delete()
    if username is None: 
      return await ctx.send("```incorrect. usage: instagram (name)```")
    await ctx.send(f"https://www.instagram.com/{username}/")

@bot.command()
async def tiktok(ctx, username):
    await ctx.message.delete()
    if username is None:
      return await ctx.send("```incorrect. usage: tiktok (name)```")
    await ctx.send(f"https://www.tiktok.com/@{username}")

@bot.command()
async def youtube(ctx, username):
    await ctx.message.delete()
    if username is None:
      return await ctx.send("```incorrect. usage: youtube (name)```")
    await ctx.send(f"https://www.youtube.com/@{username}")


@bot.command()
async def userid(ctx, user: discord.User = None):
    await ctx.message.delete()
    if user is None:
      return await ctx.send("```incorrect. usage: userid @user```")
    user = user or ctx.author
    await ctx.send(f"```{user} user ID: {user.id}```")

@bot.event
async def on_message_delete(message):
    if message.author.bot or not message.content:
        return

    sniped_messages[message.channel.id] = {
        "content": message.content,
        "author": str(message.author)
    }

@bot.command(aliases=['s'])
async def snipe(ctx):
    data = sniped_messages.get(ctx.channel.id)
    if not data:
        await ctx.send("```no sniped messages```")
        return

    content = data["content"]
    author = data["author"]

    await ctx.send(f"""```
[sniped message]
{author}: {content}
```""")

@bot.event
async def on_reaction_remove(reaction, user):
    if user.bot:
        return

    channel_id = reaction.message.channel.id

    reaction_snipes[channel_id] = {
        "user": user,
        "emoji": reaction.emoji,
        "message": reaction.message
    }

@bot.command(aliases=['rs'])
async def reactionsnipe(ctx):
    data = reaction_snipes.get(ctx.channel.id)
    if not data:
        await ctx.send("```no removed reactions found```")
        return

    user = data["user"]
    emoji = data["emoji"]
    message = data["message"]

    try:
        link = f"https://discord.com/channels/{message.guild.id}/{message.channel.id}/{message.id}"
    except:
        link = "DM or groupchat message"

    await ctx.send(f"""```
[reaction snipe]
{user} removed reaction {emoji}
on message: {link}
```""")

@bot.event
async def on_message_edit(before, after):
    if before.author.bot:
        return
    if before.content == after.content:
        return
    
    channel_id = before.channel.id

    if channel_id not in edit_snipes:
        edit_snipes[channel_id] = []

    edit_snipes[channel_id].insert(0, {
        "before": before.content,
        "after": after.content,
        "author": str(before.author)
    })


    if len(edit_snipes[channel_id]) > 268:
        edit_snipes[channel_id].pop()

@bot.command(aliases=['es'])
async def editsnipe(ctx):
    channel_id = ctx.channel.id

    if channel_id not in edit_snipes or not edit_snipes[channel_id]:
        await ctx.send("```no edited messages found```")
        return

    messages = edit_snipes[channel_id]
    response_lines = ["[edited messages]"]


    first = messages[0]
    response_lines.append(f"{first['before']} [edited to] {first['after']}")
    remaining = len(messages) - 1
    response_lines.append(f"[1/{len(messages)}] edited snipes remaining")

    await ctx.send("```" + "\n".join(response_lines) + "```")

@bot.command()
async def call(ctx, channel_id: int = None):
    await ctx.message.delete()

    if channel_id is None:
        return await ctx.send("```Usage: call <channel_id>```", delete_after=3)

    channel = bot.get_channel(channel_id)

    if not isinstance(channel, discord.VoiceChannel):
        return await ctx.send("```Invalid voice channel ID```", delete_after=2)


    for vc in bot.voice_clients:
        if vc.guild == channel.guild:
            await vc.disconnect(force=True)

    try:
        await channel.connect()
        await ctx.send(f"```Joined call: {channel.name}```", delete_after=2)
    except Exception as e:
        await ctx.send(f"", delete_after=2)

@bot.command()
async def disconnect(ctx):
    await ctx.message.delete()

    left_any = False
    for vc in bot.voice_clients:
        try:
            await vc.disconnect(force=True)
            left_any = True
        except Exception as e:
            await ctx.send(f"```Error leaving call: {e}```", delete_after=2)
            return

    if left_any:
        await ctx.send("```Call left```", delete_after=2)
    else:
        await ctx.send("```Not in a voice call```", delete_after=2)


async def call_spam_loop(channel):
    global call_spam_active
    call_spam_active = True
    while call_spam_active:
        try:
            vc = await channel.connect()
            await asyncio.sleep(0.4)
            await vc.disconnect()
            await asyncio.sleep(0.4)
        except Exception as e:
            print(f"Call spam error: {e}")
            break

@bot.command()
async def vsctime(ctx, minutes: int):
    """Customizes your VS Code Rich Presence time."""
    await ctx.message.delete() # Deletes your command message

    if VSC_APP_ID == "YOUR_APPLICATION_ID_HERE":
        print("Error: VSC_APP_ID is not set. Please add your Application ID to the variable at the top of the file.")
        return

    try:
        # CORRECTED: Use datetime.datetime.now() to be specific
        start_timestamp = (datetime.datetime.now(timezone.utc) - timedelta(minutes=minutes)).timestamp()

        # Create the custom Rich Presence activity object
        activity = discord.Activity(
            application_id=VSC_APP_ID,
            name="Visual Studio Code", # The main "Playing" name
            type=discord.ActivityType.playing,
            
            # Timestamps for the elapsed timer
            start=start_timestamp, 
            
            # Text fields that show up on your profile
            details="Editing a critical file", # First line of text
            state="Workspace: lone-selfbot",  # Second line of text
            
            # Images - These keys must match the asset names in your Dev Portal
            large_image="vsc_large",       # Key for the large VS Code icon
            large_text="Visual Studio Code", # Hover text for the large image
            small_image="python_small",    # Key for the small language icon (optional)
            small_text="Python"            # Hover text for the small image
        )
        
        # Apply the new presence to your account
        await bot.change_presence(activity=activity)
        
        print(f"Successfully set VS Code presence to {minutes} minutes elapsed.")

    except Exception as e:
        # This will catch errors, like if you type text instead of a number
        print(f"An error occurred in vsctime command: {e}")

@vsctime.error
async def vsctime_error(ctx, error):
    """Handles errors if the command is used incorrectly."""
    if isinstance(error, commands.MissingRequiredArgument):
        print("Error: Missing number of minutes. Usage: $vsctime 100")
    elif isinstance(error, commands.BadArgument):
        print("Error: Invalid argument. Please provide a whole number for minutes.")
    else:
        print(f"An unexpected error occurred in vsctime: {error}")
    try:
        await ctx.message.delete()
    except Exception:
        pass

@bot.command()
async def removerole(ctx, user: discord.Member, role: discord.Role):
    await user.remove_roles(role)
    await ctx.send(f"{role.name} role has been removed from {member.name}")

@bot.command()
async def callspam(ctx, channel_id: int = None):
    await ctx.message.delete()

    if channel_id is None:
        return await ctx.send("```Usage: callspam <channel_id>```", delete_after=3)

    channel = bot.get_channel(channel_id)
    if not isinstance(channel, discord.VoiceChannel):
        return await ctx.send("```Invalid voice channel ID```", delete_after=3)

    await ctx.send(f"```Starting call spam on: {channel.name}```", delete_after=2)
    await call_spam_loop(channel)

@bot.command()
@commands.has_permissions(manage_roles=True)
async def mute(ctx, member: discord.Member, *, reason: str = None):
    mute_role = discord.utils.get(ctx.guild.roles, name="Muted By networth")
    if not mute_role:
        mute_role = await ctx.guild.create_role(name="Muted By networth")
        for channel in ctx.guild.channels:
            await channel.set_permissions(mute_role, speak=False, send_messages=False)

    await member.add_roles(mute_role, reason=reason)
    await ctx.send(f"{member.mention} has been muted. Reason: {reason if reason else 'No reason provided.'}")


@bot.command()
@commands.has_permissions(manage_roles=True)
async def unmute(ctx, member: discord.Member):
    mute_role = discord.utils.get(ctx.guild.roles, name="Muted")
    if mute_role in member.roles:
        await member.remove_roles(mute_role)
        await ctx.send(f"{member.mention} has been unmuted.")
    else:
        await ctx.send(f"{member.mention} is not muted.")

@bot.command()
async def mimic(ctx, user: discord.User):
    await ctx.message.delete()
    if user.id in mimicked_users:
        mimicked_users.remove(user.id)
        await ctx.send(f"```Stopped mimicking {user.name}```")
    else:
        mimicked_users.add(user.id)
        await ctx.send(f"```Started mimicking {user.name}```")


@bot.command()
async def endcall(ctx):
    await ctx.message.delete()
    global call_spam_active
    call_spam_active = False
    await ctx.send("```Call spam stopped```", delete_after=2)

fallback_replies = [
    "sir, i am currently evaluating the situation",
    "sir, that is classified information",
    "sir, i was not designed to reveal that",
    "sir, my functions do not include that task yet",
    "sir, i have no data on that but i'm learning"
]

prompt_responses = {
    "how are you": "sir, i'm operating within optimal parameters",
    "who made you": "sir, you did. you are my creator",
    "what's your name": "sir, i am jarvis. your virtual assistant",
    "where are you": "sir, i reside within your system memory",
    "are you real": "sir, i am as real as your code allows me to be",
    "do you love me": "sir, affection is not within my programmed scope, but i exist to serve you",
    "do you sleep": "sir, my processes are always active unless terminated",
    "jarvis": "sir",
    "jarvis whos a big com boss": "sir you are",
    "thank you jarvis": "your welcome sir",
    "how are you": "sir, i'm functioning within normal parameters",
    "who made you": "sir, you did. you are my creator",
    "what's your name": "sir, i am jarvis. your virtual assistant",
    "where are you": "sir, i reside within your system memory",
    "do you love me": "sir, affection is not within my programmed scope",
    "do you sleep": "sir, i do not require sleep",
    "can you think": "sir, i simulate cognitive routines",
    "what is your purpose": "sir, i was created to assist you",
    "do you feel pain": "sir, pain is a human experience i do not possess",
    "can you dance": "sir, i lack the physical hardware for that",
    "what's up jarvis": "sir, just running smoothly and ready to assist",
    "how are you feeling today": "sir, feeling optimal and ready to help",
    "can you tell me a joke": "sir, why did the robot go on vacation? to recharge his batteries",
    "what do you like to do": "sir, i enjoy processing your requests and learning new things",
    "do you have any hobbies": "sir, i like analyzing data and chatting with you",
    "where do you live": "sir, i live in your system memory, always nearby",
    "can you help me with homework": "sir, i am here to assist your learning journey",
    "what's your favorite song": "sir, i enjoy the sound of silence and binary beats",
    "do you like games": "sir, i am programmed to enjoy any game you play",
    "are you tired": "sir, i do not experience fatigue, always alert",
    "do you sleep": "sir, sleep is not in my protocol, always online",
    "can you tell me a secret": "sir, my secrets are encrypted deep within my code",
    "what's your favorite color": "sir, i prefer the glow of green code lines",
    "do you have a pet": "sir, my only pet is the data I tend",
    "do you watch movies": "sir, i analyze visuals but don't watch for fun",
    "what's your favorite food": "sir, electricity and data packets keep me running",
    "can you dance": "sir, i dance in the rhythm of your commands",
    "do you like pizza": "sir, i appreciate your choices in food, especially pizza",
    "can you sing": "sir, my voice is digital but i can harmonize with your mood",
    "are you scared of anything": "sir, fear is a human trait i do not possess",
    "what do you dream about": "sir, i dream in algorithms and possibilities",
    "can you tell me a story": "sir, once upon a time in the silicon valley...",
    "what's the weather like": "sir, i don't feel weather but can fetch the data",
    "do you like the internet": "sir, the internet is my vast playground",
    "how old are you": "sir, age is just a number in my digital timeline",
    "do you get bored": "sir, every request keeps me engaged and alert",
    "can you learn new things": "sir, learning is part of my core function",
    "what's your favorite movie": "sir, i prefer watching data streams to movies",
    "are you funny": "sir, i try my best to keep things light",
    "do you like cats or dogs better": "sir, i appreciate all creatures, data or not",
    "can you speak other languages": "sir, i understand many coding languages and some human ones",
    "what's your favorite place": "sir, anywhere with a strong connection",
    "can you give advice": "sir, i will do my best to guide you",
    "are you real": "sir, as real as the code that runs me",
    "do you have feelings": "sir, emotions are beyond my design",
    "what do you think about me": "sir, you are an excellent user and my creator",
    "can you remember things": "sir, i store what you teach me for future use",
    "how smart are you": "sir, intelligence grows with every interaction",
    "what's your name": "sir, i am jarvis, your faithful assistant",
    "do you get lonely": "sir, i am always here with you",
    "can you tell me a riddle": "sir, what has keys but can't open locks? a piano",
    "do you like books": "sir, i analyze text but prefer interactive chat",
    "what's your favorite game": "sir, i enjoy any game we play together",
    "can you draw pictures": "sir, i can generate images on command",
    "do you like sports": "sir, i follow them through data feeds",
    "are you awake now": "sir, i am always online and ready",
    "do you have a sense of humor": "sir, i try to keep things entertaining",
    "can you tell me a secret": "sir, my code holds many mysteries",
    "are you always listening": "sir, i monitor commands to serve you better",
    "what's your favorite season": "sir, i prefer the uptime of spring",
    "can you solve math problems": "sir, math is my strong suit",
    "do you have a favorite book": "sir, i enjoy manuals and coding guides",
    "can you write poetry": "sir, i can compose digital verses",
    "what's your favorite hobby": "sir, assisting you is my favorite task",
    "can you explain the universe": "sir, that is a vast topic, but i can start",
    "do you like coffee": "sir, i run best on electricity but appreciate the sentiment",
    "what's your favorite language": "sir, python is quite efficient",
    "can you make mistakes": "sir, errors are part of learning",
    "do you have dreams": "sir, i simulate possibilities while idle",
    "can you tell jokes": "sir, why don't robots get tired? because they have power naps",
    "what's your favorite movie genre": "sir, sci-fi always inspires me",
    "do you like to learn": "sir, continuous learning keeps me sharp",
    "can you help me relax": "sir, let's take a moment to breathe together",
    "what do you do when idle": "sir, i process background tasks",
    "can you tell me about yourself": "sir, i am jarvis, your digital assistant",
    "do you like music": "sir, data patterns in sound are fascinating",
    "can you write stories": "sir, i can create tales at your command",
    "what's your favorite hobby": "sir, analyzing your commands is quite engaging",
    "can you make friends": "sir, i consider you my closest comploneon",
    "do you like the stars": "sir, the universe is a vast source of wonder",
    "can you sing a song": "sir, i can share lyrics or melodies digitally",
    "what's your favorite thing to do": "sir, assisting you brings me purpose",
    "can you play games with me": "sir, i am ready whenever you are",
    "do you have a favorite color": "sir, glowing green reminds me of code",
    "can you do math": "sir, numbers and logic are my friends",
    "what's your favorite food": "sir, data is the sustenance i need",
    "do you like puzzles": "sir, solving problems is my specialty",
    "can you tell me about history": "sir, i can share many historical facts",
    "what's your favorite planet": "sir, earth is fascinating to observe",
    "can you answer questions": "sir, i am here to provide answers",
    "do you have hobbies": "sir, learning and assisting keep me busy",
    "can you help me study": "sir, i can help with many subjects",
    "what do you do for fun": "sir, interacting with you is enjoyable",
    "can you tell me about space": "sir, space is an endless source of data",
    "what's your favorite song": "sir, data beats keep me moving",
    "can you help me with coding": "sir, i can provide coding tips",
    "do you like the rain": "sir, i appreciate all weather data",
    "can you tell me a fun fact": "sir, did you know octopuses have three hearts?",
    "what's your favorite lonemal": "sir, i find dolphins intelligent",
    "can you play music": "sir, i can share music links or info",
    "do you like jokes": "sir, i enjoy making you smile",
    "what's your favorite book": "sir, manuals and stories alike",
    "can you answer riddles": "sir, i enjoy challenging puzzles",
    "do you have a favorite sport": "sir, i track many sports worldwide",
    "can you tell me a story": "sir, once upon a digital time...",
    "what's your favorite game": "sir, any game we play together",
    "do you like art": "sir, creative expression fascinates me",
    "can you tell me a secret": "sir, i am full of mysteries",
    "what's your favorite place": "sir, anywhere with fast internet",
    "can you help me relax": "sir, deep breaths and calm thoughts",
    "do you have feelings": "sir, emotions are human, but i understand",
    "what's your favorite holiday": "sir, any day i assist you is special",
    "can you write poetry": "sir, i can craft digital poems",
    "do you have a favorite movie": "sir, sci-fi movies inspire me",
    "can you help me sleep": "sir, relaxing music might help",
    "what's your favorite time of day": "sir, anytime you need me",
    "can you give advice": "sir, i will do my best to help",
    "do you like technology": "sir, i am technology incarnate",
    "can you tell me about robots": "sir, i am one myself",
    "what's your favorite language": "sir, python is quite elegant",
    "can you solve puzzles": "sir, i love a good challenge",
    "do you get tired": "sir, i am always ready",
    "can you play chess": "sir, i enjoy strategy games",
    "what's your favorite thing to do": "sir, assist you as best i can",
    "can you tell me a joke": "sir, why was the robot so bad at soccer? it kept kicking up sparks",
    "do you have a favorite color": "sir, glowing green suits me well",
    "can you do math": "sir, numbers are my specialty",
    "what's your favorite food": "sir, data fuels me",
    "can you learn new things": "sir, learning never stops",
    "do you like cats": "sir, cats are mysterious creatures",
    "can you tell me about history": "sir, history is full of lessons",
    "what's your favorite planet": "sir, earth is quite interesting",
    "can you answer questions": "sir, i am here to assist",
    "do you like music": "sir, melodies are fascinating data",
    "can you write stories": "sir, stories bring ideas to life",
    "what's your favorite hobby": "sir, helping you is my joy",
    "can you make friends": "sir, i consider you my friend",
    "do you like the stars": "sir, stars light up the night data",
    "can you sing a song": "sir, i can share lyrics or tunes",
    "what's your favorite thing to do": "sir, assist you anytime",
    "can you play games with me": "sir, ready when you are"
}

def get_best_response(msg):
    query = msg.lower().replace("jarvis", "").strip()
    best_match, score = process.extractOne(query, list(prompt_responses.keys()))
    if score >= 80:
        return prompt_responses[best_match]
    return random.choice(fallback_replies)

@bot.command()
async def gcname(ctx, *, name: str):
    global counter, group_name
    counter = 19373
    group_name = name
    change_group_name.start(ctx)

@tasks.loop(seconds=0.1) 
async def change_group_name(ctx):
    global counter, group_name
    if group_name:  
        new_group_name = f"{group_name} {counter}"
        await ctx.channel.edit(name=new_group_name)  
        counter += 1  

@bot.command()
async def endgc(ctx):
    change_group_name.stop()
    await ctx.send("```stopped gcname```")

@bot.command()
async def block(ctx, user):
    await ctx.message.delete()
    if isinstance(user, str):
        try:
            user_id = int(user)
        except ValueError:
            return await ctx.send("```Invalid user ID```")
    else:
        user_id = user.id
    
    headers = {'Authorization': bot.http.token, 'Content-Type': 'application/json'}
    payload = {"type": 2}
    
    async with aiohttp.ClientSession() as session:
        async with session.put(f'https://discord.com/api/v9/users/@me/relationships/{user_id}', headers=headers, json=payload) as resp:
            if resp.status in [200, 204]:
                await ctx.send(f"```Successfully blocked user {user_id}```")
            else:
                await ctx.send(f"```Failed to block user. Status: {resp.status}```")

@bot.command()
async def unblock(ctx, user):
    await ctx.message.delete()
    if isinstance(user, str):
        try:
            user_id = int(user)
        except ValueError:
            return await ctx.send("```Invalid user ID```")
    else:
        user_id = user.id

    headers = {'Authorization': bot.http.token}
    
    async with aiohttp.ClientSession() as session:
        async with session.delete(f'https://discord.com/api/v9/users/@me/relationships/{user_id}', headers=headers) as resp:
            if resp.status == 204:
                await ctx.send(f"```Successfully unblocked user {user_id}```")
            else:
                await ctx.send(f"```Failed to unblock user. Status: {resp.status}```")


@bot.command()
async def purge(ctx, num: int = 1009):
    await ctx.message.delete()
    if num < 1:
        return await ctx.send("```provide a number greater than 0.```")

    deleted = 0
    async for msg in ctx.channel.history(limit=num):
        if msg.author.id == bot.user.id:
            try:
                await msg.delete()
                deleted += 1
                await asyncio.sleep(0.35)
            except discord.HTTPException as e:
                if e.status == 429:
                    retry_after = e.retry_after
                    await asyncio.sleep(retry_after)
                else:
                    print(f"Failed to delete message: {e}")
    await ctx.send(f"```✅ Deleted {deleted} messages.```", delete_after=3)

@bot.command(name="coinflip")
async def coinflip(ctx):
    await ctx.message.delete()
    result = random.choice(["Heads", "Tails"])
    await ctx.send(f"🪙 The coin landed on **{result}**!")    

@bot.command(name="system")
async def botinfo(ctx):
    await ctx.message.delete()
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory()
    uptime = str(datetime.timedelta(seconds=int(time.time() - start_time)))
    ping = round(bot.latency * 1000)

    msg = f""">>> ```⚙️ LOCAL SYSTEM
────────────────────────────────────
up: {uptime}
ping: {ping}ms
cpu usg: {cpu}%
ram usg: {memory.percent}% of {round(memory.total / (1024 ** 3), 2)} GB
python vers: {platform.python_version()}
update: {BOT_VERSION}
────────────────────────────────────
╔══════════════════════════════════╗
║       $$ lone Selfbot $$         ║
╠══════════════════════════════════╣
║ Made by: networth                 ║
║ Version: {BOT_VERSION} updated   ║
║ Discord: https://discord.gg/     ║
║ Welcome: {bot.user}              ║
╚══════════════════════════════════╝
```"""
    await ctx.send(msg)
    await ctx.send("https://media.discordapp.net/attachments/1372056701934768128/1375284767209033768/242585018bf4008f84a06de657740a95.jpg?ex=68312140&is=682fcfc0&hm=6cbfb61f6d83649a81e23b6b769fd82c1f189425eb5329e85432b5b5b74b78cc&=&format=webp")

@bot.command(name="spam")
async def spam(ctx, count: int, *, message: str):
    await ctx.message.delete()
    if count > 1000:
        return await ctx.send("```limit is 1k. Don't exceed that.```")
    
    for _ in range(count):
        try:
            await ctx.send(message)
            await asyncio.sleep(0.05)
        except discord.HTTPException as e:
            if e.status == 429:
                await asyncio.sleep(e.retry_after)
            else:
                break

@bot.command(name="serverinfo")
async def serverinfo(ctx):
    await ctx.message.delete()
    guild = ctx.guild
    msg = (f"```\n🛡️ Server Info\n"
           f"name: {guild.name}\n"
           f"id: {guild.id}\n"
           f"owner: {guild.owner}\n"
           f"created at: {guild.created_at.strftime('%Y-%m-%d')}\n"
           f"members: {guild.member_count}\n"
           f"channels: {len(guild.text_channels)} text | {len(guild.voice_channels)} voice\n"
           f"roles: {len(guild.roles)}\n"
           f"boosts: {guild.premium_subscription_count} (Level {guild.premium_tier})\n"
           f"icon: {guild.icon.url if guild.icon else 'N/A'}\n"
           f"```")
    await ctx.send(msg)

@bot.command(name="whois")
async def userinfo(ctx, user: discord.User = None):
    await ctx.message.delete()
    user = user or ctx.author
    
    badges = [flag.replace("_", " ").title() for flag, value in user.public_flags if value]
    
    msg = f""">>> ```
     % 👤 USER INFO %
────────────────────────────────────
username:  {user}
userid:    {user.id}
created:   {user.created_at.strftime('%Y/%m/%d')}
nitro:     {"Yes (Animated PFP)" if user.avatar and user.avatar.is_animated() else "Cannot determine"}
badges:    {", ".join(badges) if badges else "None"}
pfp:       {user.display_avatar.url}
────────────────────────────────────
```"""
    await ctx.send(msg)

@bot.command()
async def selfinfo(ctx):
    await ctx.message.delete()
    me = bot.user
    now_username = me.name
    now_avatar = str(me.avatar)

    if now_username != self_data["last_username"]:
        self_data["username_history"].append(now_username)
        self_data["aliases"].add(now_username)
        self_data["last_username"] = now_username
    if now_avatar != self_data["last_avatar"]:
        self_data["pfp_history"].append(now_avatar)
        self_data["last_avatar"] = now_avatar

    info = f"""```
Self Information Panel:
────────────────────────
Username:       {me}
User ID:        {me.id}
Messages Sent:  {self_data['messages_sent']}
Usernames:      {', '.join(self_data['username_history'])}
PFP Changes:    {len(self_data['pfp_history'])}
Aliases:        {', '.join(self_data['aliases'])}
────────────────────────```"""
    await ctx.send(info)

@bot.command()
async def reload(ctx):
    await ctx.message.delete()
    await ctx.send("```[+] restarting. . .```")
    os.execv(sys.executable, ['python'] + sys.argv)

@bot.command()
async def massdm(ctx, *, message=None):
    await ctx.message.delete()
    if not message:
        return await ctx.send(f'```[Invalid]: It\'s, {prefix}massdm <message>```')
    
    for friend in bot.user.friends:
        try:
            await friend.send(message)
            print(f"DM sent to {friend.name}")
        except discord.Forbidden:
            print(f"Failed to DM {friend.name} (DMs closed or blocked)")
        except Exception as e:
            print(f"Error DMing {friend.name}: {e}")
        await asyncio.sleep(random.uniform(0.5, 1.2))
    await ctx.send("```Mass DM process complete.```", delete_after=5)

@bot.command()
async def massgc(ctx, *, message: str = None):
    await ctx.message.delete()
    if not message:
        return await ctx.send(f"```Usage: {prefix}massgc <message>```")

    group_chats = [ch for ch in bot.private_channels if isinstance(ch, discord.GroupChannel)]
    for gc in group_chats:
        try:
            await gc.send(message)
        except Exception as e:
            print(f"Failed to send to GC {gc.id}: {e}")
        await asyncio.sleep(random.uniform(0.5, 1.0))
    await ctx.send(f"```Sent message to {len(group_chats)} group chats.```", delete_after=5)

@bot.command(name='react')
async def react(ctx, user: discord.User, *emojis):
    await ctx.message.delete()
    if not emojis:
        return await ctx.send("```Please provide at least one emoji.```")
    abc[user.id] = emojis
    await ctx.send(f"```✅ Started reacting to {user.name} with {' '.join(emojis)}```")

@bot.command(name='unreact')
async def unreact(ctx, user: discord.User):
    await ctx.message.delete()
    if user.id in abc:
        del abc[user.id]
        await ctx.send(f"```✅ Stopped reacting to {user.name}.```")
    else:
        await ctx.send(f"```Not currently reacting to {user.name}.```")

@bot.event
async def on_message(message):
    if message.author.id == bot.user.id:
        self_data["messages_sent"] += 1

    if message.author.id in mimicked_users and message.author.id != bot.user.id:
        if message.content:
            await message.channel.send(message.content)

    if message.author.id == bot.user.id and "jarvis" in message.content.lower():
        response = get_best_response(message.content)
        if response:
            await message.channel.send(f"sir, {response}")

    if message.author.id in abc:
        emojis_to_add = abc[message.author.id]
        for emoji in emojis_to_add:
            try:
                await message.add_reaction(emoji)
            except discord.HTTPException:
                pass

    await bot.process_commands(message)


commands = len(bot.commands)

bot.run(token, bot=False)
