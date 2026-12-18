"""5 carrousels méthodo de l'écrit, ancrés sur les rapports de jury (externe et 3e concours 2025 et 2026). Rien n'est publié."""
import json, os
import content_dec
from content_dec import cover, L, S, Q, A, cta, GEN, styles, TAGS, HERE
content_dec.POOL = [x for x in content_dec.POOL if x != 's9']

P = []
def add(slug, cov, slides, caption, tags):
    i = len(P)
    P.append(dict(slug=slug, date=None, fiche=None, style=cov, styles=styles(cov, i + 40), slides=slides,
                  caption=caption + "\n\n" + TAGS + " " + tags, title=slug))

add("methodo-1-analyser-le-sujet", "s7", [
    cover("MÉTHODO DE L'ÉCRIT · 1/5", "Bien lire la commande", "Ce que reproche le jury en premier", "Écrit", 100),
    L("LE CONSTAT DU JURY", "Une commande mal lue", [
        "Session 2026 : près de 80 % des copies ne répondent pas entièrement à la commande.",
        "Acteurs oubliés (coordonnateur ULIS, AESH, MDPH), contexte de l'établissement ignoré.",
        "Les copies les plus faibles restent générales."]),
    L("ÉTAPE 1", "Décoder chaque terme", [
        "Entourer les mots clés et le verbe de consigne.",
        "Définir chaque terme : le jury attend une conceptualisation.",
        "Repérer ce que le sujet suppose (un cadre, un public, un moment)."], True),
    L("ÉTAPE 2", "Repérer acteurs et contexte", [
        "Qui est concerné ? Élèves, familles, équipe, partenaires.",
        "Dans quel établissement, à quel moment de l'année ?",
        "Le jury note aussi ce que la copie oublie : la temporalité et la mobilisation des acteurs."], True),
    L("ÉTAPE 3", "Poser les bornes", [
        "Reformuler la consigne en deux ou trois questions ouvertes (conseil du jury).",
        "Écrire ce que le sujet ne demande pas.",
        "Exemple 2025 : sur les punitions et sanctions, le sujet ne demandait pas un traitement pratique dans un établissement donné."], True),
    L("À VOUS", "Dix minutes d'entraînement", [
        "Prenez un sujet d'annale.",
        "Notez les termes, les acteurs, le contexte.",
        "Rédigez deux ou trois questions ouvertes : elles préparent votre plan."], True),
        L("LE RÔLE DU CPE", "Lire une commande, lire une situation", [
        "Le CPE cerne la demande, les acteurs et le contexte avant d'agir.",
        "Le jury attend une posture de cadre éducatif, qui traduit les enjeux en actions précises.",
        "Un sujet bien décodé annonce déjà les acteurs de la vie scolaire à mobiliser."]),
    cta(GEN)],
    """✍️ Méthodo de l'écrit (1/5) : bien lire la commande

Le premier reproche du jury, c'est une commande mal lue.

Au programme
• Le constat : en 2026, près de 80 % des copies ne répondent pas entièrement à la commande
• Étape 1 : décoder chaque terme
• Étape 2 : repérer acteurs et contexte
• Étape 3 : poser les bornes du sujet

🎯 Le rôle du CPE
• Cerner la demande, les acteurs et le contexte avant d'agir
• Adopter une posture de cadre éducatif, comme l'attend le jury

⚠️ Piège classique
Réciter sa fiche au lieu de répondre à la question posée.

📌 Enregistre ce post pour tes révisions. Source : rapports de jury du concours externe et du 3e concours (sessions 2025 et 2026), à retrouver sur education.gouv.fr.

💬 Prends un sujet d'annale : combien d'acteurs oubliais-tu au premier jet ? Dis-le en commentaire.

👉 Lien en bio.""", "#methodo #ecrit #rapportdejury")

add("methodo-2-problematique-et-plan", "s12", [
    cover("MÉTHODO DE L'ÉCRIT · 2/5", "Problématique et plan", "Une mise en tension, pas une simple question", "Plan", 100),
    L("LE CONSTAT DU JURY", "Ce que relèvent les rapports", [
        "2026 : problématique souvent absente, ou simple reprise du sujet.",
        "2026 : 40 % des copies ne respectent pas le plan annoncé ; parties déséquilibrées, transitions absentes ou maladroites.",
        "2025 : le plan est peu visible dans les copies insuffisantes."]),
    L("LA PROBLÉMATIQUE", "Une mise en tension", [
        "Le jury 2025 le dit : elle n'est pas une simple question, c'est la mise en tension.",
        "Elle va au-delà de la reformulation du sujet.",
        "Elle oppose deux exigences qu'il faut tenir ensemble."]),
    L("TROIS TESTS", "Ma problématique tient-elle ?", [
        "Dépasse-t-elle le sujet ?",
        "Y a-t-il une vraie tension à résoudre ?",
        "Appelle-t-elle un plan en deux ou trois parties ?"], True),
    L("LE PLAN", "Visible et équilibré", [
        "Deux ou trois parties de poids comparable, avec des sous-parties.",
        "Le plan annoncé est le plan suivi (le jury le vérifie).",
        "Une transition : une phrase qui conclut la partie et lance la suivante."]),
    L("CE QUE LE JURY SANCTIONNE", "Les écueils", [
        "Une problématique qui reformule simplement le sujet.",
        "Des parties déséquilibrées, sans sous-parties.",
        "Une succession de citations plutôt qu'un raisonnement.",
        "Une position tranchée défendue a priori (jury 2025)."]),
        L("LE RÔLE DU CPE", "Penser en tension", [
        "Le CPE tient ensemble des exigences : cadre et accompagnement, règle et écoute.",
        "Le jury attend des propositions concrètes, avec acteurs et temporalité.",
        "Votre plan doit rendre ces choix lisibles."]),
    cta(GEN)],
    """🧭 Méthodo de l'écrit (2/5) : problématique et plan

« Une mise en tension », voilà comment le jury décrit la problématique.

Au programme
• Le constat : problématique absente ou reprise du sujet, 40 % des copies qui ne suivent pas le plan annoncé (2026)
• Les trois tests d'une bonne problématique
• Un plan visible, équilibré, avec des transitions

🎯 Le rôle du CPE
• Tenir ensemble cadre et accompagnement
• Proposer des actions concrètes, avec acteurs et calendrier

⚠️ Piège classique
Un catalogue de dispositifs sans fil conducteur.

📌 Enregistre ce post pour tes révisions. Sources : rapports de jury 2025 et 2026 (education.gouv.fr).

💬 Quelle tension structure ton prochain sujet d'entraînement ? Dis-le en commentaire.

👉 Lien en bio.""", "#methodo #problematique #plan")

add("methodo-3-introduction-et-conclusion", "s15", [
    cover("MÉTHODO DE L'ÉCRIT · 3/5", "Introduction et conclusion", "Ce que le jury attend aux deux bouts de la copie", "Intro", 100),
    L("L'INTRODUCTION", "Ce que dit le jury", [
        "Poser le contexte et définir les termes clés.",
        "Formuler une problématique claire.",
        "Annoncer le plan (et présenter les documents en analyse de situation)."]),
    L("ACCROCHES", "À éviter, à préférer", [
        "À éviter : « de tout temps… depuis toujours », formule déconseillée par le jury 2025.",
        "À préférer : un texte officiel, un fait de vie scolaire, une donnée sourcée."]),
    L("LA CONCLUSION", "Répondre, puis ouvrir", [
        "Elle répond à la problématique, sans introduire la partie suivante.",
        "L'ouverture reste liée au sujet.",
        "2026 : des conclusions « bâclées, voire inexistantes »."]),
    L("EN PRATIQUE", "Réserver du temps", [
        "Rédiger l'introduction une fois le plan arrêté.",
        "Garder du temps pour conclure : trois phrases claires valent mieux qu'une page improvisée.",
        "Se relire : le plan annoncé doit être celui qui a été suivi."], True),
    L("ANALYSE DE SITUATION", "Les termes du sujet", [
        "Le jury 2025 relève des copies qui ne définissent pas le mot « enjeu ».",
        "L'introduction conceptualise : un terme défini oriente tout le devoir.",
        "La conclusion ne doit pas introduire la partie suivante."]),
        L("LE RÔLE DU CPE", "Cadrer et conclure", [
        "Introduire, c'est cadrer un dossier : en 2025, la synthèse était destinée au principal.",
        "Conclure, c'est proposer : le jury attend des actions concrètes pour la vie scolaire.",
        "Un exemple de terrain bien choisi nourrit l'ouverture."]),
    cta(GEN)],
    """🚪 Méthodo de l'écrit (3/5) : introduction et conclusion

Les deux moments où la copie se joue.

Au programme
• L'introduction : contexte, termes définis, problématique, plan annoncé
• Les accroches à éviter (« de tout temps… depuis toujours »)
• La conclusion : répondre à la problématique, ouvrir sans s'éloigner du sujet
• Garder du temps pour conclure

🎯 Le rôle du CPE
• Cadrer une situation, puis proposer des actions concrètes
• Écrire pour un lecteur identifié (en 2025, le principal)

⚠️ Piège classique
Une conclusion écrite en dernière minute, ou absente.

📌 Enregistre ce post pour tes révisions. Sources : rapports de jury 2025 et 2026 (education.gouv.fr).

💬 Ton accroche préférée pour introduire un sujet ? Dis-le en commentaire.

👉 Lien en bio.""", "#methodo #introduction #conclusion")

add("methodo-4-references-et-exemples", "s8", [
    cover("MÉTHODO DE L'ÉCRIT · 4/5", "Références et exemples", "Montrer qu'on connaît la recherche et le terrain", "Sources", 100),
    L("LE CONSTAT DU JURY", "Des références rares", [
        "2026 : sociologie, psychologie, sciences de l'éducation peu mobilisées.",
        "Dispositifs rarement évoqués : EVAR-S, compétences psychosociales, pHARe.",
        "Textes sur les missions des CPE insuffisamment maîtrisés."]),
    L("LA RÈGLE", "Citer pour démontrer", [
        "Indiquer l'auteur et le titre de l'ouvrage.",
        "Relier la référence à la problématique : jamais une citation décorative.",
        "Les connaissances personnelles sont encouragées, à condition d'être sourcées (jury 2025)."]),
    L("ANALYSE DE SITUATION", "Exploiter le dossier", [
        "Citer chaque document par son numéro.",
        "Les mettre en relation, sans les paraphraser ni les recopier.",
        "2026 : les documents propres à l'établissement sont sous-exploités."]),
    L("À AVOIR EN TÊTE", "Votre boîte à outils", [
        "Les textes sur les missions des CPE et le référentiel de compétences.",
        "Les dispositifs récents de la vie scolaire.",
        "Quelques auteurs bien compris, plutôt qu'une liste de noms."]),
    L("LES COPIES INSUFFISANTES", "Ce que relève le jury 2025", [
        "Un plan peu visible et une succession de citations.",
        "Des confusions : volet éducatif et volet pédagogique du projet d'établissement, coopération et coéducation.",
        "Des propositions parfois trop théoriques ou banales."]),
        L("LE RÔLE DU CPE", "Décider en s'appuyant sur le droit et la recherche", [
        "Le CPE relie un cadre réglementaire et des travaux de recherche à une action de terrain.",
        "Le jury ne veut pas d'un écrit appuyé seulement sur l'expérience personnelle.",
        "Un exemple concret illustre : il ne remplace pas la référence."]),
    cta(GEN)],
    """📚 Méthodo de l'écrit (4/5) : références et exemples

Le jury le dit : les références scientifiques et institutionnelles manquent.

Au programme
• Le constat 2026 : sociologie, psychologie et sciences de l'éducation peu mobilisées
• La règle : auteur, titre, lien avec la problématique
• En analyse de situation : citer les documents par leur numéro et les croiser
• La boîte à outils : textes sur les missions, dispositifs récents, quelques auteurs bien compris

🎯 Le rôle du CPE
• Relier droit et recherche à une action de terrain

⚠️ Piège classique
Une citation décorative, sans lien avec la problématique.

📌 Enregistre ce post pour tes révisions. Sources : rapports de jury 2025 et 2026 (education.gouv.fr). Sur le site, la fiche 31 rassemble auteurs et notions clés.

💬 Quel auteur te sert le plus souvent en copie ? Dis-le en commentaire.

👉 Lien en bio.""", "#methodo #references #sciencesdeleducation")

add("methodo-5-gerer-le-temps-et-se-relire", "s16", [
    cover("MÉTHODO DE L'ÉCRIT · 5/5", "Gérer le temps, se relire", "Un enjeu majeur, selon le jury", "Temps", 100),
    L("LE CADRE", "Les repères des rapports", [
        "Composition : 4 heures. Analyse d'une situation éducative : 5 heures.",
        "Une note inférieure ou égale à 5 est éliminatoire.",
        "Concours externe 2026 : barre d'admissibilité à 10 sur 20."]),
    L("LE CONSTAT DU JURY", "Temps, présentation, langue", [
        "2026 : la gestion du temps est un enjeu majeur.",
        "Environ un tiers des copies comporte de nombreuses fautes d'orthographe, de grammaire ou de syntaxe.",
        "Présentation aérée, avec titres et sous-titres clairs."]),
    L("UN DÉCOUPAGE POSSIBLE", "Notre suggestion", [
        "Lecture et analyse du sujet.",
        "Problématique et plan, au brouillon.",
        "Rédaction, introduction une fois le plan arrêté.",
        "Conclusion et relecture : à protéger absolument."], True),
    L("LA RELECTURE", "Que vérifier ?", [
        "Accords, conjugaison, phrases complètes, écriture lisible.",
        "Le plan annoncé est-il le plan suivi ?",
        "La conclusion répond-elle à la problématique ?"], True),
    L("S'ENTRAÎNER", "Conditions réelles", [
        "Le jury recommande de s'entraîner régulièrement à rédiger des devoirs structurés.",
        "Travailler sur des annales, dans la durée de l'épreuve.",
        "Ne pas s'appuyer seulement sur son expérience personnelle."]),
    L("LE RÔLE DU CPE", "Prioriser sous contrainte", [
        "Le CPE tient un calendrier, hiérarchise, organise l'urgence et l'important.",
        "Même exercice en copie : le jury le repère dans le plan et la conclusion.",
        "Se relire, c'est assumer la rigueur d'un cadre éducatif."]),
    cta(GEN)],
    """⏱️ Méthodo de l'écrit (5/5) : gérer le temps et se relire

Le jury parle d'un enjeu majeur. Voici comment l'aborder.

Au programme
• Les repères : 4 h pour la composition, 5 h pour l'analyse de situation, note inférieure ou égale à 5 éliminatoire
• Le constat 2026 : barre d'admissibilité à 10 et un tiers des copies avec de nombreuses fautes
• Un découpage possible (suggestion de l'équipe, pas du jury)
• Une relecture ciblée

🎯 Le rôle du CPE
• Prioriser, tenir un calendrier, organiser l'urgence

⚠️ Piège classique
Sacrifier la conclusion et la relecture.

📌 Enregistre ce post pour tes révisions. Sources : rapports de jury 2025 et 2026 (education.gouv.fr).

💬 Combien de minutes réserves-tu à la relecture ? Dis-le en commentaire.

👉 Lien en bio.""", "#methodo #gestiondutemps #relecture")

if __name__ == "__main__":
    path = os.path.join(HERE, "posts_carrousel.json")
    cur = [p for p in json.load(open(path, encoding="utf-8")) if not p["slug"].startswith("methodo-")]
    json.dump(cur + P, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for p in P:
        assert len(p["slides"]) == 8 and len(p["styles"]) == 8, p["slug"]
    print(len(P), "ok")
