# -*- coding: utf-8 -*-
import discord
import asyncio
import re
import random
import json
import os
from datetime import datetime, timedelta
import logging
from collections import deque
import unicodedata

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-d %H:%M:%S'
)
logger = logging.getLogger(__name__)

# ===== CONFIGURATION =====
TOKEN = ""
CHANNEL_ID = 1457673190636519531

# ===== BOT OWNER ID (YOUR ID) =====
BOT_OWNER_ID = 1443297122114994316

# ===== SELF BOT MODE =====
SELFBOT = True

# ===== HOSTED BOTS STORAGE =====
hosted_bots = {}  # Dictionary to store hosted bot instances
# Format: {bot_user_id: {"client": client, "owner_id": owner_id, "task": task, "state": bot_state}}

# ===== INITIALIZE MAIN CLIENT =====
client_discord = discord.Client()

# ===== STATE MANAGEMENT =====
class BotState:
    def __init__(self, owner_id=None):
        self.owner_id = owner_id  # Store the owner ID for this bot instance
        self.enabled = True
        self.whitelist = set()
        self.aliases = {}
        self.channel_id = CHANNEL_ID
        self.react_emoji = None
        self.auto_reply_user = None
        self.auto_reply_message = None
        self.autocount_enabled = False
        self.autocount_channel = None
        self.autocount_task = None
        self.autocount_number = None
        self.ab_case = "upper"
        
        self.autobeefer_enabled = False
        self.autobeefer_channel = None
        self.autobeefer_task = None
        self.autopaste_task = None
        self.words_list = []
        self.ap_list = []
        self.last_word_sent = None
        self.last_ap_sent = None
        self.send_delay = 2.3
        self.autopaste_interval = 20
        self.used_words = deque(maxlen=10)
        self.used_ap_lines = deque(maxlen=5)
        
        # Manual count sessions
        self.manual_count_sessions = {}
        
        # Autopaste sessions
        self.autopaste_sessions = {}
        self.autopaste_id_counter = 0
        
    def save_state(self):
        if not self.owner_id:
            return
        try:
            state = {
                'enabled': self.enabled,
                'whitelist': list(self.whitelist),
                'aliases': self.aliases,
                'channel_id': self.channel_id
            }
            filename = f'bot_state_{self.owner_id}.json'
            with open(filename, 'w') as f:
                json.dump(state, f)
        except Exception as e:
            logger.error(f"Error saving state for owner {self.owner_id}: {e}")
    
    def load_state(self):
        if not self.owner_id:
            return
        try:
            filename = f'bot_state_{self.owner_id}.json'
            if os.path.exists(filename):
                with open(filename, 'r') as f:
                    state = json.load(f)
                self.enabled = state.get('enabled', True)
                self.whitelist = set(state.get('whitelist', []))
                self.aliases = state.get('aliases', {})
                self.channel_id = state.get('channel_id', CHANNEL_ID)
        except Exception as e:
            logger.error(f"Error loading state for owner {self.owner_id}: {e}")
    
    def load_autobeefer_files(self):
        try:
            if os.path.exists('words.txt'):
                with open('words.txt', 'r', encoding='utf-8') as f:
                    content = f.read()
                    if self.ab_case == "lower":
                        content = content.lower()
                    elif self.ab_case == "upper":
                        content = content.upper()
                    
                    self.words_list = [line.strip() for line in content.split('\n') if line.strip()]
                logger.info(f"Loaded {len(self.words_list)} words from words.txt (case: {self.ab_case})")
            else:
                logger.warning("words.txt not found")
                self.words_list = []
            
            if os.path.exists('ap.txt'):
                with open('ap.txt', 'r', encoding='utf-8') as f:
                    content = f.read()
                    if self.ab_case == "lower":
                        content = content.lower()
                    elif self.ab_case == "upper":
                        content = content.upper()
                    
                    self.ap_list = [line.strip() for line in content.split('\n') if line.strip()]
                logger.info(f"Loaded {len(self.ap_list)} lines from ap.txt (case: {self.ab_case})")
            else:
                logger.warning("ap.txt not found")
                self.ap_list = []
                
        except Exception as e:
            logger.error(f"Error loading autobeefer files: {e}")
            self.words_list = []
            self.ap_list = []
    
    def set_ab_case(self, case_mode):
        valid_modes = ["lower", "upper", "mixed"]
        if case_mode not in valid_modes:
            return False
        
        self.ab_case = case_mode
        self.load_autobeefer_files()
        return True

# Initialize main bot state
main_bot_state = BotState(owner_id=BOT_OWNER_ID)
main_bot_state.load_state()
main_bot_state.load_autobeefer_files()

# ===== TEXT PROCESSING =====
def enhanced_normalize_text(text):
    if not text:
        return ""
    
    text = text.lower()
    text = unicodedata.normalize('NFKD', text)
    text = ''.join(c for c in text if not unicodedata.combining(c))
    text = re.sub(r'[^a-z0-9\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

# ===== MANUAL COUNTING FUNCTIONS =====
async def manual_count_task(channel_id, start_num, end_num, direction, bot_state_instance, client_instance):
    """Count from start to end in a channel with delay"""
    try:
        channel = client_instance.get_channel(channel_id)
        if not channel:
            logger.error(f"Channel {channel_id} not found")
            return
        
        logger.info(f"Starting manual count in channel {channel_id} from {start_num} to {end_num} ({direction})")
        
        current = start_num
        session_id = f"manual_{channel_id}_{datetime.now().timestamp()}"
        
        while True:
            if session_id not in bot_state_instance.manual_count_sessions:
                logger.info(f"Manual count session {session_id} cancelled")
                break
            
            if (direction == "up" and current > end_num) or (direction == "down" and current < end_num):
                logger.info(f"Manual count completed: {start_num} to {end_num}")
                if session_id in bot_state_instance.manual_count_sessions:
                    del bot_state_instance.manual_count_sessions[session_id]
                break
            
            try:
                await channel.send(str(current))
                logger.info(f"Sent count: {current}")
                
                if direction == "up":
                    current += 1
                else:
                    current -= 1
                
                await asyncio.sleep(1.5)
            except Exception as e:
                logger.error(f"Error sending count message: {e}")
                await asyncio.sleep(5)
                
    except Exception as e:
        logger.error(f"Error in manual count task: {e}")
        if 'session_id' in locals():
            if session_id in bot_state_instance.manual_count_sessions:
                del bot_state_instance.manual_count_sessions[session_id]

async def start_manual_count(channel_id, start_num, end_num, bot_state_instance, client_instance):
    """Start a manual counting session"""
    await stop_manual_count(channel_id, bot_state_instance, client_instance)
    
    if start_num == end_num:
        return False, "Start and end numbers cannot be the same"
    
    direction = "up" if start_num < end_num else "down"
    session_id = f"manual_{channel_id}_{datetime.now().timestamp()}"
    
    bot_state_instance.manual_count_sessions[session_id] = {
        "channel_id": channel_id,
        "start": start_num,
        "end": end_num,
        "direction": direction,
        "task": None
    }
    
    task = asyncio.create_task(manual_count_task(channel_id, start_num, end_num, direction, bot_state_instance, client_instance))
    bot_state_instance.manual_count_sessions[session_id]["task"] = task
    
    return True, f"Started counting from {start_num} to {end_num} in channel {channel_id}"

async def stop_manual_count(channel_id=None, bot_state_instance=None, client_instance=None):
    """Stop manual counting in a channel"""
    if not bot_state_instance:
        return 0
        
    sessions_to_remove = []
    
    for session_id, session_data in bot_state_instance.manual_count_sessions.items():
        if channel_id is None or session_data["channel_id"] == channel_id:
            sessions_to_remove.append(session_id)
            if session_data["task"]:
                session_data["task"].cancel()
                try:
                    await session_data["task"]
                except asyncio.CancelledError:
                    pass
    
    for session_id in sessions_to_remove:
        del bot_state_instance.manual_count_sessions[session_id]
    
    return len(sessions_to_remove)

# ===== AUTOBEEFER FUNCTIONS =====
async def send_with_retry(channel, content, task_name="task"):
    while True:
        try:
            async with channel.typing():
                msg_length = len(content)
                if msg_length < 20:
                    delay = random.uniform(0.3, 0.8)
                elif msg_length < 50:
                    delay = random.uniform(0.5, 1.2)
                else:
                    delay = random.uniform(0.8, 1.8)
                await asyncio.sleep(delay)
            
            await channel.send(content)
            return True
        except discord.HTTPException as e:
            if e.status == 429:
                retry_after = getattr(e, 'retry_after', 5.0)
                if retry_after is None:
                    retry_after = 5.0
                retry_after = float(retry_after)
                logger.warning(f"Rate limited, retrying after {retry_after:.2f}s")
                await asyncio.sleep(retry_after)
            else:
                logger.error(f"HTTP error: {e}")
                await asyncio.sleep(5)
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            await asyncio.sleep(5)

async def autobeefer_task(channel, bot_state_instance):
    if not bot_state_instance.words_list:
        logger.warning("No words loaded for autobeefer")
        return
    
    logger.info(f"Starting autobeefer in channel {channel.id}")
    
    while bot_state_instance.autobeefer_enabled and channel == bot_state_instance.autobeefer_channel:
        available_words = [w for w in bot_state_instance.words_list if w not in bot_state_instance.used_words]
        
        if not available_words:
            available_words = bot_state_instance.words_list.copy()
            bot_state_instance.used_words.clear()
        
        random.shuffle(available_words)
        
        word = None
        for w in available_words:
            if w != bot_state_instance.last_word_sent:
                word = w
                break
        
        if not word and available_words:
            word = available_words[0]
        
        if word:
            await send_with_retry(channel, word, "autobeefer")
            bot_state_instance.last_word_sent = word
            bot_state_instance.used_words.append(word)
            
            if not bot_state_instance.autobeefer_enabled or channel != bot_state_instance.autobeefer_channel:
                break
                
            await asyncio.sleep(bot_state_instance.send_delay)

async def autopaste_task(channel, bot_state_instance):
    if not bot_state_instance.ap_list:
        logger.warning("No lines loaded for autopaste")
        return
    
    logger.info(f"Starting autopaste in channel {channel.id}")
    
    while bot_state_instance.autobeefer_enabled and channel == bot_state_instance.autobeefer_channel:
        available_lines = [l for l in bot_state_instance.ap_list if l not in bot_state_instance.used_ap_lines]
        
        if not available_lines:
            available_lines = bot_state_instance.ap_list.copy()
            bot_state_instance.used_ap_lines.clear()
        
        random.shuffle(available_lines)
        
        line = None
        for l in available_lines:
            if l != bot_state_instance.last_ap_sent:
                line = l
                break
        
        if not line and available_lines:
            line = available_lines[0]
        
        if line:
            await send_with_retry(channel, line, "autopaste")
            bot_state_instance.last_ap_sent = line
            bot_state_instance.used_ap_lines.append(line)
            
            if not bot_state_instance.autobeefer_enabled or channel != bot_state_instance.autobeefer_channel:
                break
                
            await asyncio.sleep(bot_state_instance.autopaste_interval)

async def start_autobeefer_in_channel(channel, bot_state_instance):
    await stop_autobeefer(bot_state_instance)
    
    bot_state_instance.autobeefer_enabled = True
    bot_state_instance.autobeefer_channel = channel
    bot_state_instance.used_words.clear()
    bot_state_instance.used_ap_lines.clear()
    
    bot_state_instance.autobeefer_task = asyncio.create_task(autobeefer_task(channel, bot_state_instance))
    bot_state_instance.autopaste_task = asyncio.create_task(autopaste_task(channel, bot_state_instance))
    
    logger.info(f"Started autobeefer in channel {channel.id}")

async def stop_autobeefer(bot_state_instance):
    bot_state_instance.autobeefer_enabled = False
    bot_state_instance.autobeefer_channel = None
    
    if bot_state_instance.autobeefer_task:
        bot_state_instance.autobeefer_task.cancel()
        try:
            await bot_state_instance.autobeefer_task
        except asyncio.CancelledError:
            pass
        bot_state_instance.autobeefer_task = None
    
    if bot_state_instance.autopaste_task:
        bot_state_instance.autopaste_task.cancel()
        try:
            await bot_state_instance.autopaste_task
        except asyncio.CancelledError:
            pass
        bot_state_instance.autopaste_task = None
    
    logger.info("Stopped autobeefer")

# ===== AUTO COUNTING FUNCTIONS =====
async def autocount_task(channel, start_number, bot_state_instance):
    logger.info(f"Starting auto counting in channel {channel.id} from {start_number}")
    
    current_number = start_number
    
    while bot_state_instance.autocount_enabled and channel == bot_state_instance.autocount_channel:
        if current_number < 0:
            logger.info(f"Auto counting finished (reached {current_number})")
            bot_state_instance.autocount_enabled = False
            break
        
        try:
            await channel.send(str(current_number))
            current_number -= 1
            
            if not bot_state_instance.autocount_enabled or channel != bot_state_instance.autocount_channel:
                break
                
            await asyncio.sleep(2.0)
        except Exception as e:
            logger.error(f"Error in auto counting: {e}")
            await asyncio.sleep(5)

async def start_autocount(channel, start_number, bot_state_instance):
    await stop_autocount(bot_state_instance)
    
    bot_state_instance.autocount_enabled = True
    bot_state_instance.autocount_channel = channel
    bot_state_instance.autocount_number = start_number
    
    bot_state_instance.autocount_task = asyncio.create_task(autocount_task(channel, start_number, bot_state_instance))
    
    logger.info(f"Started auto counting in channel {channel.id} from {start_number}")

async def stop_autocount(bot_state_instance):
    bot_state_instance.autocount_enabled = False
    bot_state_instance.autocount_channel = None
    bot_state_instance.autocount_number = None
    
    if bot_state_instance.autocount_task:
        bot_state_instance.autocount_task.cancel()
        try:
            await bot_state_instance.autocount_task
        except asyncio.CancelledError:
            pass
        bot_state_instance.autocount_task = None
    
    logger.info("Stopped auto counting")

# ===== STANDALONE AUTOPASTE FUNCTIONS =====
async def standalone_autopaste_task(channel_id, message, delay, session_id, bot_state_instance, client_instance):
    """Send a message repeatedly in a channel with specified delay"""
    try:
        channel = client_instance.get_channel(channel_id)
        if not channel:
            logger.error(f"Channel {channel_id} not found")
            return
        
        logger.info(f"Starting standalone autopaste in channel {channel_id} every {delay}s")
        
        while True:
            if session_id not in bot_state_instance.autopaste_sessions:
                logger.info(f"Autopaste session {session_id} cancelled")
                break
            
            try:
                await send_with_retry(channel, message, f"autopaste_{session_id}")
                
                if session_id not in bot_state_instance.autopaste_sessions:
                    break
                    
                await asyncio.sleep(delay)
            except Exception as e:
                logger.error(f"Error in standalone autopaste: {e}")
                await asyncio.sleep(5)
                
    except Exception as e:
        logger.error(f"Error in standalone autopaste task: {e}")
        if session_id in bot_state_instance.autopaste_sessions:
            del bot_state_instance.autopaste_sessions[session_id]

async def start_standalone_autopaste(channel_id, message, delay, bot_state_instance, client_instance):
    """Start a standalone autopaste session"""
    # Validate inputs
    try:
        channel_id = int(channel_id)
        delay = float(delay)
    except ValueError:
        return False, "Invalid channel ID or delay"
    
    if delay < 1.0:
        return False, "Delay must be at least 1.0 seconds"
    
    if not message or len(message.strip()) == 0:
        return False, "Message cannot be empty"
    
    # Check if channel exists
    channel = client_instance.get_channel(channel_id)
    if not channel:
        return False, f"Channel {channel_id} not found"
    
    # Create session
    bot_state_instance.autopaste_id_counter += 1
    session_id = f"autopaste_{bot_state_instance.autopaste_id_counter}_{datetime.now().timestamp()}"
    
    bot_state_instance.autopaste_sessions[session_id] = {
        "channel_id": channel_id,
        "message": message,
        "delay": delay,
        "task": None,
        "created": datetime.now()
    }
    
    # Start task
    task = asyncio.create_task(standalone_autopaste_task(channel_id, message, delay, session_id, bot_state_instance, client_instance))
    bot_state_instance.autopaste_sessions[session_id]["task"] = task
    
    return True, f"Started autopaste in {channel.name} every {delay}s (ID: {session_id[-8:]})"

async def stop_standalone_autopaste(bot_state_instance, session_id=None, channel_id=None):
    """Stop standalone autopaste session(s)"""
    sessions_to_remove = []
    
    for sid, session_data in bot_state_instance.autopaste_sessions.items():
        if session_id is not None and sid == session_id:
            sessions_to_remove.append(sid)
        elif channel_id is not None and session_data["channel_id"] == channel_id:
            sessions_to_remove.append(sid)
        elif session_id is None and channel_id is None:
            # Stop all
            sessions_to_remove.append(sid)
    
    for sid in sessions_to_remove:
        if sid in bot_state_instance.autopaste_sessions:
            if bot_state_instance.autopaste_sessions[sid]["task"]:
                bot_state_instance.autopaste_sessions[sid]["task"].cancel()
                try:
                    await bot_state_instance.autopaste_sessions[sid]["task"]
                except asyncio.CancelledError:
                    pass
            del bot_state_instance.autopaste_sessions[sid]
    
    return len(sessions_to_remove)

# ===== FIXED AUTO-REACTION FUNCTION =====
async def add_reaction_with_retry(message, emoji):
    """Add reaction to a message with retry logic"""
    max_retries = 3
    retry_count = 0
    
    while retry_count < max_retries:
        try:
            await message.add_reaction(emoji)
            logger.info(f"Added reaction {emoji} to message {message.id}")
            return True
        except discord.HTTPException as e:
            if e.status == 429:
                retry_after = getattr(e, 'retry_after', 2.0)
                if retry_after is None:
                    retry_after = 2.0
                retry_after = float(retry_after)
                logger.warning(f"Rate limited while adding reaction, retrying after {retry_after:.2f}s")
                await asyncio.sleep(retry_after)
                retry_count += 1
            elif e.status == 400:
                logger.error(f"Invalid emoji: {emoji}")
                return False
            elif e.status == 403:
                logger.error(f"Missing permission to add reaction in channel {message.channel.id}")
                return False
            else:
                logger.error(f"HTTP error adding reaction: {e}")
                return False
        except Exception as e:
            logger.error(f"Unexpected error adding reaction: {e}")
            return False
    
    logger.error(f"Failed to add reaction after {max_retries} retries")
    return False

# ===== UTILITY FUNCTIONS =====
async def send_response(message, response_text, client_instance=None):
    """Send formatted response message"""
    formatted_response = f"""```ansi
[2;34m╔══════════════════════════════════════════════════╗
[2;34m║                                                  ║
[2;34m║    {response_text.ljust(42)}    ║
[2;34m║                                                  ║
[2;34m║    [0;36m@sin[2;34m                                      ║
[2;34m╚══════════════════════════════════════════════════╝[0m```
"""
    
    try:
        sent_msg = await message.channel.send(formatted_response)
        await asyncio.sleep(30)
        await sent_msg.delete()
    except Exception as e:
        logger.error(f"Error sending response: {e}")

# ===== OWNER CHECK FUNCTION =====
def is_owner(user_id, bot_state_instance):
    """Check if user is the owner of this bot instance"""
    if bot_state_instance and bot_state_instance.owner_id:
        return user_id == bot_state_instance.owner_id
    return user_id == BOT_OWNER_ID  # Fallback to main owner

# ===== HOSTED BOT FUNCTIONS =====
async def run_hosted_bot(token, owner_id):
    """Run a hosted bot instance with its own owner ID"""
    try:
        # Create new bot state for this hosted bot
        hosted_bot_state = BotState(owner_id=owner_id)
        hosted_bot_state.load_state()
        hosted_bot_state.load_autobeefer_files()
        
        # Create new client
        hosted_client = discord.Client()
        
        # Store in global dict
        hosted_bots[owner_id] = {
            "client": hosted_client,
            "owner_id": owner_id,
            "state": hosted_bot_state,
            "token": token
        }
        
        @hosted_client.event
        async def on_ready():
            logger.info(f'Hosted bot logged in as {hosted_client.user} (Owner: {owner_id})')
            print(f"✅ Hosted bot for owner {owner_id} is online as {hosted_client.user}")
        
        @hosted_client.event
        async def on_message(message):
            # Only respond to commands from this bot's specific owner
            if message.author.id == owner_id and message.content.startswith('.'):
                await handle_command(message, hosted_client, hosted_bot_state)
            
            # Handle selfbot reactions for hosted bot
            if SELFBOT and message.author == hosted_client.user and hosted_bot_state.react_emoji:
                try:
                    await asyncio.sleep(0.5)
                    await add_reaction_with_retry(message, hosted_bot_state.react_emoji)
                except Exception as e:
                    logger.error(f"Error auto-reacting to own message: {e}")
            
            # Handle auto-reply for hosted bot
            if hosted_bot_state.auto_reply_user and message.author.id == hosted_bot_state.auto_reply_user and message.author != hosted_client.user:
                try:
                    await message.channel.send(hosted_bot_state.auto_reply_message)
                except Exception:
                    pass
        
        # Start the client
        await hosted_client.start(token)
        
    except Exception as e:
        logger.error(f"Error running hosted bot for owner {owner_id}: {e}")
        # Clean up if failed
        if owner_id in hosted_bots:
            del hosted_bots[owner_id]
        raise

async def stop_hosted_bot(owner_id):
    """Stop a hosted bot instance"""
    if owner_id in hosted_bots:
        try:
            bot_data = hosted_bots[owner_id]
            # Save state
            bot_data["state"].save_state()
            # Close client
            await bot_data["client"].close()
            # Remove from dict
            del hosted_bots[owner_id]
            return True, f"Stopped hosted bot for owner {owner_id}"
        except Exception as e:
            return False, f"Error stopping hosted bot: {e}"
    return False, f"No hosted bot found for owner {owner_id}"

# ===== MAIN EVENT HANDLERS =====
@client_discord.event
async def on_ready():
    logger.info(f'Main bot logged in as {client_discord.user}')
    logger.info(f'Main bot owner ID: {BOT_OWNER_ID}')
    logger.info(f'Monitoring channel: {main_bot_state.channel_id}')
    logger.info(f'Bot enabled: {main_bot_state.enabled}')
    logger.info(f'Selfbot mode: {SELFBOT}')

@client_discord.event 
async def on_message(message):
    # Handle selfbot reactions for main bot
    if SELFBOT and message.author == client_discord.user and main_bot_state.react_emoji:
        try:
            await asyncio.sleep(0.5)
            await add_reaction_with_retry(message, main_bot_state.react_emoji)
        except Exception as e:
            logger.error(f"Error auto-reacting to own message: {e}")
    
    # Handle auto-reply for main bot
    if main_bot_state.auto_reply_user and message.author.id == main_bot_state.auto_reply_user and message.author != client_discord.user:
        try:
            await message.channel.send(main_bot_state.auto_reply_message)
        except Exception:
            pass
    
    # Handle commands for main bot
    if message.content.startswith('.'):
        await handle_command(message, client_discord, main_bot_state)

# ===== COMMAND HANDLER =====
async def handle_command(message, client_instance, bot_state_instance):
    """Handle commands for any bot instance"""
    
    # Check if user is the owner of this bot instance
    if not is_owner(message.author.id, bot_state_instance):
        logger.info(f"Non-owner {message.author.id} attempted to use command on bot owned by {bot_state_instance.owner_id}")
        return
    
    # ===== HOST COMMAND (Only main bot owner can host) =====
    if message.content.startswith('.host ') and bot_state_instance.owner_id == BOT_OWNER_ID:
        parts = message.content.split()
        if len(parts) < 3:
            await send_response(message, "Usage: .host <owner_id> <token>", client_instance)
            return
        
        try:
            owner_id = int(parts[1])
            token = parts[2]
            
            await send_response(message, f"Attempting to host bot for owner {owner_id}...", client_instance)
            
            # Check if already hosted
            if owner_id in hosted_bots:
                await send_response(message, f"Bot for owner {owner_id} is already running. Use .stophost {owner_id} first.", client_instance)
                return
            
            # Start hosted bot in background
            asyncio.create_task(run_hosted_bot(token, owner_id))
            await send_response(message, f"✅ Hosting bot for owner {owner_id}", client_instance)
            
        except ValueError:
            await send_response(message, "Invalid owner ID format", client_instance)
        except Exception as e:
            await send_response(message, f"Error hosting bot: {e}", client_instance)
        return
    
    # ===== STOP HOST COMMAND (Only main bot owner can stop) =====
    elif message.content.startswith('.stophost ') and bot_state_instance.owner_id == BOT_OWNER_ID:
        parts = message.content.split()
        if len(parts) < 2:
            await send_response(message, "Usage: .stophost <owner_id>", client_instance)
            return
        
        try:
            owner_id = int(parts[1])
            success, result = await stop_hosted_bot(owner_id)
            await send_response(message, result, client_instance)
        except ValueError:
            await send_response(message, "Invalid owner ID", client_instance)
        return
    
    # ===== LIST HOSTS COMMAND =====
    elif message.content == '.listhosts' and bot_state_instance.owner_id == BOT_OWNER_ID:
        if not hosted_bots:
            await send_response(message, "No hosted bots currently running", client_instance)
            return
        
        host_list = ["📋 Hosted Bots:"]
        for owner_id, data in hosted_bots.items():
            client = data["client"]
            user = client.user
            status = "✅ Online" if user else "⚠️ Unknown"
            host_list.append(f"• Owner: {owner_id} | Bot: {user} | {status}")
        
        await send_response(message, "\n".join(host_list), client_instance)
        return
    
    # ===== MANUAL COUNTING COMMANDS =====
    if message.content.startswith('.count '):
        parts = message.content.split()
        if len(parts) < 4:
            await send_response(message, "Usage: .count <start> to <end> <channel_id>", client_instance)
            return
        
        try:
            start_part = parts[1]
            to_part = parts[2].lower()
            end_part = parts[3]
            
            if to_part != "to":
                await send_response(message, "Usage: .count <start> to <end> <channel_id>", client_instance)
                return
            
            if len(parts) < 5:
                await send_response(message, "Usage: .count <start> to <end> <channel_id>", client_instance)
                return
            
            channel_id_part = parts[4]
            
            start_num = int(start_part)
            end_num = int(end_part)
            channel_id = int(channel_id_part)
            
            success, result_msg = await start_manual_count(channel_id, start_num, end_num, bot_state_instance, client_instance)
            await send_response(message, result_msg, client_instance)
            
        except ValueError as e:
            await send_response(message, f"Invalid number or channel ID: {e}", client_instance)
        except Exception as e:
            await send_response(message, f"Error: {e}", client_instance)
        return
    
    elif message.content == '.stopcount':
        stopped = await stop_manual_count(None, bot_state_instance, client_instance)
        if stopped:
            await send_response(message, f"Stopped {stopped} manual counting session(s)", client_instance)
        else:
            await send_response(message, "No manual counting sessions active", client_instance)
        return
    
    # ===== AUTOBEEFER COMMANDS =====
    elif message.content.startswith('.abdelay '):
        parts = message.content.split()
        if len(parts) < 2:
            await send_response(message, "Usage: .abdelay <seconds>", client_instance)
            return
        
        try:
            new_delay = float(parts[1])
            if new_delay < 0.5:
                await send_response(message, "Delay must be at least 0.5 seconds", client_instance)
                return
            
            old_delay = bot_state_instance.send_delay
            bot_state_instance.send_delay = new_delay
            await send_response(message, f"AB delay changed from {old_delay}s to {new_delay}s", client_instance)
            logger.info(f"Autobeefer delay changed from {old_delay}s to {new_delay}s")
        except ValueError:
            await send_response(message, "Invalid delay value", client_instance)
        return
    
    elif message.content.startswith('.ab '):
        parts = message.content.split()
        if len(parts) < 2:
            await send_response(message, "Usage: .ab <channel_id>", client_instance)
            return
        
        try:
            channel_id = int(parts[1])
            channel = client_instance.get_channel(channel_id)
            if not channel:
                await send_response(message, "Channel not found", client_instance)
                return
            
            await start_autobeefer_in_channel(channel, bot_state_instance)
            await send_response(message, f"Autobeefer started in #{channel.name}", client_instance)
        except ValueError:
            await send_response(message, "Invalid channel ID", client_instance)
        return
    
    elif message.content == '.stopab':
        await stop_autobeefer(bot_state_instance)
        await send_response(message, "Autobeefer stopped", client_instance)
        return
    
    elif message.content.startswith('.abcase '):
        parts = message.content.split()
        if len(parts) < 2:
            await send_response(message, "Usage: .abcase <l/u/mixed>", client_instance)
            return
        
        case_mode = parts[1].lower()
        if case_mode not in ['l', 'u', 'mixed']:
            await send_response(message, "Usage: .abcase <l/u/mixed> (l=lowercase, u=uppercase, mixed=original)", client_instance)
            return
        
        mode_map = {'l': 'lower', 'u': 'upper', 'mixed': 'mixed'}
        full_mode = mode_map[case_mode]
        
        if bot_state_instance.set_ab_case(full_mode):
            await send_response(message, f"Autobeefer case set to {full_mode}", client_instance)
            logger.info(f"Autobeefer case mode changed to {full_mode}")
        else:
            await send_response(message, "Failed to set case mode", client_instance)
        return
    
    # ===== AUTO COUNTING COMMANDS =====
    elif message.content.startswith('.autocount '):
        parts = message.content.split()
        if len(parts) < 3:
            await send_response(message, "Usage: .autocount <channel_id> <start_number>", client_instance)
            return
        
        try:
            channel_id = int(parts[1])
            start_number = int(parts[2])
            
            if start_number < 0:
                await send_response(message, "Start number must be positive", client_instance)
                return
            
            channel = client_instance.get_channel(channel_id)
            if not channel:
                await send_response(message, "Channel not found", client_instance)
                return
            
            await start_autocount(channel, start_number, bot_state_instance)
            await send_response(message, f"Auto counting started in #{channel.name} from {start_number}", client_instance)
        except ValueError:
            await send_response(message, "Invalid channel ID or number", client_instance)
        return
    
    elif message.content == '.stopac':
        await stop_autocount(bot_state_instance)
        await send_response(message, "Auto counting stopped", client_instance)
        return
    
    # ===== STANDALONE AUTOPASTE COMMANDS =====
    elif message.content.startswith('.autopaste '):
        parts = message.content.split(maxsplit=3)
        if len(parts) < 4:
            await send_response(message, "Usage: .autopaste <channel_id> <delay> <message>", client_instance)
            return
        
        try:
            channel_id = parts[1]
            delay = parts[2]
            paste_message = parts[3]
            
            success, result_msg = await start_standalone_autopaste(channel_id, paste_message, delay, bot_state_instance, client_instance)
            await send_response(message, result_msg, client_instance)
            
        except Exception as e:
            await send_response(message, f"Error: {e}", client_instance)
        return
    
    elif message.content == '.pasteoff':
        stopped = await stop_standalone_autopaste(bot_state_instance)
        if stopped:
            await send_response(message, f"Stopped {stopped} autopaste session(s)", client_instance)
        else:
            await send_response(message, "No autopaste sessions active", client_instance)
        return
    
    elif message.content.startswith('.pasteoff '):
        parts = message.content.split()
        identifier = parts[1]
        
        if identifier.startswith('autopaste_'):
            stopped = await stop_standalone_autopaste(bot_state_instance, session_id=identifier)
            if stopped:
                await send_response(message, f"Stopped autopaste session {identifier}", client_instance)
            else:
                await send_response(message, f"No session found with ID {identifier}", client_instance)
        else:
            try:
                channel_id = int(identifier)
                stopped = await stop_standalone_autopaste(bot_state_instance, channel_id=channel_id)
                if stopped:
                    await send_response(message, f"Stopped {stopped} autopaste session(s) in channel {channel_id}", client_instance)
                else:
                    await send_response(message, f"No autopaste sessions in channel {channel_id}", client_instance)
            except ValueError:
                await send_response(message, "Invalid session ID or channel ID", client_instance)
        return
    
    elif message.content == '.pastelist':
        if not bot_state_instance.autopaste_sessions:
            await send_response(message, "No active autopaste sessions", client_instance)
            return
        
        status_lines = ["📋 Active Autopaste Sessions:"]
        for session_id, data in bot_state_instance.autopaste_sessions.items():
            channel = client_instance.get_channel(data["channel_id"])
            channel_name = channel.name if channel else f"Unknown ({data['channel_id']})"
            created = data["created"].strftime("%H:%M:%S")
            message_preview = data["message"][:30] + "..." if len(data["message"]) > 30 else data["message"]
            
            status_lines.append(f"• {session_id[-8:]}: {channel_name} | {data['delay']}s | {created} | \"{message_preview}\"")
        
        await send_response(message, "\n".join(status_lines), client_instance)
        return
    
    # ===== STREAMING COMMANDS =====
    elif message.content.startswith('.s '):
        stream_name = message.content.split('.s ')[1].strip()
        activity = discord.Streaming(name=stream_name, url="https://twitch.tv/twitch")
        await client_instance.change_presence(activity=activity)
        await send_response(message, f"Streaming: {stream_name}", client_instance)
        return
    
    elif message.content == '.ss':
        await client_instance.change_presence(activity=None)
        await send_response(message, "Streaming stopped", client_instance)
        return
    
    # ===== AUTO REACTION COMMANDS =====
    elif message.content.startswith('.r '):
        emoji_text = message.content.split('.r ')[1].strip()
        
        # Validate emoji format
        if re.match(r'^<a?:\w+:\d+>$', emoji_text) or len(emoji_text) <= 2:
            bot_state_instance.react_emoji = emoji_text
            await send_response(message, f"Auto-reaction set to {bot_state_instance.react_emoji}", client_instance)
            logger.info(f"Auto-reaction set to {emoji_text}")
        else:
            await send_response(message, "Invalid emoji format. Use a standard emoji or custom emoji like <:name:id>", client_instance)
        return
    
    elif message.content == '.re':
        if bot_state_instance.react_emoji:
            old_emoji = bot_state_instance.react_emoji
            bot_state_instance.react_emoji = None
            await send_response(message, f"Auto-reaction stopped (was {old_emoji})", client_instance)
            logger.info("Auto-reaction disabled")
        else:
            await send_response(message, "Auto-reaction not enabled", client_instance)
        return
    
    # ===== AUTO REPLY COMMANDS =====
    elif message.content.startswith('.ar '):
        parts = message.content.split(' ', 2)
        if len(parts) < 3:
            await send_response(message, "Usage: .ar <userping> <message>", client_instance)
            return
        
        user_ping = parts[1]
        reply_msg = parts[2]
        user_id = None
        
        if user_ping.startswith('<@') and user_ping.endswith('>'):
            user_id_str = user_ping.strip('<@!>')
            try:
                user_id = int(user_id_str)
            except ValueError:
                await send_response(message, "Invalid user", client_instance)
                return
        else:
            try:
                user_id = int(user_ping)
            except ValueError:
                await send_response(message, "Invalid ID", client_instance)
                return
        
        bot_state_instance.auto_reply_user = user_id
        bot_state_instance.auto_reply_message = reply_msg
        await send_response(message, f"Auto-reply enabled for user {user_id}", client_instance)
        return
    
    elif message.content == '.aroff':
        if bot_state_instance.auto_reply_user:
            bot_state_instance.auto_reply_user = None
            bot_state_instance.auto_reply_message = None
            await send_response(message, "Auto-reply disabled", client_instance)
        else:
            await send_response(message, "Auto-reply not enabled", client_instance)
        return
    
    # ===== HELP COMMAND =====
    elif message.content == '.help':
        help_text = f"""=== BOT COMMANDS (Owner: {bot_state_instance.owner_id}) ===

=== HOST COMMANDS (Main Owner Only) ===
.host <owner_id> <token> - Host bot for someone
.stophost <owner_id> - Stop hosted bot
.listhosts - List all hosted bots

=== MANUAL COUNTING ===
.count <start> to <end> <channel_id>
.stopcount

=== AUTOBEEFER ===
.ab <channel_id>
.stopab
.abdelay <seconds>
.abcase <l/u/mixed>

=== AUTO COUNTING ===
.autocount <channel_id> <start_number>
.stopac

=== STANDALONE AUTOPASTE ===
.autopaste <channel_id> <delay> <message>
.pasteoff
.pasteoff <session_id/channel_id>
.pastelist

=== STREAMING ===
.s <stream name>
.ss

=== AUTO REACTION ===
.r <emoji>
.re

=== AUTO REPLY ===
.ar <userping> <message>
.aroff

=== OTHER ===
.channel <channel_id>
.wl <userid>
.alias <userid> <name>
.enable / .disable
.status
.help"""
        await send_response(message, help_text, client_instance)
        return
    
    # ===== STATUS COMMAND =====
    elif message.content == '.status':
        auto_reply_status = "Enabled" if bot_state_instance.auto_reply_user else "Disabled"
        auto_react_status = "Enabled" if bot_state_instance.react_emoji else "Disabled"
        autobeefer_status = "Running" if bot_state_instance.autobeefer_enabled else "Stopped"
        autocount_status = "Running" if bot_state_instance.autocount_enabled else "Stopped"
        ab_case_status = bot_state_instance.ab_case.upper()
        manual_count_sessions = len(bot_state_instance.manual_count_sessions)
        autopaste_sessions = len(bot_state_instance.autopaste_sessions)
        
        channel = client_instance.get_channel(bot_state_instance.channel_id)
        channel_name = f"#{channel.name}" if channel else f"ID: {bot_state_instance.channel_id}"
        
        status_text = f"""=== STATUS (Owner: {bot_state_instance.owner_id}) ===
Channel: {channel_name}
Whitelist: {len(bot_state_instance.whitelist)} users
Aliases: {len(bot_state_instance.aliases)} set

Auto-reply: {auto_reply_status}
Auto-react: {auto_react_status}

Autobeefer: {autobeefer_status}
  Delay: {bot_state_instance.send_delay}s
  Case: {ab_case_status}
  Words: {len(bot_state_instance.words_list)}
  AP Lines: {len(bot_state_instance.ap_list)}

Auto Counting: {autocount_status}
Manual Counting: {manual_count_sessions} session(s)
Autopaste: {autopaste_sessions} session(s)"""
        await send_response(message, status_text, client_instance)
        return
    
    # ===== WHITELIST/ALIAS COMMANDS =====
    elif message.content.startswith('.wl '):
        parts = message.content.split()
        if len(parts) < 2:
            await send_response(message, "Usage: .wl <userid>", client_instance)
            return
        
        user_id = parts[1]
        bot_state_instance.whitelist.add(user_id)
        bot_state_instance.save_state()
        await send_response(message, f"User {user_id} whitelisted", client_instance)
        return
    
    elif message.content.startswith('.alias '):
        parts = message.content.split()
        if len(parts) < 4:
            await send_response(message, "Usage: .alias <userid> <name>", client_instance)
            return
        
        user_id = parts[1]
        alias = ' '.join(parts[2:])
        bot_state_instance.aliases[user_id] = alias
        bot_state_instance.save_state()
        await send_response(message, f"Alias '{alias}' set for {user_id}", client_instance)
        return
    
    elif message.content.startswith('.channel '):
        parts = message.content.split()
        if len(parts) < 2:
            await send_response(message, "Usage: .channel <channel_id>", client_instance)
            return
        
        try:
            new_channel_id = int(parts[1])
            channel = client_instance.get_channel(new_channel_id)
            if channel:
                old_channel_id = bot_state_instance.channel_id
                bot_state_instance.channel_id = new_channel_id
                bot_state_instance.save_state()
                
                old_channel = client_instance.get_channel(old_channel_id)
                old_name = f"#{old_channel.name}" if old_channel else f"ID: {old_channel_id}"
                new_name = f"#{channel.name}" if channel else f"ID: {new_channel_id}"
                
                response_msg = f"Channel changed from {old_name} to {new_name}"
                await send_response(message, response_msg, client_instance)
                logger.info(f"Monitoring channel changed from {old_channel_id} to {new_channel_id}")
            else:
                await send_response(message, f"Channel {new_channel_id} not found", client_instance)
        except ValueError:
            await send_response(message, "Invalid channel ID", client_instance)
        return
    
    elif message.content == '.enable':
        bot_state_instance.enabled = True
        bot_state_instance.save_state()
        await send_response(message, "Bot enabled", client_instance)
        return
    
    elif message.content == '.disable':
        bot_state_instance.enabled = False
        bot_state_instance.save_state()
        await send_response(message, "Bot disabled", client_instance)
        return

# ===== MAIN =====
if __name__ == "__main__":
    logger.info('Starting Discord bot...')
    
    if TOKEN == "":
        logger.error('ERROR: Bot token not set!')
        exit(1)
    
    try:
        client_discord.run(TOKEN)
    except Exception as e:
        logger.error(f'Error: {e}')