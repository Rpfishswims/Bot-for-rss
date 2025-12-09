import discord
from discord.ext import commands
import pytesseract
from PIL import Image
import re

# ---------- CONFIG ----------
TOKEN = ""   # ← paste your token here
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
# Change above path if your Tesseract installed elsewhere
# ----------------------------

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

# Test command
@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

# OCR command
@bot.command()
async def scan(ctx):
    if len(ctx.message.attachments) == 0:
        await ctx.send("❌ Please attach an image of your inventory.")
        return

    img = ctx.message.attachments[0]
    await ctx.send("🔍 Scanning image… please wait.")

    # Download image
    file_path = "inventory.jpg"
    await img.save(file_path)

    # OCR text
    text = pytesseract.image_to_string(Image.open(file_path))

    # Extract numbers for resources
    def find(pattern):
        match = re.search(pattern, text, re.IGNORECASE)
        return match.group(1) if match else "0"

    wood = find(r"Wood[: ]+([\d,\.]+)")
    stone = find(r"Stone[: ]+([\d,\.]+)")
    gold = find(r"Gold[: ]+([\d,\.]+)")
    food = find(r"Food[: ]+([\d,\.]+)")
    gems = find(r"Gems[: ]+([\d,\.]+)")

    # Reply
    result = (
        "**📦 Inventory Scan Complete:**\n"
        f"🌲 Wood: **{wood}**\n"
        f"🪨 Stone: **{stone}**\n"
        f"🥩 Food: **{food}**\n"
        f"💰 Gold: **{gold}**\n"
        f"💎 Gems: **{gems}**"
    )

    await ctx.send(result)

@bot.event
async def on_ready():
    print(f"Bot is online as {bot.user}!")

bot.run(TOKEN)
