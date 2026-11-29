"""Met en forme les légendes Instagram (demande de Tanguy, 2026-11-29) sans changer leur contenu.
Usage : python3 tools/format_legende.py posts/auto/<slug>/LEGENDE.md ..."""
import re, sys

PROT = ["art.", "Art.", "al.", "p.", "n°", "etc.", "cf.", "J.-P.", "M.", "Mme"]

def split_sentences(t):
    for p in PROT:
        t = re.sub(r"(?<![A-Za-zÀ-ÿ])" + re.escape(p) + " ", p + "\u0001", t)
    parts = re.split(r"(?<=[.?!])\s+(?=[A-ZÉÈÀÂ«\"'])", t)
    return [s.replace("\u0001", " ").strip() for s in parts if s.strip()]

def top_split(s):
    parts, depth, cur = [], 0, ""
    for i, c in enumerate(s):
        if c == "(": depth += 1
        if c == ")": depth -= 1
        if c == "," and depth == 0 and s[i + 1:i + 2] == " ":
            parts.append(cur); cur = ""
        else:
            cur += c
    parts.append(cur)
    out = []
    for x in parts:
        x = x.strip()
        x = re.sub(r"^et ", "", x)
        if x: out.append(x[0].upper() + x[1:])
    return out

def bullets(s, min_items=3):
    s = s.rstrip(".")
    items = top_split(s)
    if len(items) < min_items: return None
    return "\n".join("• " + (x if i < len(items) - 1 else x) + ("" if i < len(items) - 1 else ".") for i, x in enumerate(items))

def fmt(text):
    if "\n\n#" in text:
        body, tags = text.rsplit("\n\n#", 1); tags = "#" + tags.strip()
    else:
        body, tags = text, ""
    if "\n" in body.strip():  # déjà mis en forme
        return text
    S = split_sentences(body.strip())
    title = S.pop(0)
    out = {"main": [], "role": [], "trap": [], "save": [], "q": [], "link": []}
    for s in S:
        if s.startswith("Lien en bio"): out["link"].append(s)
        elif s.startswith("Le rôle du CPE") or s.startswith("Le CPE"): out["role"].append(s)
        elif s.startswith("Piège"): out["trap"].append(s)
        elif s.startswith("Toutes celles") or s.startswith("Tout est dans") or s.startswith("Les fiches") or s.startswith("La fiche"): out["save"].append(s)
        elif "Dis-le en commentaire" in s or s.endswith("?"): out["q"].append(s)
        else: out["main"].append(s)
    # question + « Dis-le en commentaire » restent ensemble
    blocks = ["📌 " + title]
    for m in out["main"]:
        b = bullets(m) if len(m) > 110 else None
        blocks.append(b if b else "• " + m)
    for r in out["role"]:
        if ":" in r and len(r) > 90:
            head, rest = r.split(":", 1)
            b = bullets(rest.strip())
            blocks.append("🎯 " + head.strip() + " :" + ("\n" + b if b else " " + rest.strip()))
        else:
            blocks.append("🎯 " + r)
    if out["trap"]: blocks.append("⚠️ " + " ".join(out["trap"]))
    if out["save"]: blocks.append("💾 " + " ".join(out["save"]))
    if out["q"]: blocks.append("💬 " + " ".join(out["q"]))
    if out["link"]: blocks.append("🔗 " + " ".join(out["link"]))
    res = "\n\n".join(blocks)
    return res + ("\n\n" + tags if tags else "") + "\n"

if __name__ == "__main__":
    for f in sys.argv[1:]:
        t = open(f, encoding="utf-8").read().rstrip("\n")
        open(f, "w", encoding="utf-8").write(fmt(t))
