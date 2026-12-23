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
  !tabla            - tabla de rangos por misiones
  !divisiones       - las 8 divisiones de la facción
  !verificar        - cómo verificar tu Roblox
  !rebirths         - cómo pedir ayuda para rebirths
  !tiktok           - TikTok oficial de la facción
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

GUILD_ID = 1575384857238835301
VOICE_CHANNEL_ID = 1585131011321368740  # 🎧・𝗦𝗮𝗹𝗮-𝗚𝗛𝗢𝗦𝗧
LOFI_STREAM = "http://ice1.somafm.com/groovesalad-128-mp3"
REMINDER_HOUR = 12  # 12:00 PM hora de CDMX

RECORDATORIOS = [
    "👻 ¡Hola! ¿Ya hiciste tus misiones diarias de War Tycoon? Hazlas y mándalas con captura a #retos-diarios para sumar puntos y subir de rango. ¡Cada misión cuenta! ⚔️",
    "⚔️ ¡Buenas! Recuerda hacer tus misiones diarias y reportarlas en #retos-diarios con tu captura. Así sumas puntos para tu rango en GOSTH FACCIÓN. 👻",
    "👻 ¡No se te olviden tus misiones de hoy! Hazlas, toma captura y súbelas a #retos-diarios. Entre más misiones, más rápido subes de rango. 🎯",
]

RANGOS_ROL = ["Leyenda", "General", "Captain", "Fighter Pilot", "Tank Operator", "Drone Pilot", "Officer", "Pilot", "Technician", "Engineer", "Soldier"]
DIVISIONES_ROL = ["Terrestre", "Aéreo", "Naval", "Artillería", "Recon", "Ghost", "Ingeniero", "Logística"]

async def misiones_reportadas(guild, member_id):
    canal = discord.utils.get(guild.text_channels, name="retos-diarios")
    if canal is None:
        return 0
    total = 0
    try:
        async for mensaje in canal.history(limit=2000):
            if mensaje.author.id == member_id and not mensaje.author.bot:
                total += 1
    except Exception as e:
        print(f"No pude revisar #retos-diarios: {e}")
    return total

async def consultar_text(member, guild):
    roles = [r.name for r in member.roles]
    rango_rol = next((k for k in RANGOS_ROL if any(k.lower() in r.lower() for r in roles)), None)
    division = next((k for k in DIVISIONES_ROL if any(k.lower() in r.lower() for r in roles)), None)
    verificado = any("verif" in r.lower() for r in roles)
    misiones = await misiones_reportadas(guild, member.id)
    puntos = points_for_missions(misiones)
    rango_puntos, siguiente = rank_for_points(puntos)
    lineas = [f"**Rango de {member.display_name}**"]
    lineas.append(f"🎖️ Rango por puntos: {rango_puntos} ({puntos} puntos, {misiones} misiones reportadas en #retos-diarios)")
    if siguiente:
        lineas.append(f"➡️ Siguiente rango: {siguiente}")
    lineas.append(f"🏷️ Rol de rango: {rango_rol}" if rango_rol else "🏷️ Rol de rango: sin rol asignado")
    lineas.append(f"🪖 División: {division}" if division else "🪖 División: sin división")
    lineas.append("✅ Verificado" if verificado else "❌ Sin verificar")
    lineas.append("El staff confirma los puntos con las capturas de #retos-diarios.")
    return "\n".join(lineas)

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
        "!codigos o /codigos - códigos gratis de camuflajes en War Tycoon\n"
        "!rebirth o /rebirth - qué necesitas para hacer un rebirth\n"
        "!economia o /economia - dinero GF de la facción\n"
        "!niveles o /niveles - cómo subes de nivel en el servidor\n"
        "!eventos o /eventos - sorteos y eventos de la facción\n"
        "!rol o /rol - cómo agarrar tus roles de división y armas\n"
        "!top o /top - tabla de líderes de la semana\n"
        "!musica o /musica - música en el servidor\n"
        "!misiones-diarias o /misiones-diarias - cómo hacer y reportar tus misiones diarias\n"
        "!armas o /armas - las armas más usadas y su daño\n"
        "!medallas o /medallas - cómo ganar medallas\n"
        "!tradeo o /tradeo - cómo tradear ítems sin que te estafen\n"
        "!guia o /guia - guía para los nuevos de la facción\n"
        "!trade <doy> vs <recibo> o /trade - te dice si un trade es bueno o no\n"
        "!top-precios o /top-precios - los 5 ítems que más valen\n"
        "!baratos o /baratos - los 5 ítems más baratos para empezar a tradear\n"
        "!recluta o /recluta - cómo invitar gente a la facción\n"
        "!canales o /canales - canales importantes del servidor\n"
        "!puntos o /puntos - cómo se ganan los puntos\n"
        "!recordatorio o /recordatorio - el recordatorio diario de misiones"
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

def codigos_text():
    return (
        "**Códigos gratis de War Tycoon**\n"
        "Cámbialos en el juego para ganar camuflajes gratis:\n"
        "• Magmaflow: `Wiki200K`\n"
        "• Verdant: `Boom`\n"
        "• Mystic: `Mega`\n"
        "• Sapphire: `BlueTweet`\n"
        "• Neon Nightfall: `ONEBILLION`\n"
        "• SocksBlox: `Socks`\n"
        "Si un código ya no sirve, es porque caducó en el juego."
    )

def rebirth_text():
    return (
        "**Rebirth en War Tycoon**\n"
        "Para hacer un rebirth necesitas comprar TODOS los objetos base de tu base y pagar **$500,000** en dinero del juego.\n"
        "El rebirth reinicia tu base y tu dinero, pero NO pierdes tus gamepasses ni tu progreso de War Operation.\n"
        "Consejo: primero compra los extractores de petróleo (6 Large y luego 6 Mega) y no gastes en muros ni segundo piso antes de tiempo.\n"
        "Si necesitas ayuda para subir, pide en #rebirths."
    )

def economia_text():
    return (
        "**Dinero GF de la facción**\n"
        "La moneda de la facción es el **GF**.\n"
        "• Al entrar te dan 100 GF\n"
        "• Escribe `/work` para trabajar (1 hora de espera, te paga 20-250 GF)\n"
        "• Escribiendo en el servidor también ganas 5-15 GF por mensaje\n"
        "Tu saldo lo ves con `/balance`."
    )

def niveles_text():
    return (
        "**Niveles del servidor**\n"
        "Subes de nivel escribiendo en el servidor: cada mensaje te da entre 15 y 40 XP.\n"
        "Cuando subes de nivel, el bot lo avisa en #niveles.\n"
        "No hay XP por estar en voz."
    )

def eventos_text():
    return (
        "**Sorteos y eventos**\n"
        "Hay sorteo cada **5 niveles de la facción**, de pases o Robux.\n"
        "Los sorteos se anuncian en #eventos-y-sorteos.\n"
        "Si ganas un sorteo, abre un ticket en #tickets con el botón de sorteo para reclamar tu premio."
    )

def rol_text():
    return (
        "**Cómo agarrar tus roles**\n"
        "• Tu división (Terrestre, Aéreo, Naval, Artillería, Recon, Ghost, Ingeniero, Logística): reacciona en #elige-tu-división.\n"
        "• Tu arma favorita: reacciona en #selección-de-roles.\n"
        "• Tu rango por puntos se te da con tus misiones: repórtalas en #retos-diarios y el staff te lo pone.\n"
        "Los roles se quitan solos si quitas tu reacción."
    )

def top_text():
    return (
        "**Tabla de líderes de la semana**\n"
        "La tabla semanal está en #tabla-semanal: se reinicia cada lunes y solo cuentan las misiones que reportes en #retos-diarios.\n"
        "Los puntos de la semana NO borran tus puntos totales de rango."
    )

def musica_text():
    return (
        "**Música en el servidor** 🎵\n"
        "La música la pone Jockie Music (1), el bot de música de la facción.\n"
        "Métete a un canal de voz y usa: m!play <canción> para poner música, "
        "m!queue para ver la cola, m!skip para saltar y m!stop para pararlo.\n"
        "Ejemplo: m!play Never Gonna Give You Up"
    )

def recordatorio_text():
    return (
        "**Recordatorio diario de misiones**\n"
        "Todos los días GHOST Bot te manda un mensaje privado cada 30 minutos, de 12:00 PM a 10:00 PM (hora de CDMX), "
        "recordándote hacer tus misiones diarias y reportarlas con captura en #retos-diarios.\n"
        "En cuanto subas tu captura a #retos-diarios, el bot deja de mandarte mensajes ese día.\n"
        "Si no quieres recibirlo, cierra tus mensajes privados del servidor en tus ajustes de privacidad."
    )

def misiones_diarias_text():
    return (
        "**Misiones diarias — GOSTH FACCIÓN**\n"
        "1. Haz tus misiones diarias en War Tycoon.\n"
        "2. Toma captura de cada misión completada.\n"
        "3. Súbela a #retos-diarios y el staff te suma los puntos.\n"
        "Cada 3 misiones = 1 punto, cada bloque de 10 misiones vale 5 puntos.\n"
        "La tabla semanal se reinicia cada lunes: solo cuentan las misiones de esa semana.\n"
        "Si no te acuerdas, el bot te lo recuerda todos los días a las 12:00 PM por mensaje privado."
    )

def armas_text():
    return (
        "**Armas más usadas en War Tycoon**\n"
        "• M1 Garand: 414 de daño\n"
        "• Desert Eagle: 416 de daño\n"
        "• Saiga-12k: 344 de daño\n"
        "• KRISS Vector: 332 de daño\n"
        "• FN-F2000S: 327 de daño\n"
        "• FAL Heavy: 325 de daño\n"
        "• VSS Vintorez: 324 de daño\n"
        "• Barrett M82: 130 de daño\n"
        "Elige tu arma favorita reaccionando en #selección-de-roles."
    )

def medallas_text():
    return (
        "**Cómo ganar medallas en War Tycoon**\n"
        "• Completa los retos diarios del juego\n"
        "• Gira la ruleta diaria (Daily Spin)\n"
        "• Vende skins en el Trading Hub (el puesto cobra 10% de comisión)\n"
        "Las medallas sirven para tradear skins, camuflajes y limiteds.\n"
        "Antes de cerrar un trade, verifica el valor con /precio."
    )

def tradeo_text():
    return (
        "**Cómo tradear sin que te estafen**\n"
        "• Solo se pueden tradear skins, camuflajes y limiteds con valor en WTTD.\n"
        "• Necesitas mínimo 1 rebirth y mínimo 1 skin en el trade.\n"
        "• Los trades se hacen en el Trading Hub del juego.\n"
        "• Verifica el valor de cada ítem con /precio antes de aceptar.\n"
        "• No se tradean pases, armas o vehículos base, accesorios ni cuentas.\n"
        "• Si alguien te quiere estafar, repórtalo en #tickets."
    )

def guia_text():
    return (
        "**Guía para nuevos — GOSTH FACCIÓN**\n"
        "1. Verifica tu Roblox con /verify en #verifica-tu-roblox.\n"
        "2. Elige tu división en #elige-tu-división.\n"
        "3. Elige tu arma favorita en #selección-de-roles.\n"
        "4. Haz tus misiones diarias y repórtalas con captura en #retos-diarios para subir de rango.\n"
        "5. Consulta tu rango con /rango y los precios con /precio.\n"
        "¿Dudas? Abre un ticket en #tickets. ¡Bienvenido a la facción! 👻"
    )

def buscar_precio(item: str):
    """Devuelve (nombre, medallas, tipo) si el ítem se encuentra sin duda, si no None."""
    key = item.lower().strip()
    if key in PRICES:
        p, tipo = PRICES[key]
        return (key, p, tipo)
    matches = [(n, v) for n, v in PRICES.items() if key in n]
    if len(matches) == 1:
        n, (p, tipo) = matches[0]
        return (n, p, tipo)
    # Si el nombre termina con lo que escribió (ej. "jungle" -> "camo jungle",
    # no "camo jungle fang"), ese es el ítem que quiere.
    ends = [(n, v) for n, v in matches if n.endswith(key)]
    if len(ends) == 1:
        n, (p, tipo) = ends[0]
        return (n, p, tipo)
    return None

def trade_text(doy: str, recibo: str):
    a = buscar_precio(doy)
    b = buscar_precio(recibo)
    if a is None:
        return f"No encontré **{doy.strip()}** en los ítems tradeables. Escribe el nombre completo, por ejemplo `!trade jungle vs navy`."
    if b is None:
        return f"No encontré **{recibo.strip()}** en los ítems tradeables. Escribe el nombre completo, por ejemplo `!trade jungle vs navy`."
    na, pa, ta = a
    nb, pb, tb = b
    diff = pb - pa
    base = (
        f"**Trade: {na.title()} ({ta}) por {nb.title()} ({tb})**\n"
        f"Tú das: **{pa:,} medallas**\n"
        f"Tú recibes: **{pb:,} medallas**\n"
    )
    if diff > 0:
        return base + f"✅ **¡Buen trade! Ganas {diff:,} medallas.**"
    elif diff == 0:
        return base + "⚖️ **Trade justo, vale exactamente lo mismo.**"
    else:
        return base + f"❌ **¡Mal trade! Pierdes {-diff:,} medallas, no lo aceptes.**"

def top_precios_text():
    top = sorted(PRICES.items(), key=lambda kv: kv[1][0], reverse=True)[:5]
    lines = ["**Los 5 ítems que más valen**"]
    for n, (p, tipo) in top:
        lines.append(f"• **{n.title()}** ({tipo}): {p:,} medallas")
    lines.append("Verifica el valor el día del trade en https://wttd.trade")
    return "\n".join(lines)

def baratos_text():
    low = sorted(PRICES.items(), key=lambda kv: kv[1][0])[:5]
    lines = ["**Los 5 ítems más baratos para empezar a tradear**"]
    for n, (p, tipo) in low:
        lines.append(f"• **{n.title()}** ({tipo}): {p:,} medallas")
    lines.append("Son baratos, pero sirven para empezar y juntar medallas poco a poco.")
    return "\n".join(lines)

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
    # Siempre el enlace permanente de la facción, el mismo para todos.
    return f"Únete a **GOSTH FACCIÓN** en War Tycoon:\n{INVITE}"

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

# La VM sale a internet por un proxy con autenticación; sin él Discord no conecta.
import datetime
import random
from zoneinfo import ZoneInfo
from discord.ext import tasks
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

async def quienes_reportaron_hoy(guild):
    canal = discord.utils.get(guild.text_channels, name="retos-diarios")
    if canal is None:
        return set()
    ahora = datetime.datetime.now(ZoneInfo("America/Mexico_City"))
    inicio_dia = ahora.replace(hour=0, minute=0, second=0, microsecond=0)
    reportaron = set()
    try:
        async for mensaje in canal.history(limit=300, after=inicio_dia):
            if not mensaje.author.bot:
                reportaron.add(mensaje.author.id)
    except Exception as e:
        print(f"No pude revisar #retos-diarios: {e}")
    return reportaron

@tasks.loop(minutes=30)
async def recordatorio_diario():
    ahora = datetime.datetime.now(ZoneInfo("America/Mexico_City"))
    if ahora.hour < 12 or ahora.hour >= 22:
        return
    guild = bot.get_guild(GUILD_ID)
    if guild is None:
        print("Recordatorio: no encontré el servidor.")
        return
    reportaron = await quienes_reportaron_hoy(guild)
    msg = random.choice(RECORDATORIOS)
    enviados = 0
    fallidos = 0
    ya_hicieron = 0
    for member in guild.members:
        if member.bot:
            continue
        if member.id in reportaron:
            ya_hicieron += 1
            continue
        try:
            await member.send(msg)
            enviados += 1
        except discord.Forbidden:
            fallidos += 1
        except Exception:
            fallidos += 1
    print(f"Recordatorio insistente {ahora:%H:%M}: {enviados} enviados, {ya_hicieron} ya hicieron sus misiones, {fallidos} sin DM.")

@recordatorio_diario.before_loop
async def _esperar_bot():
    await bot.wait_until_ready()

@tasks.loop(seconds=20)
async def voz_permanente():
    guild = bot.get_guild(GUILD_ID)
    if guild is None:
        return
    canal = guild.get_channel(VOICE_CHANNEL_ID)
    if canal is None:
        print("Voz: no encontré 🎧・𝗦𝗮𝗹𝗮-𝗚𝗛𝗢𝗦𝗧.")
        return
    vc = guild.voice_client
    try:
        if vc is not None and vc.is_connected() and vc.channel is not None and vc.channel.id == VOICE_CHANNEL_ID:
            pass
        elif vc is not None and vc.is_connected():
            await vc.move_to(canal)
            print("Voz: GHOST Bot movido a 🎧・𝗦𝗮𝗹𝗮-𝗚𝗛𝗢𝗦𝗧.")
        else:
            if vc is not None:
                await vc.disconnect(force=True)
            await canal.connect(self_mute=False, self_deaf=False)
            print("Voz: GHOST Bot conectado a 🎧・𝗦𝗮𝗹𝗮-𝗚𝗛𝗢𝗦𝗧.")
    except Exception as e:
        print(f"Voz: no pude conectar a Sala-GHOST: {e!r}")
        return
    vc = guild.voice_client
    if vc is not None and vc.is_connected() and not vc.is_playing() and not vc.is_paused():
        try:
            if not discord.opus.is_loaded():
                for ruta in ("libopus.so.0", "/usr/lib/x86_64-linux-gnu/libopus.so.0", "opus"):
                    try:
                        discord.opus.load_opus(ruta)
                        break
                    except Exception:
                        continue
                print(f"Voz: opus cargado = {discord.opus.is_loaded()}")
            fuente = discord.FFmpegOpusAudio(
                LOFI_STREAM,
                before_options="-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5",
                options="-vn -b:a 96k",
            )
            vc.play(fuente, after=lambda err: print(f"Voz: música terminó: {err!r}"))
            print("Voz: música lofi sonando en 🎧・𝗦𝗮𝗹𝗮-𝗚𝗛𝗢𝗦𝗧.")
        except Exception as e:
            print(f"Voz: no pude poner música: {e!r}")

@voz_permanente.before_loop
async def _esperar_bot_voz():
    await bot.wait_until_ready()

@bot.event
async def on_ready():
    print(f"GHOST Bot prendido como {bot.user} en GOSTH FACCIÓN")
    try:
        synced = await bot.tree.sync()
        print(f"Comandos / sincronizados: {len(synced)}")
    except Exception as e:
        print(f"No se pudieron sincronizar los comandos /: {e}")
    if not recordatorio_diario.is_running():
        recordatorio_diario.start()
        print("Recordatorio insistente activado: cada 30 min de 12:00 PM a 10:00 PM CDMX.")
    if not voz_permanente.is_running():
        voz_permanente.start()
        print("Voz permanente activada: 🎧・𝗦𝗮𝗹𝗮-𝗚𝗛𝗢𝗦𝗧.")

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

@bot.command(name="tiktok")
async def tiktok(ctx):
    await ctx.send(tiktok_text())

@bot.command(name="recluta")
async def recluta(ctx):
    await ctx.send(recluta_text())

@bot.command(name="canales")
async def canales(ctx):
    await ctx.send(canales_text())

@bot.command(name="puntos")
async def puntos(ctx):
    await ctx.send(puntos_text())

@bot.command(name="codigos")
async def codigos(ctx):
    await ctx.send(codigos_text())

@bot.command(name="rebirth")
async def rebirth(ctx):
    await ctx.send(rebirth_text())

@bot.command(name="economia")
async def economia(ctx):
    await ctx.send(economia_text())

@bot.command(name="niveles")
async def niveles(ctx):
    await ctx.send(niveles_text())

@bot.command(name="eventos")
async def eventos(ctx):
    await ctx.send(eventos_text())

@bot.command(name="rol")
async def rol(ctx):
    await ctx.send(rol_text())

@bot.command(name="top")
async def top(ctx):
    await ctx.send(top_text())

@bot.command(name="musica")
async def musica(ctx):
    await ctx.send(musica_text())

@bot.command(name="recordatorio")
async def recordatorio(ctx):
    await ctx.send(recordatorio_text())

@bot.command(name="misiones-diarias")
async def misiones_diarias(ctx):
    await ctx.send(misiones_diarias_text())

@bot.command(name="armas")
async def armas(ctx):
    await ctx.send(armas_text())

@bot.command(name="medallas")
async def medallas(ctx):
    await ctx.send(medallas_text())

@bot.command(name="tradeo")
async def tradeo(ctx):
    await ctx.send(tradeo_text())

@bot.command(name="guia")
async def guia(ctx):
    await ctx.send(guia_text())

@bot.command(name="trade")
async def trade(ctx, *, texto: str):
    partes = None
    for sep in (" vs ", " VS ", " Vs ", "|", ","):
        if sep in texto:
            partes = texto.split(sep, 1)
            break
    if not partes or len(partes) != 2 or not partes[0].strip() or not partes[1].strip():
        await ctx.send("Úsalo así: `!trade <lo que das> vs <lo que recibes>` — por ejemplo `!trade jungle vs navy`.")
        return
    await ctx.send(trade_text(partes[0], partes[1]))

@bot.command(name="top-precios")
async def top_precios(ctx):
    await ctx.send(top_precios_text())

@bot.command(name="baratos")
async def baratos(ctx):
    await ctx.send(baratos_text())

@bot.command(name="consultar")
async def consultar(ctx, member: discord.Member):
    if not ctx.author.guild_permissions.manage_messages:
        await ctx.send("Solo el staff puede consultar el rango de alguien.")
        return
    await ctx.send(await consultar_text(member, ctx.guild))

@bot.command(name="quien-falta")
async def quien_falta(ctx):
    if not ctx.author.guild_permissions.manage_messages:
        await ctx.send("Solo el staff puede ver quién falta.")
        return
    reportaron = await quienes_reportaron_hoy(ctx.guild)
    faltan = [m.display_name for m in ctx.guild.members if not m.bot and m.id not in reportaron]
    if not faltan:
        await ctx.send("¡Todos ya hicieron sus misiones de hoy! 👻")
    else:
        await ctx.send("**Faltan por hacer sus misiones de hoy:**\n" + "\n".join(f"• {n}" for n in faltan))

@bot.command(name="probar-recordatorio")
async def probar_recordatorio(ctx, member: discord.Member = None):
    target = member or ctx.author
    if target != ctx.author and not ctx.author.guild_permissions.manage_messages:
        await ctx.send("Solo el staff puede mandar el recordatorio de prueba a otra persona.")
        return
    try:
        await target.send(random.choice(RECORDATORIOS))
        await ctx.send(f"Listo, le mandé el recordatorio de prueba a {target.display_name} por mensaje privado.")
    except discord.Forbidden:
        await ctx.send(f"No le pude mandar el mensaje a {target.display_name}, tiene los mensajes privados cerrados.")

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

@bot.tree.command(name="tiktok", description="TikTok oficial de la facción")
async def slash_tiktok(interaction: discord.Interaction):
    await interaction.response.send_message(tiktok_text())

@bot.tree.command(name="recluta", description="Cómo invitar gente a la facción")
async def slash_recluta(interaction: discord.Interaction):
    await interaction.response.send_message(recluta_text())

@bot.tree.command(name="canales", description="Canales importantes del servidor")
async def slash_canales(interaction: discord.Interaction):
    await interaction.response.send_message(canales_text())

@bot.tree.command(name="puntos", description="Cómo se ganan los puntos")
async def slash_puntos(interaction: discord.Interaction):
    await interaction.response.send_message(puntos_text())

@bot.tree.command(name="codigos", description="Códigos gratis de camuflajes en War Tycoon")
async def slash_codigos(interaction: discord.Interaction):
    await interaction.response.send_message(codigos_text())

@bot.tree.command(name="rebirth", description="Qué necesitas para hacer un rebirth")
async def slash_rebirth(interaction: discord.Interaction):
    await interaction.response.send_message(rebirth_text())

@bot.tree.command(name="economia", description="Dinero GF de la facción")
async def slash_economia(interaction: discord.Interaction):
    await interaction.response.send_message(economia_text())

@bot.tree.command(name="niveles", description="Cómo subes de nivel en el servidor")
async def slash_niveles(interaction: discord.Interaction):
    await interaction.response.send_message(niveles_text())

@bot.tree.command(name="eventos", description="Sorteos y eventos de la facción")
async def slash_eventos(interaction: discord.Interaction):
    await interaction.response.send_message(eventos_text())

@bot.tree.command(name="rol", description="Cómo agarrar tus roles de división y armas")
async def slash_rol(interaction: discord.Interaction):
    await interaction.response.send_message(rol_text())

@bot.tree.command(name="top", description="Tabla de líderes de la semana")
async def slash_top(interaction: discord.Interaction):
    await interaction.response.send_message(top_text())

@bot.tree.command(name="musica", description="Música en el servidor")
async def slash_musica(interaction: discord.Interaction):
    await interaction.response.send_message(musica_text())

@bot.tree.command(name="recordatorio", description="El recordatorio diario de misiones")
async def slash_recordatorio(interaction: discord.Interaction):
    await interaction.response.send_message(recordatorio_text())

@bot.tree.command(name="misiones-diarias", description="Cómo hacer y reportar tus misiones diarias")
async def slash_misiones_diarias(interaction: discord.Interaction):
    await interaction.response.send_message(misiones_diarias_text())

@bot.tree.command(name="armas", description="Las armas más usadas y su daño")
async def slash_armas(interaction: discord.Interaction):
    await interaction.response.send_message(armas_text())

@bot.tree.command(name="medallas", description="Cómo ganar medallas")
async def slash_medallas(interaction: discord.Interaction):
    await interaction.response.send_message(medallas_text())

@bot.tree.command(name="tradeo", description="Cómo tradear ítems sin que te estafen")
async def slash_tradeo(interaction: discord.Interaction):
    await interaction.response.send_message(tradeo_text())

@bot.tree.command(name="guia", description="Guía para los nuevos de la facción")
async def slash_guia(interaction: discord.Interaction):
    await interaction.response.send_message(guia_text())

@bot.tree.command(name="trade", description="Te dice si un trade es bueno o no")
async def slash_trade(interaction: discord.Interaction, doy: str, recibo: str):
    await interaction.response.send_message(trade_text(doy, recibo))

@bot.tree.command(name="top-precios", description="Los 5 ítems que más valen")
async def slash_top_precios(interaction: discord.Interaction):
    await interaction.response.send_message(top_precios_text())

@bot.tree.command(name="baratos", description="Los 5 ítems más baratos para empezar a tradear")
async def slash_baratos(interaction: discord.Interaction):
    await interaction.response.send_message(baratos_text())

@bot.tree.command(name="consultar", description="Muestra el rango, división y verificación de un miembro (solo staff)")
async def slash_consultar(interaction: discord.Interaction, usuario: discord.Member):
    if not interaction.user.guild_permissions.manage_messages:
        await interaction.response.send_message("Solo el staff puede consultar el rango de alguien.", ephemeral=True)
        return
    await interaction.response.send_message(await consultar_text(usuario, interaction.guild))

@bot.tree.command(name="quien-falta", description="Muestra quién no ha reportado sus misiones de hoy en #retos-diarios")
async def slash_quien_falta(interaction: discord.Interaction):
    if not interaction.user.guild_permissions.manage_messages:
        await interaction.response.send_message("Solo el staff puede ver quién falta.", ephemeral=True)
        return
    reportaron = await quienes_reportaron_hoy(interaction.guild)
    faltan = [m.display_name for m in interaction.guild.members if not m.bot and m.id not in reportaron]
    if not faltan:
        await interaction.response.send_message("¡Todos ya hicieron sus misiones de hoy! 👻")
    else:
        await interaction.response.send_message("**Faltan por hacer sus misiones de hoy:**\n" + "\n".join(f"• {n}" for n in faltan))

@bot.tree.command(name="probar-recordatorio", description="Manda el recordatorio de misiones a alguien como prueba")
async def slash_probar_recordatorio(interaction: discord.Interaction, usuario: discord.Member = None):
    target = usuario or interaction.user
    if target != interaction.user and not interaction.user.guild_permissions.manage_messages:
        await interaction.response.send_message("Solo el staff puede mandar el recordatorio de prueba a otra persona.", ephemeral=True)
        return
    try:
        await target.send(random.choice(RECORDATORIOS))
        await interaction.response.send_message(f"Listo, le mandé el recordatorio de prueba a {target.display_name} por mensaje privado.")
    except discord.Forbidden:
        await interaction.response.send_message(f"No le pude mandar el mensaje a {target.display_name}, tiene los mensajes privados cerrados.")

if __name__ == "__main__":
    if not TOKEN:
        raise SystemExit("Falta DISCORD_TOKEN en el archivo .env")
    bot.run(TOKEN)
