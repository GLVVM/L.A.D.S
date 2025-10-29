# LADS bot for Pycord 2.6+
import discord
import asyncio
import os

# ----------------- CONFIG -----------------


bot.run(os.environ["TOKEN"])
                   
ALLOWED_CHANNEL = 1427681992794964079       
GUILD_ID = 1306683302740103228               
EMBED_COLOR = 0x8B0000                       

intents = discord.Intents.default()
intents.messages = True
intents.message_content = True

bot = discord.Bot(intents=intents)

# ----------------- TEMPLATE DATA -----------------
template_data = {
    "Patris Apocalypsi": {
        "LR": {
            "permhat": "iqnvg 255 255 255,89985831397392,91416737994515,88767255243883,136915759462771,94117150033602,103647562768082,70619313746315,16658716122,18852181411,18818511056,18803205025,135568839951427,99852547995142,18960174364,131884431864563,12579460685",
            "permshirt": "15182204979 15084408387",
            "startergear": {"S-64": "BR-762,Honey Badger,Pistol,radio,l0,med 20",
                            "S-47": "ACR,PDW-28,Radio,l0",
                            "S-45": "BR-762,Pistol,radio,l0",
                            "Noctum": "AK-47,PDW-9,Golden Hawk,radio,l0"},
            "permmaxhealth": {"S-64": 125, "S-47": 135, "S-45": 120, "Noctum": 160},
            "permrtag": {"S-64": "CotSK | Children of The Scarlet King | {rank} | Patris Apocalypsi | HGOI",
                         "S-47": "Children of The Scarlet King | {rank} | L0 Clearance | Patris Apocalypsi | Combative",
                         "S-45": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Patris Apocalypsi |:| HOSTILE",
                         "Noctum": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Patris Apocalypsi |:| HOSTILE |:| SC"}
        },
        "MR": {
            "permhat": "iqnvg 255 255 255,89985831397392,91416737994515,88767255243883,136915759462771,94117150033602,103647562768082,16658716122,18852181411,18818511056,18803205025,135568839951427,99852547995142,139013826946476,17332941249,131884431864563,12579460685",
            "permshirt": "15182204979 15084408387",
            "startergear": {"S-64": "AK-47,Honey Badger,Pistol,radio,l0,med 25",
                            "S-47": "ACR,PDW-28,Radio,l0",
                            "S-45": "BR-762,kriss,radio,l0",
                            "Noctum": "AK-47,Honey Badger,Golden Hawk,radio,l0"},
            "permmaxhealth": {"S-64": 150, "S-47": 150, "S-45": 150, "Noctum": 170},
            "permrtag": {"S-64": "CotSK | Children of The Scarlet King | {rank} | Patris Apocalypsi | HGOI",
                         "S-47": "Children of The Scarlet King | {rank} | L0 Clearance | Patris Apocalypsi | Combative",
                         "S-45": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Patris Apocalypsi |:| HOSTILE",
                         "Noctum": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Patris Apocalypsi |:| HOSTILE |:| SC"}
        },
        "HR": {
            "permhat": "iqnvg 255 255 255,89985831397392,91416737994515,88767255243883,136915759462771,94117150033602,103647562768082,16658716122,18852181411,18818511056,18803205025,135568839951427,99852547995142,131884431864563,12579460685,18813865708,85695503410351",
            "permshirt": "15182204979 15084408387",
            "startergear": {"S-64": "AK-47,Kriss,Pistol,radio,l0,med 30",
                            "S-47": "ACR,PDW-28,Radio,l0",
                            "S-45": "BR-762,kriss,radio,l0",
                            "Noctum": "AK-47,Kriss,Pistol,Radio,tracker,L0"},
            "permmaxhealth": {"S-64": 175, "S-47": 165, "S-45": 170, "Noctum": 180},
            "permrtag": {"S-64": "CotSK | Children of The Scarlet King | {rank} | Patris Apocalypsi | HGOI",
                         "S-47": "Children of The Scarlet King | {rank} | L0 Clearance | Patris Apocalypsi | Combative",
                         "S-45": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Patris Apocalypsi |:| HOSTILE",
                         "Noctum": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Patris Apocalypsi |:| HOSTILE |:| SC"}
        }
    },
    "Legio Purpurea": {
        "LR": {
            "permhat": "qnvg 255 80 80,17172715247,17330407522,5132892488,121371307161175,99852547995142,104766741375468,129773133501441,76556250471218,18803205025,130483281117160,18325759243,5812964061,12497817183",
            "permshirt": "171779973 9591318208",
            "startergear": {"S-64": "BR-762,Honey Badger,Pistol,radio,l0,med 20",
                            "S-47": "ACR,PDW-28,Radio,l0",
                            "S-45": "BR-762,Pistol,radio,l0",
                            "Noctum": "AK-47,PDW-9,Golden hawk,radio,l0"},
            "permmaxhealth": {"S-64": 125, "S-47": 150, "S-45": 120, "Noctum": 160},
            "permrtag": {"S-64": "CotSK | Children of The Scarlet King | {rank} | Legio Purpurea | HGOI",
                         "S-47": "Children of The Scarlet King | {rank} | L0 Clearance | Legio Purpurea | Combative",
                         "S-45": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Legio Purpurea |:| HOSTILE",
                         "Noctum": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Legio Purpurea |:| HOSTILE |:| SC"}
        },
        "MR": {
            "permhat": "qnvg 255 80 80,85553272966799,17172715247,17330407522,14985656011,12341809235,12383357842,104766741375468,128804758620376,99852547995142,12497817183,12497812780,7169963519",
            "permshirt": "171779973 9591318208",
            "startergear": {"S-64": "AK-47,Honey Badger,Pistol,radio,l0,med 25",
                            "S-47": "ACR,PDW-28,Radio,l0",
                            "S-45": "BR-762,kriss,radio,l0",
                            "Noctum": "AK-47,Honey Badger,Golden hawk,radio,l0"},
            "permmaxhealth": {"S-64": 150, "S-47": 150, "S-45": 150, "Noctum": 170},
            "permrtag": {"S-64": "CotSK | Children of The Scarlet King | {rank} | Legio Purpurea | HGOI",
                         "S-47": "Children of The Scarlet King | {rank} | L0 Clearance | Legio Purpurea | Combative",
                         "S-45": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Legio Purpurea |:| HOSTILE",
                         "Noctum": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Legio Purpurea |:| HOSTILE |:| SC"}
        },
        "HR": {
            "permhat": "qnvg 255 80 80,85553272966799,17172715247,17330407522,14985656011,12341809235,12383357842,104766741375468,128804758620376,99852547995142,12497817183,12497812780,7169963519",
            "permshirt": "171779973 9591318208",
            "startergear": {"S-64": "AK-47,Kriss,Pistol,radio,l0,med 30",
                            "S-47": "ACR,PDW-28,Radio,l0",
                            "S-45": "BR-762,kriss,radio,l0",
                            "Noctum": "AK-47,Kriss,Pistol,Radio,tracker,L0"},
            "permmaxhealth": {"S-64": 175, "S-47": 165, "S-45": 170, "Noctum": 180},
            "permrtag": {"S-64": "CotSK | Children of The Scarlet King | {rank} | Legio Purpurea | HGOI",
                         "S-47": "Children of The Scarlet King | {rank} | L0 Clearance | Legio Purpurea | Combative",
                         "S-45": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Legio Purpurea |:| HOSTILE",
                         "Noctum": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Legio Purpurea |:| HOSTILE |:| SC"}
        }
    },
    "Mysterious": {
        "LR": {
            "permhat": "80566257749597,121463777593786,10551321645",
            "permshirt": "6749248015 6749254648",
            "startergear": {"S-64": "SMG46,Pistol,tracker,radio,l0,med 20",
                            "S-47": "Kriss,Pistol,Radio,l0",
                            "S-45": "acr,Pistol,l0,radio,med",
                            "Noctum": "MP7,Radio,L0,tracker"},
            "permmaxhealth": {"S-64": 125, "S-47": 120, "S-45": 110, "Noctum": 150},
            "permrtag": {"S-64": "CotSK | Children of The Scarlet King | {rank} | HGOI | Mysterious",
                         "S-47": "Children of The Scarlet King | {rank} | L0 Clearance | Mysterious | Civilian",
                         "S-45": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Mysterious |:| HOSTILE",
                         "Noctum": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Mysterious |:| HOSTILE |:| BC"}
        },
        "MR": {
            "permhat": "15934286363,11490820432,14887072387,14887072387,10790271700,15936150319,120403333277927,14887070365,13538485987",
            "permshirt": "11584900627 11584901599",
            "startergear": {"S-64": "Kriss,Pistol,tracker,radio,l0,med 25",
                            "S-47": "Kriss,Pistol,Radio,l0",
                            "S-45": "acr,BR-762,l0,radio,med",
                            "Noctum": "MP7,Radio,L0,tracker"},
            "permmaxhealth": {"S-64": 150, "S-47": 130, "S-45": 130, "Noctum": 160},
            "permrtag": {"S-64": "CotSK | Children of The Scarlet King | {rank} | HGOI | Mysterious",
                         "S-47": "Children of The Scarlet King | {rank} | L0 Clearance | Mysterious | Civilian",
                         "S-45": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Mysterious |:| HOSTILE",
                         "Noctum": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Mysterious |:| HOSTILE |:| BC"}
        },
        "HR": {
            "permhat": "12850150835,95628971971378,13531980898,128268433297042,83661549362360,91010282089092,123088099681061,73311012302927,80566257749597",
            "permshirt": "6749248015 6749254648",
            "startergear": {"S-64": "BR-762,Pistol,tracker,radio,l0,med 30",
                            "S-47": "Kriss,Pistol,Radio,l0",
                            "S-45": "KV-12,PDW-28,l0,radio,med",
                            "Noctum": "AK-74U,Radio,L0,tracker"},
            "permmaxhealth": {"S-64": 175, "S-47": 135, "S-45": 150, "Noctum": 170},
            "permrtag": {"S-64": "CotSK | Children of The Scarlet King | {rank} | HGOI | Mysterious",
                         "S-47": "Children of The Scarlet King | {rank} | L0 Clearance | Mysterious | Civilian",
                         "S-45": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Mysterious |:| HOSTILE",
                         "Noctum": "CotSK |:| Children of The Scarlet King |:| {rank} |:| Mysterious |:| HOSTILE |:| BC"}
        }
    }
}

# ----------------- HELPERS -----------------
def normalize_division(raw: str) -> str:
    s = raw.lower().strip() if raw else ""
    if "patris" in s:
        return "Patris Apocalypsi"
    if "legio" in s or "purpurea" in s:
        return "Legio Purpurea"
    if "myster" in s:
        return "Mysterious"
    return ""

def extract_rank_prefix(rank: str) -> str:
    return rank.strip().upper().split("-")[0] if rank else ""

def build_template(user: str, codename: str, division: str, rank_full: str) -> str:
    rank = extract_rank_prefix(rank_full)
    if division not in template_data:
        raise KeyError(f"Unknown division: {division}")
    if rank not in template_data[division]:
        raise KeyError(f"Unknown rank '{rank}' for division {division}")
    data = template_data[division][rank]

    def fix_rtag(rtag: str) -> str:
        return rtag.replace("{rank}", rank_full)

    lines = []
    lines.append(f"permmorph {user} remove")
    lines.append(f"permcntag {user} 125 0 0")
    lines.append(f"permcrtag {user} 25 25 25")
    if data.get("permhat"):
        lines.append(f"permhat {user} {data['permhat']}")
    if data.get("permshirt"):
        lines.append(f"permshirt {user} {data['permshirt']}")
    lines.append("")

    def add_site(site_key: str, display_name: str):
        tag = data.get("permrtag", {}).get(site_key)
        gear = data.get("startergear", {}).get(site_key)
        health = data.get("permmaxhealth", {}).get(site_key)
        if not (tag or gear or health):
            return
        lines.append(display_name)
        lines.append(f"permntag {user} \"[{codename}]\"")
        if tag: lines.append(f"permrtag {user} {fix_rtag(tag)}")
        if gear: lines.append(f"startergear {user} {gear}")
        if health: lines.append(f"permmaxhealth {user} {health}")
        lines.append("")

    for site_key, display_name in [("S-64", "Site-64"), ("S-47", "S-47"), ("S-45", "Site-45"), ("Noctum", "Site Noctum")]:
        if site_key in data.get("startergear", {}):
            add_site(site_key, display_name)

    return "\n".join(lines).strip() + "\n"

async def ask_ephemeral_and_wait(interaction: discord.Interaction, question: str, timeout: int = 180):
    embed = discord.Embed(title="L.A.D.S. — Input Required", description=question, color=EMBED_COLOR)
    embed.set_footer(text="Type !cancel to abort. You have 3 minutes.")
    await interaction.followup.send(embed=embed, ephemeral=True)

    def check(m: discord.Message):
        return m.author == interaction.user and m.channel == interaction.channel

    try:
        msg = await bot.wait_for("message", check=check, timeout=timeout)
    except asyncio.TimeoutError:
        await interaction.followup.send(embed=discord.Embed(title="⏰ Timeout", description="You took too long. Setup cancelled.", color=EMBED_COLOR), ephemeral=True)
        return None

    if msg.content.strip().lower() == "!cancel":
        await interaction.followup.send(embed=discord.Embed(title="❌ Cancelled", description="Setup cancelled by user.", color=EMBED_COLOR), ephemeral=True)
        return None

    return msg.content.strip()

# ----------------- SLASH COMMAND -----------------
@bot.event
async def on_ready():
    try:
        await bot.tree.sync(guild=discord.Object(id=GUILD_ID))
    except Exception as e:
        print(f"Failed to sync slash commands: {e}")
    print(f"Bot ready as {bot.user}")

@bot.slash_command(name="lads", description="Interactive L.A.D.S. locker template generator", guild_ids=[GUILD_ID])
async def lads(interaction: discord.Interaction):
    if interaction.channel_id != ALLOWED_CHANNEL:
        await interaction.response.send_message("❌ This command must be used in the designated channel.", ephemeral=True)
        return

    await interaction.response.defer(ephemeral=True)

    codename = await ask_ephemeral_and_wait(interaction, "Step 1 — What is your **codename**?")
    if codename is None:
        return

    username = await ask_ephemeral_and_wait(interaction, "Step 2 — What is your **Roblox username**?")
    if username is None:
        return

    division_raw = await ask_ephemeral_and_wait(interaction, "Step 3 — What is your **division**? (Patris Apocalypsi / Legio Purpurea / Mysterious)")
    if division_raw is None:
        return
    division = normalize_division(division_raw)
    if division == "" or division not in template_data:
        valid = ", ".join(template_data.keys())
        await interaction.followup.send(embed=discord.Embed(title="❌ Invalid Division", description=f"Valid divisions: {valid}", color=EMBED_COLOR), ephemeral=True)
        return
    await interaction.followup.send(embed=discord.Embed(title="Division Selected", description=division, color=EMBED_COLOR), ephemeral=True)

    rank_full = await ask_ephemeral_and_wait(interaction, "Step 4 — What is your **rank**? (LR / MR / HR). You may include suffixes like HR-1; the prefix will be used.")
    if rank_full is None:
        return
    rank_prefix = extract_rank_prefix(rank_full)
    if rank_prefix not in ["LR", "MR", "HR"]:
        await interaction.followup.send(embed=discord.Embed(title="❌ Invalid Rank", description="Valid ranks: LR, MR, HR", color=EMBED_COLOR), ephemeral=True)
        return
    await interaction.followup.send(embed=discord.Embed(title="Rank Selected", description=rank_full, color=EMBED_COLOR), ephemeral=True)

    try:
        template_text = build_template(username, codename, division, rank_full)
    except Exception as e:
        await interaction.followup.send(embed=discord.Embed(title="❌ Template Error", description=f"Error: {e}", color=EMBED_COLOR), ephemeral=True)
        return

    summary = (f"**Codename:** {codename}\n"
               f"**Roblox username:** {username}\n"
               f"**Division:** {division}\n"
               f"**Rank:** {rank_full}\n\n"
               "Final template will now be posted in the channel for staff to copy.")
    await interaction.followup.send(embed=discord.Embed(title="L.A.D.S. — Setup Complete", description=summary, color=EMBED_COLOR), ephemeral=True)

    max_chunk = 1900
    channel = interaction.channel
    for i in range(0, len(template_text), max_chunk):
        await channel.send(f"```{template_text[i:i+max_chunk]}```")

# ----------------- RUN -----------------
if __name__ == "__main__":
    bot.run(os.environ["TOKEN"])
