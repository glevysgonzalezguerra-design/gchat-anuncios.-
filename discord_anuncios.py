import json, os, re, urllib.request

url = "https://discord.com/api/v10/channels/%s/messages?limit=50" % os.environ["CANAL_ID"].strip()
req = urllib.request.Request(url, headers={
    "Authorization": "Bot " + os.environ["DISCORD_TOKEN"].strip(),
    "User-Agent": "DiscordBot (https://github.com, 1.0)",
})
with urllib.request.urlopen(req, timeout=30) as r:
    mensajes = json.load(r)

anuncios = []
for m in reversed(mensajes):  # del más viejo al más nuevo
    partes = [m.get("content", "")]
    for e in m.get("embeds", []):
        partes += [e.get("title", ""), e.get("description", "")]
    texto = "\n".join(p for p in partes if p)
    texto = re.sub(r"<a?(:\w+:)\d+>", r"\1", texto)   # emojis propios
    texto = re.sub(r"<(@[!&]?|#)\d+>", "", texto).strip()  # menciones
    if texto:
        anuncios.append({"fecha": m["timestamp"][:10], "texto": texto})

with open("anuncios.json", "w", encoding="utf-8") as f:
    json.dump(anuncios, f, ensure_ascii=False, indent=1)
