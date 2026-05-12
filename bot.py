import discord
from discord import app_commands
from discord.ui import Button, View
import os

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)


class MyButtonView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(label="Get Script", style=discord.ButtonStyle.primary, emoji="📜")
    async def button_callback(self, interaction: discord.Interaction, button: Button):
        await interaction.response.send_message(
            'Execute This Script at CDID Jawa Timur Or DEJP Kyoto\n`loadstring(game:HttpGet("https://api.jnkie.com/api/v1/luascripts/public/3827972f31d8b464c7105d4a9ac8a7fa3cd6fc2b154f5dc30bad490d5d8c4dff/download"))()`',
            ephemeral=True
        )


@tree.command(name="bot", description="Show the bot with title, image and button")
async def bot_command(interaction: discord.Interaction):
    embed = discord.Embed(
        title="ChopperX Script Panel",
        description="Click the button below to see the ChopperX Script (Freemium/Premium)",
        color=0x7289da
    )
    embed.set_thumbnail(url="https://cdn.discordapp.com/attachments/1502884268936921209/1502889422893482105/WhatsApp_Image_2026-05-10_at_10.08.01.jpeg?ex=6a02abd8&is=6a015a58&hm=028326d3788ad23c52e5debcaae02c54495d31f01f4861e46147a14fa5ea2a61")
    embed.set_footer(text="Made with ❤️")

    view = MyButtonView()
    await interaction.response.send_message(embed=embed, view=view)


@client.event
async def on_ready():
    await tree.sync()
    print(f'✅ {client.user} is online!')


token = os.environ.get("DISCORD_BOT_TOKEN")
if not token:
    raise RuntimeError("DISCORD_BOT_TOKEN environment variable is not set")

client.run(token)
