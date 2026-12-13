from threading import Thread
from http.server import HTTPServer, BaseHTTPRequestHandler
import os
import discord
from discord.ext import commands

# --- IMPROVED WEBSERVER FOR MONITORING (Handles GET and HEAD) ---
class MyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is online!")

    def do_HEAD(self):
        self.send_response(200)
        self.end_headers()

# Starts the server on port 10000 for Render
Thread(target=lambda: HTTPServer(('0.0.0.0', 10000), MyHandler).serve_forever(), daemon=True).start()

# --- BOT CONFIGURATION ---
intents = discord.Intents.default()
intents.message_content = True
intents.members = True  # Important for auto-roles & welcome messages

bot = commands.Bot(command_prefix='!', intents=intents)

# --- BUTTONS FOR ROLE ASSIGNMENT (Persistent via timeout=None) ---
class RoleView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    # Button 1: Video News (Red)
    @discord.ui.button(label="Video News", style=discord.ButtonStyle.red, custom_id="role_btn_video")
    async def video_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        VIDEO_ROLE_ID = 1557069406788649061  
        role = interaction.guild.get_role(VIDEO_ROLE_ID)
        if not role:
            return await interaction.response.send_message("Error: Role was not found on this server.", ephemeral=True)
            
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"The **{role.name}** role has been removed.", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"You have been given the **{role.name}** role!", ephemeral=True)

    # Button 2: Market News (Blue)
    @discord.ui.button(label="Market News", style=discord.ButtonStyle.blurple, custom_id="role_btn_market")
    async def market_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        MARKET_ROLE_ID = 1557069290815885382  
        role = interaction.guild.get_role(MARKET_ROLE_ID)
        if not role:
            return await interaction.response.send_message("Error: Role was not found on this server.", ephemeral=True)
            
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"The **{role.name}** role has been removed.", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"You have been given the **{role.name}** role!", ephemeral=True)

    # Button 3: Live Trade (Green)
    @discord.ui.button(label="Live Trade", style=discord.ButtonStyle.green, custom_id="role_btn_livetrade")
    async def livetrade_button(self, interaction: discord.Interaction, button: discord.ui.Button):
        LIVETRADE_ROLE_ID = 1574016459355721729
        role = interaction.guild.get_role(LIVETRADE_ROLE_ID)
        if not role:
            return await interaction.response.send_message("Error: Role was not found on this server.", ephemeral=True)
            
        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            await interaction.response.send_message(f"The **{role.name}** role has been removed.", ephemeral=True)
        else:
            await interaction.user.add_roles(role)
            await interaction.response.send_message(f"You have been given the **{role.name}** role!", ephemeral=True)

@bot.event
async def on_ready():
    bot.add_view(RoleView()) 
    print(f'Successfully logged in as {bot.user.name}!')
    print('The bot is ONLINE and now assigning roles and sending welcomes!')

@bot.event
async def on_member_join(member):
    # --- 1. AUTOMATIC ROLE ASSIGNMENT ON JOIN ---
    AUTO_ROLE_ID = 1553811748430155776  
    role = member.guild.get_role(AUTO_ROLE_ID)
    if role:
        try:
            await member.add_roles(role)
            print(f"Automatically assigned role {role.name} to {member.name}.")
        except discord.Forbidden:
            print("Error: The bot's role is not high enough in the server settings!")
    else:
        print("Error: The automatic welcome role ID was not found.")

    # --- 2. WELCOME MESSAGE ---
    welcome_text = (
        f"Welcome {member.mention} to Portfolio Growth\n\n"
        f"Check out <#1553797862385651872> to level up!\n\n"
        f"Disclaimer: This is not financial advice\n"
        f"🚫 Please be aware of scammers!"
    )

    channel = bot.get_channel(1535388628707184760)
    if channel:
        await channel.send(welcome_text)
        print(f"Successfully sent welcome message for {member.name}.")

# --- ADMIN COMMAND TO SET UP ROLE BUTTONS ---
@bot.command()
@commands.has_permissions(administrator=True)
async def setup_ping_roles(ctx):
    description = (
        "If you'd like to stay up to date on all things trading from my YouTube uploads "
        "to market news, make sure to add your roles.\n\n"
        "**React to this message to get your roles!**"
    )
    embed = discord.Embed(description=description, color=discord.Color.from_rgb(47, 49, 54))
    
    await ctx.send(embed=embed, view=RoleView())
    await ctx.message.delete()

# --- SMALL TEST COMMAND ---
@bot.command()
async def hello(ctx):
    await ctx.send(f'Hello {ctx.author.name}! I am working properly!')

# --- START THE BOT ---
token = os.environ.get("DISCORD_TOKEN") or os.environ.get("TOKEN")
bot.run(token)
