"""Carrousel méthodologie de l'écrit (proposé pour le 6 déc. 2026). Ajoute une entrée à tools/posts_carrousel.json.
Usage : python3 tools/content_methodo.py  puis  node tools/carrousel.js 2026-12-06-methodo-ecrit
Source : module Méthodologie des écrits du site (rapports de jury 2026). Rien n'est publié."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from content_dec import L, S, cover, cta, styles, TAGS, HERE

SLUG = "2026-12-06-methodo-ecrit"
slides = [
    cover("MÉTHODE · L'ÉCRIT", "Réussir sa copie", "Du sujet à la conclusion, en 6 étapes", "Méthode", 110),
    L("ÉTAPE 1 · 15 À 20 MIN", "Analyser le sujet", [
        "Souligne chaque mot et définis-le au brouillon.",
        "Repère toutes les exigences de la consigne : une seule oubliée coûte des points.",
        "Reformule en questions ouvertes : qui ? pourquoi ? à quelles conditions ? avec quelles limites ?",
        "Cherche la tension : égalité et liberté de choix, sanction et éducation, protection et autonomie."]),
    L("ÉTAPE 2", "La problématique", [
        "Ce n'est pas le sujet recopié sous forme de question.",
        "C'est une question qui fait apparaître une tension et appelle une démonstration.",
        "Exemple : à quelles conditions la mixité, qui ne se décrète pas, devient-elle un levier d'égalité plutôt qu'une simple cohabitation ?"]),
    L("ÉTAPE 3", "L'introduction en 5 temps", [
        "Une accroche précise : texte officiel, chiffre, fait d'actualité éducative.",
        "La définition des termes du sujet.",
        "Le contexte, institutionnel, historique ou social.",
        "La problématique.",
        "L'annonce du plan, en une phrase par partie."], True),
    L("ÉTAPE 4", "Le plan et le paragraphe", [
        "Deux ou trois parties. Aucun plan n'est imposé : analytique (constats, causes, leviers), dialectique (apports, limites, conditions) ou thématique (système, établissement, vie scolaire).",
        "Un paragraphe = une idée, une référence (texte, auteur, rapport, chiffre), une illustration en EPLE.",
        "La dernière partie montre l'action concrète sur le terrain."]),
    L("ÉTAPE 5 · LES 4 HEURES", "Gérer son temps", [
        "Dissertation : 20 min d'analyse, 50 min de plan, d'introduction et de conclusion au brouillon, environ 2 h 35 de rédaction, 15 min de relecture.",
        "Dossier à questions : lis les questions d'abord, remplis un tableau de dépouillement, puis réponds à chaque question à part, en les équilibrant.",
        "Pièges relevés par les jurys : plan annoncé puis non suivi, catalogue de références, conclusion bâclée."]),
    L("LE RÔLE DU CPE", "Le CPE dans chaque partie", [
        "Relie ton propos aux missions de la circulaire de 2015 (M1 à M7) et aux compétences du référentiel de 2013 (C1 à C8).",
        "Montre le rôle du CPE dans la politique de l'établissement : instances, équipe de vie scolaire, partenaires, familles.",
        "Évite l'excès inverse : ne rattache pas artificiellement tout au métier."]),
    cta(["Le module méthodologie complet,", "avec la grille d'autoévaluation, gratuit"])]

caption = ("Réussir sa copie d'écrit en six étapes. Analyser le sujet (définir chaque mot, repérer toutes les exigences et la tension), "
    "construire une vraie problématique, soigner l'introduction en cinq temps, choisir un plan et rédiger des paragraphes à trois gestes "
    "(une idée, une référence, une illustration en EPLE), gérer les quatre heures sans sacrifier la relecture. Et surtout, faire apparaître le CPE "
    "dans chaque partie, avec les missions de la circulaire de 2015 et les compétences du référentiel de 2013, sans rattacher artificiellement tout au métier. "
    "Toutes celles et ceux qui préparent le concours, enregistrez ce post pour vos révisions. Le module méthodologie du site détaille chaque type d'exercice "
    "et propose une grille d'autoévaluation, gratuit. Quelle étape te fait perdre le plus de temps ? Dis-le en commentaire. Lien en bio.")

post = dict(slug=SLUG, date="2026-12-06", fiche=None, style="s10", styles=styles("s10", 0), slides=slides,
            caption=caption + "\n\n" + TAGS + " #methodologie #ecrit #dissertation", title="methodo-ecrit")
assert len(slides) == 8, len(slides)
if __name__ == "__main__":
    path = os.path.join(HERE, "posts_carrousel.json")
    cur = [p for p in json.load(open(path, encoding="utf-8")) if p["slug"] != SLUG]
    json.dump(cur + [post], open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", SLUG)
