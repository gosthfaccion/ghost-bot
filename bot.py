"""
GHOST Bot - Bot propio de GOSTH FACCIÓN (War Tycoon)
Servidor: GOSTH FACCIÓN (ID 1575384857238835301)
Creado por Mosho para Josue (Josh / jose_lr.12)

Cómo usarlo:
1. Crea la aplicación en https://discord.com/developers/applications
   -> New Application -> nombre: GHOST Bot -> Bot -> Reset Token -> copia el token
   -> Privileged Gateway Intents: activa MESSAGE CONTENT INTENT y SERVER MEMBERS INTENT
   -> OAuth2 -> URL Generator -> scope bot + applications.commands
      permisos: Send Messages, Embed Links, Read Message History, Add Reactions,
      Manage Roles (solo si quieres que asigne rangos), Use Slash Commands
   -> Abre la URL generada e invita el bot a GOSTH FACCIÓN.
2. Pon el token en un archivo .env (nunca lo compartas ni lo subas a ningún lado):
   DISCORD_TOKEN=tu_token_aqui
3. Instala: pip install -U discord.py python-dotenv
4. Corre: python bot.py
   El bot tiene que estar prendido 24/7 para que funcione. Si se apaga tu
   computadora, el bot se apaga. Para 24/7 usa un host como Railway, Replit
   o un VPS. Este código no se hospeda solo.

Comandos (prefijo !):
  !ayuda            - lista de comandos
  !rango <puntos>   - tu rango según tus puntos
  !misiones <n>     - puntos y rango según tus misiones (Escala B)
  !reglas           - reglas del servidor
  !invitacion       - enlace permanente del servidor
  !precio <item>    - busca el valor en medallas en WTTD (lista básica incluida)
"""

import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

INVITE = "https://discord.gg/cuBSrJ52cz"

# Rangos por puntos (Escala B, igual que en #tabla-de-rangos)
RANKS = [
    ("Soldier", 0), ("Engineer", 1), ("Technician", 2), ("Pilot", 3),
    ("Officer", 4), ("Drone Pilot", 5), ("Tank Operator", 6),
    ("Fighter Pilot", 7), ("Captain", 10), ("General", 30), ("Leyenda", 69),
]

# Misiones necesarias por rango (tabla oficial del servidor)
MISSIONS = {
    "Soldier": 0, "Engineer": 3, "Technician": 6, "Pilot": 9, "Officer": 12,
    "Drone Pilot": 10, "Tank Operator": 13, "Fighter Pilot": 16,
    "Captain": 20, "General": 60, "Leyenda": 142,
}

# Valores en medallas (WTTD, verificar el día que se cierre un trade)
# Lista corta de ejemplo; el catálogo completo tiene 227 ítems.
PRICES = {
    "jungle": 5, "navy": 5, "jungle fang": 2, "desert": 3,
    "independence x": 22700, "mi24 superhind": 21000,
    "f-117n seahawk": 16000, "bmd-4m": 15000,
    "ah-64 apache longbow": 13500, "tos-01 buratino": 10200,
    "embt": 6000, "to-55": 5300, "sr-3 vikhr": 5000,
}

def rank_for_points(points: int):
    name = "Soldier"
    for r, p in RANKS:
        if points >= p:
            name = r
    nxt = next((r for r, p in RANKS if p > points), None)
    return name, nxt

def points_for_missions(m: int) -> int:
    # Escala B: 3 misiones = 1 punto, cada bloque de 10 vale 5 puntos
    return 5 * (m // 10) + ((m % 10) // 3)

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# La VM sale a internet por un proxy con autenticación; sin él Discord no conecta.
from urllib.parse import urlparse
_proxy = os.getenv("HTTPS_PROXY") or os.getenv("https_proxy")
_proxy_auth = None
if _proxy:
    _p = urlparse(_proxy)
    if _p.username:
        from aiohttp import BasicAuth
        _proxy_auth = BasicAuth(_p.username, _p.password or "")
        _proxy = f"{_p.scheme}://{_p.hostname}:{_p.port}"

bot = commands.Bot(command_prefix="!", intents=intents, proxy=_proxy, proxy_auth=_proxy_auth)

@bot.event
async def on_ready():
    print(f"GHOST Bot prendido como {bot.user} en GOSTH FACCIÓN")

@bot.command(name="ayuda")
async def ayuda(ctx):
    await ctx.send(
        "**GHOST Bot - GOSTH FACCIÓN**\n"
        "!rango <puntos> - tu rango según tus puntos\n"
        "!misiones <n> - puntos y rango según tus misiones\n"
        "!reglas - reglas del servidor\n"
        "!invitacion - enlace para invitar a la facción\n"
        "!precio <item> - valor en medallas de un ítem"
    )

@bot.command(name="rango")
async def rango(ctx, puntos: int):
    name, nxt = rank_for_points(puntos)
    msg = f"Con **{puntos} puntos** eres **{name}**."
    if nxt:
        msg += f" Te faltan puntos para **{nxt}**."
    else:
        msg += " ¡Ya eres Leyenda!"
    await ctx.send(msg)

@bot.command(name="misiones")
async def misiones(ctx, n: int):
    p = points_for_missions(n)
    name, nxt = rank_for_points(p)
    await ctx.send(
        f"Con **{n} misiones** tienes **{p} puntos** y eres **{name}**.\n"
        f"Para Leyenda (69 puntos) necesitas 142 misiones."
    )

@bot.command(name="reglas")
async def reglas(ctx):
    await ctx.send(
        "**Reglas de GOSTH FACCIÓN**\n"
        "Las reglas completas están en #reglas. "
        "Respeta a todos, no spam, no insultos, verifica tu Roblox con /verify."
    )

@bot.command(name="invitacion")
async def invitacion(ctx):
    await ctx.send(f"Únete a GOSTH FACCIÓN: {INVITE}")

@bot.command(name="precio")
async def precio(ctx, *, item: str):
    key = item.lower().strip()
    if key in PRICES:
        await ctx.send(f"**{item}**: {PRICES[key]} medallas (valor WTTD, verificar el día del trade).")
    else:
        await ctx.send(
            f"No tengo el precio de **{item}** en mi lista corta. "
            "Revisa el valor en https://wttd.trade antes de cerrar el trade."
        )

if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("Falta DISCORD_TOKEN en el archivo .env")
    bot.run(TOKEN)
