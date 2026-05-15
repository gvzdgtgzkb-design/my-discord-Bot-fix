import discord
from discord.ext import commands

from settings import BOT_TOKEN
from admin_panel import AdminPanelView
from views import StoreView


class StoreBot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.members = True
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        self.add_view(AdminPanelView())
        self.add_view(StoreView())
        await self.load_extension("cogs.admin")
        await self.tree.sync()
        print("✅ Slash commands synced.")

    async def on_ready(self):
        print(f"✅ Logged in as {self.user} ({self.user.id})")
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name="the store | /panel",
            )
        )


bot = StoreBot()


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return
    await bot.process_commands(message)


if __name__ == "__main__":
    if not BOT_TOKEN:
        print("ERROR: BOT_TOKEN environment variable is not set.")
        exit(1)
    bot.run(BOT_TOKEN)
