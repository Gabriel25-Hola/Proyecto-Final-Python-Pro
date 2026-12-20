import discord
from google import genai
from dotenv import load_dotenv
import os
from discord.ext import commands

load_dotenv()

TOKEN = os.getenv("TOKEN")
gemeni = os.getenv("gemini")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')


@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')


@bot.command()
async def heh(ctx, count_heh=5):
    await ctx.send("he" * count_heh)


@bot.command()
async def QuienEres(ctx):
    await ctx.send("""Soy un humano super inteligente que no durme y
    sabe todo. PUES QUE MAS SOY UN BOT!!!""")


@bot.command()
async def suma(ctx, num1: float, num2: float):
    result = num1 + num2
    await ctx.send(f"El resultado de la suma de {num1} y {num2} es:{result}")


@bot.command()
async def resta(ctx, num1: float, num2: float):
    result = num1 - num2
    await ctx.send(f"El resultado de la resta de {num1} y {num2} es:{result}")


@bot.command()
async def multi(ctx, num1: float, num2: float):
    result = num1 * num2
    await ctx.send(f"""El resultado de la multiplicacion
    de {num1} y {num2} es:{result}""")


@bot.command()
async def division(ctx, num1: float, num2: float):
    if num2 == 0:
        print("""No podemos dividir por cero la division,
        por favor elejir otro numero......""")
    else:
        resultado = num1 / num2
        await ctx.send(f"""El resultado de la division
    de {num1} y {num2} es: {resultado}""")


@bot.command(aliases=["?"])
async def ia(ctx, *, pregunta):
    client = genai.Client(api_key=gemeni)

    interaction = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=pregunta
    )

    respuesta = interaction.output_text
    for i in range(0, len(respuesta), 2000):
        await ctx.send(respuesta[i:i + 2000])


bot.run(TOKEN)
