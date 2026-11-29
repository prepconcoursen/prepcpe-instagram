"""Met en forme les légendes à partir des slides (règle de Tanguy, 2026-11-29) :
titre court, paragraphes courts, puces, hashtags dans un dernier bloc. Lancer après content_dec.py."""
import json, re, os
HERE = os.path.dirname(__file__)
path = os.path.join(HERE, 'posts_carrousel.json')
OVERRIDE = {
 '2026-12-06-bilan-semaine': """📚 Bilan de la semaine : 6 réflexes à retenir

• Sécurité : le chef d'établissement en est responsable, le CPE l'organise
• Orientation : avis du conseil de classe, décision du chef d'établissement, appel possible
• Parents : membres de la communauté éducative
• Santé : repérer, écouter, orienter (15 ou 3114 en urgence)
• Médiation par les pairs : jamais pour le harcèlement
• Vie associative : le budget de l'association n'est pas celui de l'EPLE

🧠 Mini-quiz dans les slides : un élève se confie et évoque un danger, que fait le CPE ?

⏱️ Mini-défi du dimanche
Explique à voix haute, en 60 secondes, une des fiches de la semaine, comme devant un jury.

🎯 Le fil rouge : le CPE organise, repère, oriente et informe, jamais seul.

📌 Enregistre ce post pour tes révisions : toutes celles et ceux qui préparent le concours y retrouvent l'essentiel de la semaine.

💬 As-tu réussi ton minuteur ? Dis-le en commentaire.

👉 Lien en bio.

#concourscpe #cpe2027 #prepaconcours #conseillerprincipaldeducation #viescolaire #bilan #defi #quiz""",
 '2026-12-24-reviser-vacances': """🎄 Bonnes fêtes à toutes celles et ceux qui préparent le concours !

Pendant les vacances, souffle d'abord : le repos fait partie de la préparation.

📅 Un exemple de semaine
• Une fiche redite à voix haute
• Un quiz de dix questions
• Une situation de jury chronométrée
• Une carte mentale

✍️ À l'écrit : un sujet par semaine (définition, problématique, un auteur).
🎤 À l'oral : entraîne ta voix, enregistre-toi, réécoute.
👀 Sur le terrain : observe une récréation, un self, une permanence, et note ce qu'un CPE ferait.

🎯 Le CPE que tu prépares à devenir organise, protège, écoute, fait participer, coopère.

💬 Quel est ton rendez-vous de révision pendant les vacances ? Dis-le en commentaire.

👉 Lien en bio.

#concourscpe #cpe2027 #prepaconcours #conseillerprincipaldeducation #viescolaire #vacances #methode #bonnesfetes""",
 '2026-12-20-quiz-bilan': """🧠 Quiz du dimanche : 3 questions, 3 fiches

Teste ta semaine :
• Qui recrute les assistants d'éducation et signe leurs contrats ?
• Combien d'éco-délégués, au moins, siègent au CVC ou au CVL ?
• Quelle collectivité a la charge des lycées ?

🎯 Chaque réponse est reliée à une mission du CPE
• Animer l'équipe de vie scolaire (M7)
• Organiser la participation des élèves (C6)
• Dialoguer avec la collectivité pour les bâtiments et la restauration

📌 Les réponses sont dans les slides. Les fiches 27, 30 et 3 sont sur Prep'CPE.

💬 Combien de bonnes réponses ? Dis-le en commentaire.

👉 Lien en bio.

#concourscpe #cpe2027 #prepaconcours #conseillerprincipaldeducation #viescolaire #quiz #bilan""",
}
def cap(x): return x[0].upper() + x[1:]
ACR = ['CESCE','CVC','CVL','PPMS','PAI','EVARS','E3D','AED','RGPD','EMI','CPE','CRIP','CDI','ULIS','PPRE','EPLE','CA','IP','PHARE']
def kick(k):
    k = cap(k.lower())
    for a in ACR: k = re.sub(r'\b'+a.lower()+r'\b', a, k, flags=re.I) if a!='PHARE' else re.sub(r'\bphare\b','pHARe',k)
    return k

def fmt(p):
    c = p['caption']
    if p['slug'] in OVERRIDE: return OVERRIDE[p['slug']]
    body, tags = c.rsplit('\n\n', 1)
    tl = []
    for t in tags.split():
        if t not in tl: tl.append(t)
    sl = p['slides']
    first = re.split(r'(?<=[.?!])\s+(?=[A-ZÉÈÀ«"])', body)[0]
    colon = first.find(' : ')
    head = first[:colon] if 0 < colon < 70 else first.rstrip('.')
    if head.startswith('Une lecture de la bibliographie 2026'): head = '📖 Bibliographie 2026'
    else: head = '📚 ' + head
    blocks = [head]
    if 0 < colon < 70:
        blocks.append(cap(first[colon+3:]))
    if p['slug'] == '2026-12-24-reviser-vacances':
        blocks = ['🎄 Bonnes fêtes !', 'Pendant les vacances, souffle d\'abord : le repos fait partie de la préparation.']
    prog = []
    for s in sl[1:-2]:
        if s['kind'] in ('list', 'scene'):
            prog.append(f"• {kick(s['kicker'])} : {s['title']}" if len(s['title']) < 28 or not s['kicker'] else f"• {s['title']}")
    if p['slug'] == '2026-12-06-bilan-semaine':
        prog = []
    if prog:
        blocks.append('Au programme\n' + '\n'.join(prog))
    role = next((s for s in sl if s.get('kicker') == 'LE RÔLE DU CPE'), None)
    trap = None
    if role:
        lines = []
        for l in role['lines']:
            m = re.match(r'(Piège|Limite|Question probable|Question|Pièges?) ?: ?(.*)', l)
            if m and m.group(1).startswith('Piège'): trap = m.group(2)
            else: lines.append(l)
        blocks.append('🎯 Le rôle du CPE\n' + '\n'.join('• ' + l.rstrip('.') for l in lines))
    m = re.search(r'Piège classique : ([^.]*)\.', body)
    if m: trap = m.group(1)
    if trap: blocks.append('⚠️ Piège classique\n' + cap(trap.rstrip('.')) + '.')
    if p['slug'].endswith('biblio-') or 'biblio' in p['slug']:
        blocks.append('🔎 Chiffres, dates et formules à vérifier dans le livre avant de les citer en copie.')
    f = p.get('fiche')
    if p['slug'].endswith(('bilan-semaine', 'reviser-vacances')) or 'biblio' in p['slug']:
        blocks.append('📌 Toutes celles et ceux qui préparent le concours, enregistrez ce post pour vos révisions.')
    else:
        blocks.append(f"📌 Enregistre ce post pour tes révisions : toutes celles et ceux qui préparent le concours retrouvent la fiche {f} de Prep'CPE, avec le quiz et une situation de jury.")
    q = re.search(r'([^.?!]*\?)\s*(Dis-le|Dis-moi|Réponds)[^.]*\.', body)
    if q: blocks.append('💬 ' + q.group(1).strip() + ' Dis-le en commentaire.')
    blocks += ['👉 Lien en bio.', ' '.join(tl)]
    return '\n\n'.join(blocks)

posts = json.load(open(path, encoding='utf-8'))
for p in posts:
    if p['slug'] >= '2026-11-29' and p['slug'][:7] in ('2026-11', '2026-12') and '\n\n' in p['caption'] and '📌' not in p['caption']:
        p['caption'] = fmt(p)
        d = os.path.join(HERE, '..', 'posts', 'auto', p['slug'])
        if os.path.isdir(d): open(os.path.join(d, 'LEGENDE.md'), 'w', encoding='utf-8').write(p['caption'] + '\n')
json.dump(posts, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
