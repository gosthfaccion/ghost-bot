"""
GHOST Bot - Bot propio de GOSTH FACCIÓN (War Tycoon)
Servidor: GOSTH FACCIÓN (ID 1575384857238835301)
Creado por Mosho para Josue (Josh / jose_lr.12)

Comandos (prefijo !):
  !ayuda            - lista de comandos
  !rango <puntos>   - tu rango según tus puntos
  !misiones <n>     - puntos y rango según tus misiones (Escala B)
  !invitacion       - enlace permanente del servidor
  !precio <item>    - valor en medallas de un ítem (227 tradeables)
  !valor <item>     - lo mismo que !precio
  !tabla            - tabla de rangos por misiones
  !divisiones       - las 8 divisiones de la facción
  !verificar        - cómo verificar tu Roblox
  !rebirths         - cómo pedir ayuda para rebirths
  !tiktok           - TikTok oficial de la facción
  !tienda           - servidor WAR TYCOON MARKET MX
  !recluta          - cómo reclutar / invitar gente
  !canales          - canales importantes del servidor

El token va solo como variable DISCORD_TOKEN en Railway, nunca en el código.
"""

import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

INVITE = "https://discord.gg/cuBSrJ52cz"
TIKTOK = "https://www.tiktok.com/@gosth.faccion"
MARKET = "https://discord.gg/c6qWMYHcne"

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

DIVISIONS = ["Terrestre", "Aéreo", "Naval", "Artillería", "Recon", "Ghost", "Ingeniero", "Logística"]

# Precios en medallas (WTTD, catálogo verificado de 227 tradeables, 30 nov 2026).
# Los valores cambian a diario: verificar en https://wttd.trade antes de cerrar un trade.
# Formato: "nombre en minúsculas": (medallas, "tipo")
PRICES = {
    'independence x': (22925, 'Vehículo limitado'),
    'mi-24 superhind': (20999, 'Vehículo limitado'),
    'f-117n seahawk': (16000, 'Vehículo limitado'),
    'bmd-4m': (15000, 'Vehículo limitado'),
    'ah-64 apache longbow': (13500, 'Vehículo limitado'),
    'tos-01 buratino': (10200, 'Vehículo limitado'),
    'f-47 prototype': (9700, 'Vehículo limitado'),
    'f-35i lightning ii': (9000, 'Vehículo limitado'),
    'su-47 berkut': (7600, 'Vehículo limitado'),
    'embt': (6000, 'Vehículo limitado'),
    'to-55': (5300, 'Vehículo limitado'),
    'f-35g lightning ii': (5000, 'Vehículo limitado'),
    'yf-23 black widow ii': (4000, 'Vehículo limitado'),
    'b-1r regional': (3400, 'Vehículo limitado'),
    'ekranoplan': (3400, 'Vehículo limitado'),
    'merkava mk3b': (3000, 'Vehículo limitado'),
    'rah-66 comanche hunter': (2800, 'Vehículo limitado'),
    'leopard 2a-rc': (2600, 'Vehículo limitado'),
    'e-100': (1500, 'Vehículo limitado'),
    'm2a2 bradley linebacker': (1300, 'Vehículo limitado'),
    'silent hawk': (1300, 'Vehículo limitado'),
    'm1a2 sep tusk ii': (825, 'Vehículo limitado'),
    't-72 moderna': (800, 'Vehículo limitado'),
    't-90m breakthrough': (800, 'Vehículo limitado'),
    'stryker c-uas': (780, 'Vehículo limitado'),
    'sherman calliope': (667, 'Vehículo limitado'),
    'ea-18 growler': (600, 'Vehículo limitado'),
    'boxer crv': (550, 'Vehículo limitado'),
    'eitan afv': (525, 'Vehículo limitado'),
    'bmpt terminator': (470, 'Vehículo limitado'),
    'ka-50 black shark': (455, 'Vehículo limitado'),
    'b-2 spirit': (450, 'Vehículo limitado'),
    'su-25 frogfoot': (420, 'Vehículo limitado'),
    'btr-80 kliver': (400, 'Vehículo limitado'),
    'lav-ad': (389, 'Vehículo limitado'),
    'bob semple': (180, 'Vehículo limitado'),
    'm35 gun truck': (120, 'Vehículo limitado'),
    'vcac mephisto': (60, 'Vehículo limitado'),
    'btr-80': (50, 'Vehículo limitado'),
    'sr-3 vikhr': (5000, 'Arma limitada'),
    'as-val': (1300, 'Arma limitada'),
    'snipex alligator': (1200, 'Arma limitada'),
    'tommy gun': (1100, 'Arma limitada'),
    'aa-12': (690, 'Arma limitada'),
    'fn-f2000s': (599, 'Arma limitada'),
    'awp': (310, 'Arma limitada'),
    'lil pump shotgun': (60, 'Arma limitada'),
    'saiga-12k': (20, 'Arma limitada'),
    'grenade launcher': (15, 'Arma limitada'),
    'ks-1': (9, 'Arma limitada'),
    'usp 45': (6, 'Arma limitada'),
    'ak-12': (5, 'Arma limitada'),
    'mp7': (2, 'Arma limitada'),
    'primer': (2000, 'Skin limitada'),
    'grinning jack': (1100, 'Skin limitada'),
    'hardened veteran': (1100, 'Skin limitada'),
    'diamond bite': (999, 'Skin limitada'),
    'f-35b aggressor': (899, 'Skin limitada'),
    'f-35a aggressor': (850, 'Skin limitada'),
    'a-10 warthog: black snake': (750, 'Skin limitada'),
    'apache desert camo': (260, 'Skin limitada'),
    'apache longbow desert camo': (250, 'Skin limitada'),
    'uh-60 black hawk: medevac': (189, 'Skin limitada'),
    'violet witch': (150, 'Skin limitada'),
    'graffiti drip': (100, 'Skin limitada'),
    'silver fang': (100, 'Skin limitada'),
    'esskeetit': (65, 'Skin limitada'),
    'camo antimatter': (1000, 'Camuflaje'),
    'camo supernova': (799, 'Camuflaje'),
    'camo nebula': (750, 'Camuflaje'),
    'camo cherry blossom': (470, 'Camuflaje'),
    'camo rainbow': (450, 'Camuflaje'),
    'camo firestorm': (389, 'Camuflaje'),
    'camo watermelon': (380, 'Camuflaje'),
    'camo hypnotic': (360, 'Camuflaje'),
    'camo lunar bloom': (360, 'Camuflaje'),
    'camo iridescent': (350, 'Camuflaje'),
    'camo coal': (349, 'Camuflaje'),
    'camo love': (333, 'Camuflaje'),
    'camo hearts': (332, 'Camuflaje'),
    'camo frostfire': (330, 'Camuflaje'),
    'camo cupid': (320, 'Camuflaje'),
    'camo diamond': (300, 'Camuflaje'),
    'camo gridlock': (300, 'Camuflaje'),
    'camo lava': (300, 'Camuflaje'),
    'camo opal': (300, 'Camuflaje'),
    'camo peppermint': (299, 'Camuflaje'),
    'camo snowflake': (280, 'Camuflaje'),
    'camo thunder': (273, 'Camuflaje'),
    'camo dawn': (259, 'Camuflaje'),
    'camo kawaii': (250, 'Camuflaje'),
    'camo snowman': (250, 'Camuflaje'),
    'camo water': (210, 'Camuflaje'),
    'camo ghost': (200, 'Camuflaje'),
    'camo ion': (200, 'Camuflaje'),
    'camo pumpkin': (200, 'Camuflaje'),
    'camo spider': (200, 'Camuflaje'),
    'camo starburst': (200, 'Camuflaje'),
    'camo bat': (197, 'Camuflaje'),
    'camo death': (190, 'Camuflaje'),
    'camo string lights': (189, 'Camuflaje'),
    'camo festive': (188, 'Camuflaje'),
    'camo spooky': (185, 'Camuflaje'),
    'camo neon viper': (180, 'Camuflaje'),
    'camo pulsewave': (180, 'Camuflaje'),
    'camo predator': (170, 'Camuflaje'),
    'camo sunflower': (170, 'Camuflaje'),
    'camo beach day': (150, 'Camuflaje'),
    'camo panther': (150, 'Camuflaje'),
    'camo mainframe': (140, 'Camuflaje'),
    'camo malachite': (140, 'Camuflaje'),
    'camo cornfed': (135, 'Camuflaje'),
    'camo harvest': (135, 'Camuflaje'),
    'camo easter egg': (130, 'Camuflaje'),
    'camo hydra': (130, 'Camuflaje'),
    'camo sand print': (130, 'Camuflaje'),
    'camo toxin': (129, 'Camuflaje'),
    'camo jelly bean': (120, 'Camuflaje'),
    'camo raptor': (120, 'Camuflaje'),
    'camo skulls': (120, 'Camuflaje'),
    'camo digital blizzard': (115, 'Camuflaje'),
    'camo celtic': (111, 'Camuflaje'),
    'camo feathers': (110, 'Camuflaje'),
    'camo rhomboid': (110, 'Camuflaje'),
    'camo turtle': (110, 'Camuflaje'),
    'camo gilded': (105, 'Camuflaje'),
    'camo moss': (102, 'Camuflaje'),
    'camo clover': (100, 'Camuflaje'),
    'camo flannel': (100, 'Camuflaje'),
    'camo flowers': (100, 'Camuflaje'),
    'camo glamorous': (100, 'Camuflaje'),
    'camo pulse': (100, 'Camuflaje'),
    'camo fireworks': (99, 'Camuflaje'),
    'camo forged': (99, 'Camuflaje'),
    'camo leafy': (90, 'Camuflaje'),
    'camo mosaic': (90, 'Camuflaje'),
    'camo zebra stripes': (83, 'Camuflaje'),
    'camo hieroglyphic': (80, 'Camuflaje'),
    'camo beast': (70, 'Camuflaje'),
    'camo patriotic': (67, 'Camuflaje'),
    'camo ice lake': (65, 'Camuflaje'),
    'camo america': (35, 'Camuflaje'),
    'camo gold rush': (32, 'Camuflaje'),
    'camo liberty': (31, 'Camuflaje'),
    'camo star spangled': (31, 'Camuflaje'),
    'camo star sticker': (30, 'Camuflaje'),
    'camo freedom': (28, 'Camuflaje'),
    'camo prism': (150, 'Camuflaje'),
    'camo moonstone': (90, 'Camuflaje'),
    'camo white gold': (89, 'Camuflaje'),
    'camo doppler': (71, 'Camuflaje'),
    'camo liquid gold': (70, 'Camuflaje'),
    'camo blue gem': (40, 'Camuflaje'),
    'camo inferno': (35, 'Camuflaje'),
    'camo phantom drift': (30, 'Camuflaje'),
    'camo black gold': (3, 'Camuflaje'),
    'camo dragon scale': (2, 'Camuflaje'),
    'camo shadow': (2, 'Camuflaje'),
    'camo gold ore': (20, 'Camuflaje'),
    'camo diamond ore': (18, 'Camuflaje'),
    'camo money': (15, 'Camuflaje'),
    'camo bio neon': (10, 'Camuflaje'),
    'camo gold cable': (10, 'Camuflaje'),
    'camo tiger vine': (10, 'Camuflaje'),
    'camo aqua flare': (5, 'Camuflaje'),
    'camo jungle': (5, 'Camuflaje'),
    'camo navy': (5, 'Camuflaje'),
    'camo web': (5, 'Camuflaje'),
    'camo nightscale': (5, 'Camuflaje'),
    'camo steel wave': (4, 'Camuflaje'),
    'camo binary': (3, 'Camuflaje'),
    'camo galaxy stars': (3, 'Camuflaje'),
    'camo carbon': (2, 'Camuflaje'),
    'camo damascus': (1, 'Camuflaje'),
    'camo night stalker': (5, 'Camuflaje'),
    'camo dune': (4, 'Camuflaje'),
    'camo ember': (4, 'Camuflaje'),
    'camo digital storm': (3, 'Camuflaje'),
    'camo fracture': (3, 'Camuflaje'),
    'camo geo forest': (3, 'Camuflaje'),
    'camo glacial': (3, 'Camuflaje'),
    'camo neptune': (3, 'Camuflaje'),
    'camo symbiote': (3, 'Camuflaje'),
    'camo terra web': (3, 'Camuflaje'),
    'camo tiger': (3, 'Camuflaje'),
    'camo urban digital': (3, 'Camuflaje'),
    'camo arctic': (2, 'Camuflaje'),
    'camo bloodline': (2, 'Camuflaje'),
    'camo circuit': (2, 'Camuflaje'),
    'camo cobalt laser grid': (2, 'Camuflaje'),
    'camo crimson laser grid': (2, 'Camuflaje'),
    'camo cyberblue': (2, 'Camuflaje'),
    'camo emerald laser grid': (2, 'Camuflaje'),
    'camo mariner': (2, 'Camuflaje'),
    'camo nightwave': (2, 'Camuflaje'),
    'camo oceanic': (2, 'Camuflaje'),
    'camo overgrowth': (2, 'Camuflaje'),
    'camo bronze': (1, 'Camuflaje'),
    'camo emerald': (1, 'Camuflaje'),
    'camo golden laser grid': (1, 'Camuflaje'),
    'camo grove': (1, 'Camuflaje'),
    'camo ruby': (1, 'Camuflaje'),
    'camo tan polymer': (4, 'Camuflaje'),
    'camo deep sea': (2, 'Camuflaje'),
    'camo desert': (2, 'Camuflaje'),
    'camo digital': (2, 'Camuflaje'),
    'camo forest': (2, 'Camuflaje'),
    'camo frostbite': (2, 'Camuflaje'),
    'camo jungle fang': (2, 'Camuflaje'),
    'camo multicam': (2, 'Camuflaje'),
    'camo ripple': (2, 'Camuflaje'),
    'camo savanna': (2, 'Camuflaje'),
    'camo serpent': (2, 'Camuflaje'),
    'camo shatter': (2, 'Camuflaje'),
    'camo stratos': (2, 'Camuflaje'),
    'camo timberline': (2, 'Camuflaje'),
    'camo ucp': (2, 'Camuflaje'),
    'camo viper': (2, 'Camuflaje'),
    'camo zebra frost': (2, 'Camuflaje'),
    'camo fabric': (1, 'Camuflaje'),
    'camo glisten': (1, 'Camuflaje'),
    'camo green polymer': (1, 'Camuflaje'),
    'camo labyrinth': (1, 'Camuflaje'),
    'camo polymer': (1, 'Camuflaje'),
    'camo storm cloud': (1, 'Camuflaje'),
    'camo verdant shard': (1, 'Camuflaje'),
    'camo wood': (1, 'Camuflaje'),}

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

# ---- Textos compartidos por comandos ! y / ----

def ayuda_text():
    return (
        "**GHOST Bot - GOSTH FACCIÓN**\n"
        "Usa los comandos con `!` o con `/`, como quieras:\n"
        "!rango <puntos> o /rango - tu rango según tus puntos\n"
        "!misiones <n> o /misiones - puntos y rango según tus misiones\n"
        "!precio <item> o /precio - valor en medallas de un ítem (227 tradeables)\n"
        "!tabla o /tabla - tabla de rangos por misiones\n"
        "!divisiones o /divisiones - las 8 divisiones de la facción\n"
        "!verificar o /verificar - cómo verificar tu Roblox\n"
        "!rebirths o /rebirths - cómo pedir ayuda para rebirths\n"
        "!invitacion o /invitacion - enlace para invitar a la facción\n"
        "!tiktok o /tiktok - TikTok oficial de la facción\n"
        "!tienda o /tienda - servidor WAR TYCOON MARKET MX\n"
        "!recluta o /recluta - cómo invitar gente a la facción\n"
        "!canales o /canales - canales importantes del servidor\n"
        "!puntos o /puntos - cómo se ganan los puntos\n"
        "!staff o /staff - quién es el staff"
    )

def rango_text(puntos: int):
    name, nxt = rank_for_points(puntos)
    msg = f"Con **{puntos} puntos** eres **{name}**."
    if nxt:
        msg += f" Te faltan puntos para **{nxt}**."
    else:
        msg += " ¡Ya eres Leyenda!"
    return msg

def misiones_text(n: int):
    p = points_for_missions(n)
    name, nxt = rank_for_points(p)
    return (
        f"Con **{n} misiones** tienes **{p} puntos** y eres **{name}**.\n"
        f"Para Leyenda (69 puntos) necesitas 142 misiones."
    )

def tabla_text():
    lines = ["**Tabla de rangos — GOSTH FACCIÓN (misiones necesarias)**"]
    for name in ["Soldier", "Engineer", "Technician", "Pilot", "Officer",
                 "Drone Pilot", "Tank Operator", "Fighter Pilot",
                 "Captain", "General", "Leyenda"]:
        pts = dict(RANKS)[name]
        lines.append(f"{name}: {MISSIONS[name]} misiones ({pts} puntos)")
    lines.append("Reporta tus misiones en #retos-diarios y el staff te suma los puntos.")
    return "\n".join(lines)

def divisiones_text():
    return (
        "**Divisiones de GOSTH FACCIÓN**\n" +
        "\n".join(f"• {d}" for d in DIVISIONS) +
        "\nElige la tuya en #elige-tu-división."
    )

def verificar_text():
    return (
        "**Cómo verificarte**\n"
        "1. Ve a #verifica-tu-roblox\n"
        "2. Escribe `/verify` y pon tu usuario de Roblox\n"
        "3. Sigue los pasos de Bloxlink y listo, se te desbloquea el servidor."
    )

def rebirths_text():
    return (
        "**Rebirths — GOSTH FACCIÓN**\n"
        "Pide ayuda en #rebirths con tu usuario de Roblox, tu rebirth actual "
        "y al que quieres llegar. Los líderes y miembros con más rebirths te ayudan.\n"
        "Sin costo, sin contraseñas, respetando los turnos."
    )

def tiktok_text():
    return f"El TikTok oficial de la facción es **@gosth.faccion**:\n{TIKTOK}"

def tienda_text():
    return (
        "Para comprar, vender o tradear ítems de War Tycoon está **WAR TYCOON MARKET MX**:\n"
        f"{MARKET}\nSolo se tradean skins/camuflajes y limiteds con valor en WTTD, por medallas."
    )

def recluta_text():
    return (
        "**Recluta para GOSTH FACCIÓN**\n"
        "Comparte este enlace con quien quiera entrar:\n"
        f"{INVITE}\n"
        "Todos entran como Recluta, sin rebirth mínimo. Al entrar deben verificar su Roblox con /verify."
    )

def canales_text():
    return (
        "**Canales importantes**\n"
        "#verifica-tu-roblox - verifica tu Roblox\n"
        "#tabla-de-rangos - rangos por puntos\n"
        "#retos-diarios - reporta tus misiones\n"
        "#rebirths - pide ayuda para rebirths\n"
        "#tiktok - videos nuevos de la facción\n"
        "#tickets - abre un ticket con el staff"
    )

def puntos_text():
    return (
        "**Cómo se ganan los puntos**\n"
        "Cada 3 misiones = 1 punto. Cada bloque de 10 misiones vale 5 puntos.\n"
        "Reporta tus misiones con captura en #retos-diarios y el staff te los suma.\n"
        "Los puntos se acumulan y no se pierden. Con 69 puntos eres Leyenda (142 misiones)."
    )

def staff_text():
    return (
        "**Staff de GOSTH FACCIÓN**\n"
        "Los moderadores te ayudan con dudas, reportes y misiones.\n"
        "Si necesitas al staff, abre un ticket en #tickets o escribe en #staff.\n"
        "Para postularte a moderador, espera la próxima convocatoria en #postulaciones."
    )

def precio_text(item: str):
    key = item.lower().strip()
    if key in PRICES:
        p, tipo = PRICES[key]
        return f"**{item.strip()}** ({tipo}): **{p:,} medallas**.\nValor WTTD, verificar el día del trade en https://wttd.trade"
    matches = [(n, v) for n, v in PRICES.items() if key in n]
    if len(matches) == 1:
        n, (p, tipo) = matches[0]
        return f"**{n.title()}** ({tipo}): **{p:,} medallas**.\nValor WTTD, verificar el día del trade en https://wttd.trade"
    elif 1 < len(matches) <= 5:
        lines = ["Encontré varias, ¿cuál es?"]
        for n, (p, tipo) in matches:
            lines.append(f"• **{n.title()}** ({tipo}): {p:,} medallas")
        return "\n".join(lines)
    elif len(matches) > 5:
        return f"Hay más de 5 ítems con '{item}'. Escribe el nombre más completo, por ejemplo `!precio jungle`."
    return (
        f"No encontré **{item}** en los 227 ítems tradeables. Revisa cómo se escribe "
        "o verifica en https://wttd.trade — solo skins/camuflajes y limiteds se pueden tradear."
    )

async def invitacion_text(channel):
    try:
        invite = await channel.create_invite(max_age=0, max_uses=0, unique=True)
        url = invite.url
    except Exception:
        url = INVITE
    return f"Únete a **GOSTH FACCIÓN** en War Tycoon:\n{url}"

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
    try:
        synced = await bot.tree.sync()
        print(f"Comandos / sincronizados: {len(synced)}")
    except Exception as e:
        print(f"No se pudieron sincronizar los comandos /: {e}")

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"Falta algo. Usa: `!{ctx.command} {ctx.command.signature}`")
    elif isinstance(error, commands.BadArgument):
        await ctx.send(f"Ese valor no es válido. Usa: `!{ctx.command} {ctx.command.signature}`")
    elif isinstance(error, commands.CommandNotFound):
        pass
    else:
        raise error

# ---- Comandos con ! (prefijo) ----

@bot.command(name="ayuda")
async def ayuda(ctx):
    await ctx.send(ayuda_text())

@bot.command(name="rango")
async def rango(ctx, puntos: int):
    await ctx.send(rango_text(puntos))

@bot.command(name="misiones")
async def misiones(ctx, n: int):
    await ctx.send(misiones_text(n))

@bot.command(name="tabla")
async def tabla(ctx):
    await ctx.send(tabla_text())

@bot.command(name="divisiones")
async def divisiones(ctx):
    await ctx.send(divisiones_text())

@bot.command(name="verificar")
async def verificar(ctx):
    await ctx.send(verificar_text())

@bot.command(name="rebirths")
async def rebirths(ctx):
    await ctx.send(rebirths_text())

@bot.command(name="invitacion")
async def invitacion(ctx):
    await ctx.send(await invitacion_text(ctx.channel))

@bot.command(name="precio")
async def precio(ctx, *, item: str):
    await ctx.send(precio_text(item))

@bot.command(name="valor")
async def valor(ctx, *, item: str):
    await ctx.send(precio_text(item))

@bot.command(name="tiktok")
async def tiktok(ctx):
    await ctx.send(tiktok_text())

@bot.command(name="tienda")
async def tienda(ctx):
    await ctx.send(tienda_text())

@bot.command(name="recluta")
async def recluta(ctx):
    await ctx.send(recluta_text())

@bot.command(name="canales")
async def canales(ctx):
    await ctx.send(canales_text())

@bot.command(name="puntos")
async def puntos(ctx):
    await ctx.send(puntos_text())

@bot.command(name="staff")
async def staff(ctx):
    await ctx.send(staff_text())

# ---- Comandos con / (diagonal) ----

@bot.tree.command(name="ayuda", description="Lista de comandos de GHOST Bot")
async def slash_ayuda(interaction: discord.Interaction):
    await interaction.response.send_message(ayuda_text())

@bot.tree.command(name="rango", description="Tu rango según tus puntos")
async def slash_rango(interaction: discord.Interaction, puntos: int):
    await interaction.response.send_message(rango_text(puntos))

@bot.tree.command(name="misiones", description="Puntos y rango según tus misiones")
async def slash_misiones(interaction: discord.Interaction, misiones: int):
    await interaction.response.send_message(misiones_text(misiones))

@bot.tree.command(name="tabla", description="Tabla de rangos por misiones")
async def slash_tabla(interaction: discord.Interaction):
    await interaction.response.send_message(tabla_text())

@bot.tree.command(name="divisiones", description="Las 8 divisiones de la facción")
async def slash_divisiones(interaction: discord.Interaction):
    await interaction.response.send_message(divisiones_text())

@bot.tree.command(name="verificar", description="Cómo verificar tu Roblox")
async def slash_verificar(interaction: discord.Interaction):
    await interaction.response.send_message(verificar_text())

@bot.tree.command(name="rebirths", description="Cómo pedir ayuda para rebirths")
async def slash_rebirths(interaction: discord.Interaction):
    await interaction.response.send_message(rebirths_text())

@bot.tree.command(name="invitacion", description="Enlace para invitar a la facción")
async def slash_invitacion(interaction: discord.Interaction):
    await interaction.response.send_message(await invitacion_text(interaction.channel))

@bot.tree.command(name="precio", description="Valor en medallas de un ítem")
async def slash_precio(interaction: discord.Interaction, item: str):
    await interaction.response.send_message(precio_text(item))

@bot.tree.command(name="valor", description="Valor en medallas de un ítem")
async def slash_valor(interaction: discord.Interaction, item: str):
    await interaction.response.send_message(precio_text(item))

@bot.tree.command(name="tiktok", description="TikTok oficial de la facción")
async def slash_tiktok(interaction: discord.Interaction):
    await interaction.response.send_message(tiktok_text())

@bot.tree.command(name="tienda", description="Servidor WAR TYCOON MARKET MX")
async def slash_tienda(interaction: discord.Interaction):
    await interaction.response.send_message(tienda_text())

@bot.tree.command(name="recluta", description="Cómo invitar gente a la facción")
async def slash_recluta(interaction: discord.Interaction):
    await interaction.response.send_message(recluta_text())

@bot.tree.command(name="canales", description="Canales importantes del servidor")
async def slash_canales(interaction: discord.Interaction):
    await interaction.response.send_message(canales_text())

@bot.tree.command(name="puntos", description="Cómo se ganan los puntos")
async def slash_puntos(interaction: discord.Interaction):
    await interaction.response.send_message(puntos_text())

@bot.tree.command(name="staff", description="Quién es el staff")
async def slash_staff(interaction: discord.Interaction):
    await interaction.response.send_message(staff_text())

if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("Falta DISCORD_TOKEN en el archivo .env")
    bot.run(TOKEN)
