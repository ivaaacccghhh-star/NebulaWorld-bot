import os
import discord
from discord import app_commands

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

COLOR = discord.Color.purple()

@client.event
async def on_ready():
    await tree.sync()
    print(f"NebulaWorld bot запущен: {client.user}")

@tree.command(name="help", description="Помощь")
async def help_cmd(interaction: discord.Interaction):
    embed = discord.Embed(
        title="🌌 NebulaWorld — Помощь",
        description=(
            "/help — помощь\n"
            "/question — задать вопрос\n"
            "/idea — предложить идею\n"
            "/suggestion — предложение\n"
            "/report — жалоба\n"
            "/rules — правила"
        ),
        color=COLOR
    )
    await interaction.response.send_message(embed=embed)

async def submit(interaction, title, text, channel_id):
    channel = client.get_channel(channel_id) if channel_id else None
    if channel is None:
        await interaction.response.send_message(
            "Канал не настроен. Обратитесь к администрации.",
            ephemeral=True
        )
        return

    embed = discord.Embed(title=title, description=text, color=COLOR)
    embed.add_field(name="Автор", value=interaction.user.mention)
    await channel.send(embed=embed)
    await interaction.response.send_message(
        "✅ Отправлено! Спасибо!",
        ephemeral=True
    )

@tree.command(name="question", description="Задать вопрос")
async def question(interaction: discord.Interaction, text: str):
    await submit(interaction, "❓ Новый вопрос", text,
                 int(os.getenv("QUESTION_CHANNEL_ID", "0")))

@tree.command(name="idea", description="Предложить идею")
async def idea(interaction: discord.Interaction, text: str):
    await submit(interaction, "💡 Новая идея", text,
                 int(os.getenv("IDEA_CHANNEL_ID", "0")))

@tree.command(name="suggestion", description="Предложение")
async def suggestion(interaction: discord.Interaction, text: str):
    await submit(interaction, "📨 Предложение", text,
                 int(os.getenv("SUGGESTION_CHANNEL_ID", "0")))

@tree.command(name="report", description="Жалоба администрации")
async def report(interaction: discord.Interaction, text: str):
    await submit(interaction, "🚨 Жалоба", text,
                 int(os.getenv("REPORT_CHANNEL_ID", "0")))

@tree.command(name="rules", description="Правила сервера NebulaWorld")
async def rules(interaction: discord.Interaction):
    pages = [
        discord.Embed(
            title="🌌 NEBULAWORLD — ПРАВИЛА СЕРВЕРА",
            color=discord.Color.purple(),
            description=(
                "📌 **1. СПАМ**\n"
                "1.1. Спам (6 и более сообщений) — мут на 1 час.\n\n"
                "💬 **2. НАРУШЕНИЯ В КАНАЛАХ**\n"
                "2.2. Три нарушения в день: сообщения в неподходящих каналах — мут на 1 час.\n\n"
                "👥 **3. ИГРОКИ / ПОЛЬЗОВАТЕЛИ**\n"
                "3. Попрошайничество — мут на 15 минут.\n"
                "3.1. Оскорбление родственников — мут на 1 час.\n"
                "3.2. Оскорбление администрации — мут на 1 час.\n"
                "3.3. Оскорбление игроков — мут на 1 час.\n"
                "3.4. Чрезмерное использование мата — мут на 1 час.\n\n"
                "❗ **ШУТОЧНЫЕ ОСКОРБЛЕНИЯ НЕ СЧИТАЮТСЯ НАРУШЕНИЕМ!**\n\n"
                "3.5. Подстрекательство к оскорблениям — мут на 1 день.\n"
                "3.6. Уклонение от наказаний — бан на 12 часов."
            )
        ),
        discord.Embed(
            title="🛡️ NEBULAWORLD — НАРУШЕНИЯ",
            color=discord.Color.purple(),
            description=(
                "**4. НАРУШЕНИЯ НА СЕРВЕРЕ**\n"
                "4.1. Оскорбление сервера Minecraft и Discord — мут на 1 день.\n"
                "4.2. Чрезмерное использование картинок, GIF и видео — мут на 10 минут.\n"
                "4.3. Некультурные GIF, стикеры и видео — мут на 1 час.\n"
                "4.4. Реклама читов — мут на 1 день.\n"
                "4.5. Реклама других серверов (IP) — бан на 15 дней.\n"
                "4.6. Игра с читами — бан по IP на 30 дней.\n"
                "4.7. Тим с читером — бан на 15 дней.\n"
                "4.7.1. Признание в читах — бан по IP на 15 дней.\n"
                "4.7.2. Отказ от проверки — бан на 10 дней.\n"
                "4.8. Дюперство — бан по IP на 15 дней.\n"
                "4.9. Тим с дюпером — бан на 10 дней.\n"
                "4.9.1. Окончание срока 15-дневного бана."
            )
        ),
        discord.Embed(
            title="🚫 NEBULAWORLD — МОДИФИКАЦИИ",
            color=discord.Color.purple(),
            description=(
                "**5. ЗАПРЕЩЁННЫЕ МОДИФИКАЦИИ**\n\n"
                "🗺️ Мини-карты запрещены.\n"
                "Наказание — бан на 1 день.\n\n"
                "🎥 FreeCam запрещён.\n"
                "Наказание — бан на 1 день.\n\n"
                "⚠️ **Соблюдайте правила NebulaWorld!**"
            )
        )
    ]

    for page in pages:
        page.set_footer(
            text="🌌 NebulaWorld • Соблюдай правила сервера"
        )

    await interaction.response.send_message(embeds=pages)

if not TOKEN:
    raise RuntimeError("Нет DISCORD_TOKEN!")

client.run(TOKEN)

