"""20 carrousels du 26 décembre 2026 au 14 janvier 2027 (brouillons, à valider par Tanguy). Rien n'est publié.
Usage : python3 tools/content_jan.py  puis  POSTS_JSON=tools/posts_jan.json OUT_DIR=posts/brouillons-2026-12-26 node tools/carrousel.js
Contenu tiré des fiches 1, 2, 4, 5, 9, 32 du site et des fiches de lecture de la bibliographie 2026."""
import json, os
import content_dec
from content_dec import cover, L, S, Q, A, cta, GEN, styles, TAGS, HERE


def fiche_cta(n, audio=True):
    return cta([f"La fiche {n} complète, avec quiz,", "cas pratique et audio, gratuite"] if audio
               else [f"La fiche {n} complète, avec quiz", "et cas pratique, gratuite"])

P = []


def cap(emoji, title, intro, prog, role, piege, save, question):
    b = lambda xs: "\n".join("• " + x for x in xs)
    return (f"{emoji} {title}\n\n{intro}\n\nAu programme\n{b(prog)}\n\n🎯 Le rôle du CPE\n{b(role)}\n\n"
            f"⚠️ Piège classique\n{piege}\n\n📌 {save}\n\n💬 {question} Dis-le en commentaire.\n\n👉 Lien en bio.")


SAVE = "Toutes celles et ceux qui préparent le concours, enregistrez ce post pour vos révisions."


def add(date, slug, fiche, cov, slides, caption, tags):
    i = len(P)
    P.append(dict(slug=f"{date}-{slug}", date=date, fiche=fiche, style=cov, styles=styles(cov, i + 60), slides=slides,
                  caption=caption + "\n\n" + TAGS + " " + tags, title=slug))


# 1. 26 déc : fiche 1
add("2026-12-26", "statut-missions", 1, "s12", [
    cover("LE MÉTIER · FICHE 1", "Statut et missions du CPE", "Du surveillant général au cadre éducatif", "CPE", 100),
    L("HISTOIRE", "Trois repères", [
        "1847 : le surveillant général, fonction de discipline et de surveillance.",
        "1970 : création du corps des CPE (décret du 12 août 1970), de la surveillance à l'éducation.",
        "2015 : la circulaire du 10 août fait du CPE un acteur de la politique éducative."]),
    L("LES MISSIONS", "Circulaire n° 2015-139", [
        "Trois domaines : la politique éducative de l'établissement, le suivi des élèves, l'organisation de la vie scolaire.",
        "Les codes M1 à M7 sont des repères de révision : à l'écrit, cite la circulaire."]),
    L("LES COMPÉTENCES", "Référentiel du 1er juillet 2013", [
        "14 compétences communes aux professeurs et aux personnels d'éducation (CC1 à CC14).",
        "8 compétences spécifiques au CPE (C1 à C8).",
        "Le jury attend qu'on les cite à bon escient, sans les réciter."]),
    L("LE STATUT", "Un cadre éducatif", [
        "Fonctionnaire de catégorie A, responsable du service de vie scolaire, conseiller du chef d'établissement.",
        "Ni adjoint, ni enseignant : il appartient à l'équipe de direction élargie.",
        "Sur 35 heures, 4 sont laissées à l'organisation de ses missions (circulaire de 2015)."]),
    L("L'ÉVALUATION", "Trois rendez-vous de carrière", [
        "Deux évaluateurs : le chef d'établissement et l'IA-IPR Établissements et vie scolaire.",
        "Une grille issue du référentiel de 2013, à quatre niveaux d'appréciation.",
        "Un rendez-vous favorable peut accélérer d'un an l'avancement d'échelon."]),
    L("LE RÔLE DU CPE", "Ce que le jury attend", [
        "Une posture de cadre éducatif, ni surveillant ni simple exécutant (CC6).",
        "Un professionnel qui conçoit son activité sous l'autorité du chef d'établissement.",
        "Il se forme, analyse ses pratiques, rejoint les réseaux (CC14)."]),
    fiche_cta(1)],
    cap("🧭", "Statut et missions du CPE", "Pour réussir l'écrit comme l'oral, il faut d'abord maîtriser le métier lui-même.",
        ["Trois repères historiques : 1847, 1970, 2015", "Les missions de la circulaire du 10 août 2015",
         "Les 14 compétences communes et les 8 compétences spécifiques", "Le statut et l'évaluation (rendez-vous de carrière)"],
        ["Un cadre éducatif de l'équipe de direction élargie, qui conçoit son activité sous l'autorité du chef d'établissement", "Se former et analyser ses pratiques (CC14)"],
        "Citer la circulaire de 1982 comme texte en vigueur : c'est celle de 2015.", SAVE,
        "Quelle date ou quel texte du métier te résiste le plus ?"),
    "#statut #missions #circulaire2015")

# 2. 27 déc : situation de jury fiche 1
add("2026-12-27", "situation-jury-eleves-a-problemes", 1, "s10", [
    cover("SITUATION DE JURY · FICHE 1", "Que répondre ?", "« Le CPE gère les élèves qui posent problème »", "Jury", 130),
    S("LA SITUATION", "Un professeur vous dit", [
        "« Le CPE est là pour gérer les élèves qui posent problème. »",
        "Que lui répondez-vous ?"]),
    L("1 · RECONNAÎTRE", "La part de vérité", [
        "Le CPE contribue au respect des règles et au traitement des incidents (C2).",
        "Ne pas se braquer : montrer qu'on comprend cette perception du métier."], True),
    L("2 · RAPPELER LE CADRE", "La circulaire de 2015", [
        "Politique éducative (M1), citoyenneté (M2), suivi de tous les élèves (M3), climat scolaire (M6).",
        "L'application du règlement intérieur relève de tous les personnels, pas du seul CPE."], True),
    L("3 · PROPOSER", "Une coopération concrète", [
        "Un temps d'échange avec l'équipe pédagogique.",
        "Une co-intervention en heure de vie de classe.",
        "Un suivi partagé des élèves en difficulté."], True),
    L("LES PIÈGES", "À éviter", [
        "Réduire le métier à la discipline et à la surveillance.",
        "Se présenter comme le supérieur des professeurs ou l'adjoint du chef d'établissement.",
        "Répondre sur la défensive, sans exemple d'action."]),
    L("LE RÔLE DU CPE", "Une réponse de cadre éducatif", [
        "Répondre par les textes, puis par une proposition d'équipe (C8, CC10).",
        "Valoriser la coopération plutôt que défendre un territoire."]),
    fiche_cta(1)],
    cap("🎤", "Situation de jury : « Le CPE gère les élèves à problèmes »", "Un professeur vous dit que le CPE est là pour gérer les élèves qui posent problème. Que répondre ?",
        ["Reconnaître la part de vérité", "Rappeler le cadre de la circulaire de 2015", "Proposer une coopération concrète"],
        ["Répondre en cadre éducatif, par les textes puis par une proposition d'équipe (C8, CC10)"],
        "Se présenter comme le supérieur des professeurs ou l'adjoint du chef d'établissement.",
        "Entraîne-toi à voix haute, puis enregistre ce post pour tes révisions.",
        "Quelle autre question du même type te redoute-tu à l'oral ?"),
    "#oral #situationdejury #entretien")

# 3. 28 déc : fiche 2
add("2026-12-28", "referentiel-competences", 2, "s9", [
    cover("COMPÉTENCES · FICHE 2", "Le référentiel de 2013", "14 compétences communes, 8 spécifiques", "Réf.", 100),
    L("L'ESSENTIEL", "Un arrêté du 1er juillet 2013", [
        "Référentiel des compétences professionnelles des métiers du professorat et de l'éducation.",
        "Il s'applique aux professeurs, aux professeurs documentalistes et aux CPE.",
        "Chaque compétence est déclinée en capacités."]),
    L("14 COMMUNES", "CC1 à CC14", [
        "Valeurs de la République (CC1), diversité des élèves (CC4), éducateur responsable (CC6), coopérer en équipe (CC10).",
        "Coopérer avec les parents (CC12) et avec les partenaires (CC13).",
        "Développement professionnel (CC14)."]),
    L("8 SPÉCIFIQUES", "C1 à C8", [
        "C1 : espace, temps, sécurité. C2 : règles de vie et de droit. C3 : volet éducatif du projet.",
        "C4 : équipe de vie scolaire. C5 : parcours de l'élève. C6 : citoyenneté participative.",
        "C7 : parcours des élèves. C8 : équipe pédagogique."]),
    L("MISSIONS ET COMPÉTENCES", "Un lien à justifier", [
        "Politique éducative : C3, C8. Citoyenneté : C6, CC1. Suivi des élèves : C5, C7.",
        "Familles : CC12. Espace et temps : C1. Climat : C2, C3, CC6. Équipe : C4.",
        "Aide de révision proposée par Prep'CPE : à justifier toi-même."]),
    L("À L'ÉCRIT", "Comment s'en servir", [
        "Écrit : une ou deux compétences précises, avec ce qu'elles impliquent concrètement.",
        "Mieux vaut « C6 : former les délégués » qu'une liste de codes.",
        "Justifier chaque proposition d'action par la compétence qu'elle mobilise."]),
    L("LE RÔLE DU CPE", "Une grille de lecture de son action", [
        "Analyser sa pratique et préparer ses rendez-vous de carrière (CC14).",
        "Un arrêté de 2026 fixe un référentiel de formation, mais celui de 2013 reste la référence."]),
    fiche_cta(2)],
    cap("📐", "Le référentiel de compétences de 2013", "Le jury attend qu'on le cite à bon escient, jamais qu'on le récite.",
        ["Un arrêté du 1er juillet 2013", "14 compétences communes (CC1 à CC14)", "8 compétences spécifiques au CPE (C1 à C8)",
         "Comment s'en servir à l'écrit"],
        ["Utiliser le référentiel comme grille de lecture de son action", "Justifier chaque proposition par la compétence qu'elle mobilise"],
        "Aligner une liste de codes sans dire ce qu'ils impliquent concrètement.", SAVE,
        "Quelle compétence te semble la plus difficile à acquérir pour un CPE débutant ?"),
    "#referentiel #competences")

# 4. 29 déc : fiche 9
add("2026-12-29", "education-citoyennete", 9, "s16", [
    cover("CITOYENNETÉ · FICHE 9", "Former des citoyens", "Savoirs, expérience, climat", "EMC", 100),
    L("TROIS LEVIERS", "Comment s'apprend la citoyenneté", [
        "Les savoirs : EMC, histoire, éducation aux médias et à l'information.",
        "L'expérience : élections, délégués, CVC, CVL, associations.",
        "Le climat : règles justes et expliquées, écoute des élèves."], True),
    L("LES TEMPS FORTS", "Au fil de l'année", [
        "Septembre-octobre : élections des délégués avant la fin de la 7e semaine, semaine de la démocratie scolaire.",
        "Octobre-novembre : formation des délégués, installation du CVC. 9 décembre : journée de la laïcité.",
        "Mai-juin : bilan des instances au CA."]),
    L("LA DÉMARCHE", "Des élections qui éduquent", [
        "Avant : heure de vie de classe, professions de foi accompagnées.",
        "Le jour du scrutin : urne, isoloir, émargement, dépouillement par les élèves.",
        "Après : formation des élus, rencontres régulières avec le CPE."]),
    L("FORMER LES DÉLÉGUÉS", "Ce qu'on leur apprend", [
        "Le rôle des instances : conseil de classe, CA, CVL, CVC.",
        "Une posture : neutralité, discrétion, représenter la classe et non soi-même.",
        "Des méthodes : recueillir l'avis, prendre la parole, rendre compte."]),
    L("LA RECHERCHE", "Le cours ne suffit pas", [
        "Selon la synthèse du CNESCO (Bozec, 2016), le cours améliore les connaissances mais pas automatiquement les attitudes.",
        "Un climat ouvert, des pédagogies actives et la participation ont des effets positifs."]),
    L("LE RÔLE DU CPE", "Faire de la participation un apprentissage", [
        "Organiser les élections, former les élus, faire vivre les instances (M2, C6).",
        "Relier chaque action aux valeurs de la République (CC1) et valoriser l'engagement (C7).",
        "Construire avec les professeurs d'EMC et le documentaliste (C8)."]),
    fiche_cta(9)],
    cap("🗳️", "Éduquer à la citoyenneté", "La citoyenneté ne se réduit pas à des élections : elle s'apprend de trois façons.",
        ["Les savoirs, l'expérience et le climat", "Les temps forts de l'année", "Des élections qui éduquent",
         "La formation des délégués"],
        ["Organiser, former, accompagner : M2 et C6", "Relier chaque action aux valeurs de la République (CC1)"],
        "Réduire la citoyenneté à des élections, et oublier les élèves qui ne sont pas élus.", SAVE,
        "Comment les délégués ont-ils été formés dans ton établissement ?"),
    "#citoyennete #emc #delegues")

# 5. 30 déc : Rouyer
add("2026-12-30", "biblio-rouyer", 9, "s13", [
    cover("BIBLIOGRAPHIE 2026", "Éducation et citoyenneté", "Rouyer, Beaumatin et Fondeville, De Boeck, 2020", "Lire", 100),
    L("L'OUVRAGE", "Chercheurs et praticiens", [
        "Un collectif d'environ trente auteurs du réseau REPCITE (universités de Toulouse et de Bordeaux), 352 pages.",
        "Trois parties : penser les liens, décrire les dispositifs, étudier la participation politique."]),
    L("LA THÈSE", "La citoyenneté se socialise", [
        "Transmettre connaissances et valeurs ne suffit pas.",
        "Le rapport à la citoyenneté naît d'une socialisation collective : les jeunes confrontent leurs visions du monde.",
        "Ils sont acteurs d'une co-construction, pas des réceptacles."]),
    L("DES DISPOSITIFS", "Conseils, débats, projets", [
        "Conseils d'élèves, conseil municipal des enfants, débats, ateliers de philosophie, théâtre.",
        "Le désaccord et le conflit y sont formateurs : argumenter, se représenter le point de vue d'autrui.",
        "Le « moment-école » compte dans la carrière d'engagement."]),
    L("HUIT FORMES D'ENGAGEMENT", "Trois catégories", [
        "Non-participation : antipolitique (rejet) ou apolitique (désintérêt).",
        "Participation civile : psychologique, idéologique ou civique, comme l'engagement associatif.",
        "Participation politique : conventionnelle (voter) ou activiste (pétition, désobéissance civile)."]),
    L("DES NUANCES", "Attention à l'alibi", [
        "La citoyenneté est devenue « une tentative de démocratie », parfois un moyen de maintenir la paix scolaire.",
        "Les dispositifs sont multiples et instables.",
        "Pour Arendt, éduquer à la citoyenneté, c'est aussi restaurer le cadre où s'exerce l'autorité de l'adulte."]),
    L("LE RÔLE DU CPE", "Pour le jury", [
        "Faire des instances un lieu d'apprentissage, pas une formalité (M2, C6).",
        "Accueillir le désaccord comme matière éducative et ne pas oublier les élèves peu engagés (CC1).",
        "Relier CVC, CVL et vie associative."]),
    fiche_cta(9)],
    cap("📖", "Bibliographie 2026 : Éducation et citoyenneté", "Une lecture de l'ouvrage dirigé par Véronique Rouyer, Ania Beaumatin et Bruno Fondeville (De Boeck, 2020).",
        ["La thèse : la citoyenneté naît d'une socialisation collective", "Conseils, débats, projets : des dispositifs qui font apprendre",
         "Huit formes d'engagement en trois catégories", "Les nuances : l'alibi et la paix scolaire"],
        ["Faire des instances un lieu d'apprentissage (M2, C6)", "Accueillir le désaccord comme matière éducative"],
        "Croire que transmettre des valeurs suffit à former des citoyens et des citoyennes.",
        SAVE + " Fiche de lecture construite par Prep'CPE : à vérifier dans le livre avant de citer un passage.",
        "Quel dispositif de ton établissement fait vraiment apprendre la citoyenneté ?"),
    "#bibliographie2026 #rouyer #citoyennete")

# 6. 31 déc : 6 repères
add("2026-12-31", "six-reperes-fin-annee", None, "s15", [
    cover("BILAN 2026", "6 repères pour finir l'année", "Textes, dates, chiffres", "Bilan", 100),
    L("LE MÉTIER", "Trois textes", [
        "Décret du 12 août 1970 : création du corps des CPE.",
        "Référentiel du 1er juillet 2013 : 14 compétences communes, 8 spécifiques.",
        "Circulaire n° 2015-139 du 10 août 2015 : les missions."]),
    L("LE CA", "Une instance tripartite", [
        "Un tiers de membres de droit, un tiers de représentants des personnels, un tiers de représentants des parents et des élèves.",
        "Il se réunit au moins trois fois par an et adopte le projet, le règlement intérieur, le budget."]),
    L("LE PROJET", "Projet d'établissement", [
        "Adopté par le CA pour trois à cinq ans (la circulaire du 1er juillet 2024 retient cinq ans).",
        "Contrat d'objectifs : une obligation de moyens, pas de résultats.",
        "Le plan de lutte contre le harcèlement lui est annexé."]),
    L("LES ÉLÈVES", "Citoyenneté", [
        "Élection des délégués de classe avant la fin de la 7e semaine de cours.",
        "Semaine de la démocratie scolaire : la sixième semaine après la rentrée.",
        "9 décembre : journée de la laïcité."]),
    L("LE CONSEIL DE CLASSE", "Qui siège ?", [
        "Les professeurs de la classe, deux délégués des parents, deux délégués des élèves, le CPE.",
        "Présidé par le chef d'établissement ou son représentant ; en cas de désaccord, il décide."]),
    L("LE RÔLE DU CPE", "Un repère sert l'action", [
        "Cité à bon escient, un repère légitime une action : le règlement intérieur (C2), le volet éducatif (C3), les élections (C6).",
        "À l'écrit : cite le texte, puis dis ce que tu ferais."]),
    cta(GEN)],
    cap("🥂", "6 repères pour finir l'année", "Pour la dernière publication de 2026, six repères à retenir avant de souffler.",
        ["Trois textes du métier", "Le conseil d'administration", "Le projet d'établissement", "Les élections des délégués", "Le conseil de classe"],
        ["Citer un repère, puis dire ce qu'on ferait : C2, C3, C6"],
        "Réciter des dates sans dire à quelle action elles servent.", SAVE + " Bonne fin d'année à toutes et à tous.",
        "Quel repère de ce post connaissais-tu déjà ?"),
    "#bilan #reperes")

# 7. 1er jan : habitudes
add("2027-01-01", "bonne-annee-habitudes", None, "s7", [
    cover("BONNE ANNÉE 2027", "5 habitudes pour tenir", "La régularité plutôt que le marathon", "2027", 100),
    L("HABITUDE 1", "Une fiche, puis la mémoire", [
        "Lire une fiche, la fermer, puis la résumer de mémoire en cinq lignes.",
        "Dix minutes par jour valent mieux qu'une longue séance par mois."]),
    L("HABITUDE 2", "Relier à une mission", [
        "Pour chaque notion : quelle mission de la circulaire, quelle compétence ?",
        "C'est ce que le jury attend : une notion mise au service du métier."]),
    L("HABITUDE 3", "Un auteur par sujet", [
        "Associer chaque thème à une référence de la bibliographie 2026.",
        "Vérifier chiffres et citations dans les livres avant de les écrire."]),
    L("HABITUDE 4", "S'entraîner à rédiger", [
        "Un sujet d'annale par semaine : termes, acteurs, contexte, problématique, plan.",
        "Lire les rapports de jury pour ne pas reproduire ce qu'ils reprochent."]),
    L("HABITUDE 5", "Se tester et se relire", [
        "Quiz, sujet d'annale, chronomètre.",
        "Réserver du temps à la relecture, aussi à l'entraînement."]),
    L("LE RÔLE DU CPE", "Penser comme un cadre éducatif", [
        "Analyser, coordonner, décider avec l'équipe (C3, C8, CC10).",
        "Chaque habitude entraîne cette posture : celle que le jury veut voir."]),
    cta(GEN)],
    cap("🎆", "Bonne année 2027 : 5 habitudes pour tenir", "Bonne année à toutes celles et ceux qui préparent le concours !",
        ["Une fiche, puis la mémoire", "Relier chaque notion à une mission", "Un auteur par sujet", "S'entraîner à rédiger", "Se tester et se relire"],
        ["Penser et répondre en cadre éducatif : analyser, coordonner, décider avec l'équipe"],
        "Vouloir tout réviser d'un coup au lieu de tenir un rythme.", "Enregistre ce post pour garder tes résolutions sous la main.",
        "Quelle habitude vas-tu tenir cette semaine ?"),
    "#bonneannee #methode #revisions")

# 8. 2 jan : Prairat
add("2027-01-02", "biblio-prairat", 16, "s11", [
    cover("BIBLIOGRAPHIE 2026", "La sanction en éducation", "Eirick Prairat, PUF, Que sais-je ?", "Lire", 100),
    L("LA THÈSE", "Pas d'éducation sans sanction", [
        "La question n'est pas de savoir s'il faut sanctionner, mais comment le faire pour responsabiliser.",
        "Depuis trente ans, les professionnels sont « étrangement silencieux » sur la sanction.",
        "Le droit a sa place à l'école, subordonné à une visée éducative."]),
    L("TROIS FINALITÉS", "Pourquoi sanctionner", [
        "Éthique : responsabiliser en imputant les conséquences de ses actes.",
        "Politique : rappeler la primauté de la loi, non celle des adultes.",
        "Sociale : un coup d'arrêt qui socialise."], True),
    L("QUATRE PRINCIPES", "Une sanction éducative", [
        "Signification : une parole qui explique.",
        "Objectivation : on sanctionne l'acte, pas la personne.",
        "Privation d'un droit ou d'une activité, puis socialisation : un geste vers la victime ou le groupe."]),
    L("RÉPARATION ET EXCLUSION", "Deux outils délicats", [
        "Réparation : consentement, suffisance, accompagnement, significativité.",
        "Exclusion temporaire : utile si l'élève est intégré au groupe, risquée s'il est en rupture.",
        "Alternative : l'exclusion-inclusion, dans un lieu encadré."]),
    L("DROIT ET ÉDUCATION", "Punitions et sanctions", [
        "Punition : ordre intérieur, tous les personnels. Sanction : chef d'établissement ou conseil de discipline.",
        "Proportionnalité, légalité, individualisation, contradictoire.",
        "« On juridicise sans juridictionnaliser. »"]),
    L("LE RÔLE DU CPE", "Pour le jury", [
        "Garantir le respect des règles de droit avec les autres personnels (C2).",
        "Faire dire la sanction avec des mots, viser l'acte, proposer un geste de réparation (CC6).",
        "Distinguer punition et sanction, comme l'exige le règlement intérieur."]),
    fiche_cta(16)],
    cap("⚖️", "Bibliographie 2026 : La sanction en éducation", "Une lecture du « Que sais-je ? » d'Eirick Prairat (PUF) : pas d'éducation sans sanction, mais laquelle ?",
        ["La thèse : comment sanctionner, plutôt que s'il faut sanctionner", "Trois finalités : éthique, politique, sociale",
         "Quatre principes : signification, objectivation, privation, socialisation", "Réparation, exclusion, droit"],
        ["Garantir les règles de droit avec les autres personnels (C2)", "Viser l'acte, pas la personne (CC6)"],
        "Confondre punition (ordre intérieur) et sanction disciplinaire.",
        SAVE + " Le cadre réglementaire cité dans l'ouvrage renvoie aux textes de 2000 : à vérifier dans la fiche 16 de Prep'CPE.",
        "Quelle sanction éducative as-tu vue fonctionner ?"),
    "#bibliographie2026 #prairat #sanction")

# 9. 3 jan : quiz
add("2027-01-03", "quiz-du-dimanche", None, "s9", [
    cover("QUIZ DU DIMANCHE", "3 questions, 3 fiches", "Teste tes bases", "Quiz", 100),
    Q("Quel texte fixe les missions actuelles du CPE ?",
      ["La circulaire de 1982 sur les missions", "La circulaire de 2015", "Le décret statutaire de 1970"]),
    A("B", "La circulaire de 2015", [
        "Circulaire n° 2015-139 du 10 août 2015 (fiche 1).",
        "Elle fait du CPE un acteur de la politique éducative (M1, M3, M6)."]),
    Q("Combien de compétences spécifiques au CPE compte le référentiel de 2013 ?", ["14", "4", "8"]),
    A("C", "Huit, de C1 à C8", [
        "Les 14 compétences communes (CC1 à CC14) s'y ajoutent (fiche 2).",
        "À citer avec précision : « C6 : former les délégués »."]),
    Q("Avant la fin de quelle semaine de cours élit-on les délégués de classe ?",
      ["La 7e semaine", "La 3e semaine", "La 12e semaine"]),
    A("A", "La 7e semaine", [
        "Scrutin uninominal à deux tours (fiches 4 et 9).",
        "Le CPE coordonne les élections, puis forme les élus (M2, C6)."]),
    cta(GEN)],
    "🧠 Quiz du dimanche : 3 questions, 3 fiches\n\nTeste tes bases avec trois questions : quel texte fixe les missions du CPE, combien de compétences spécifiques compte le référentiel de 2013, avant quelle semaine élit-on les délégués ?\n\n🎯 Le rôle du CPE\n• Chaque réponse est reliée à une mission : politique éducative (M1), suivi des élèves (M3), citoyenneté (M2, C6)\n\n📌 Les fiches 1, 2, 4 et 9 sont sur Prep'CPE. Toutes celles et ceux qui préparent le concours, enregistrez ce post pour vos révisions.\n\n💬 Combien de bonnes réponses ? Dis-le en commentaire.\n\n👉 Lien en bio.",
    "#quiz #dimanche")

# 10. 4 jan : fiche 32
add("2027-01-04", "education-prioritaire", None, "s12", [
    cover("ÉDUCATION PRIORITAIRE", "Donner plus à ceux qui ont moins", "REP, REP+ : ce que le CPE doit savoir", "REP+", 92),
    L("L'ESSENTIEL", "Une politique de moyens", [
        "Plus de moyens pour les écoles et les collèges qui accueillent beaucoup d'élèves de milieux défavorisés.",
        "Deux niveaux depuis la rentrée 2015 : REP+ (difficultés sociales les plus fortes) et REP.",
        "Un réseau associe un collège et les écoles de son secteur."]),
    L("REPÈRES", "Quatre étapes", [
        "1981 : les ZEP, discrimination positive territoriale.",
        "2013-2015 : refondation, loi du 8 juillet 2013, circulaire du 4 juin 2014, carte REP et REP+.",
        "2019 : les cités éducatives. Dates à vérifier dans les textes."]),
    L("INDICE SOCIAL OU IPS", "Ne pas confondre", [
        "L'indice social a servi à classer les collèges : élèves défavorisés, boursiers, quartier prioritaire, redoublants avant la 6e.",
        "L'IPS mesure le profil social moyen d'un établissement : définition à vérifier avant de la citer à l'écrit."]),
    L("LES MOYENS", "Ce que reçoivent les réseaux", [
        "Dotation horaire abondée ; en REP+, heures pondérées pour dégager du temps de travail collectif.",
        "Classes dédoublées en CP et CE1, Devoirs faits, cordées de la réussite."]),
    L("LA RECHERCHE", "Des résultats nuancés", [
        "Blanchard et Cayouette-Remblière : des résultats plutôt décevants et un risque de stigmatisation, à relativiser, car sans ces moyens ils seraient peut-être pires.",
        "Un cadre de moyens, pas un destin."]),
    L("LE RÔLE DU CPE", "Faire du climat un levier", [
        "Poser un diagnostic partagé, un cadre clair et sécurisant, un contact rapide avec les familles (M3, M4, CC12).",
        "S'appuyer sur la cité éducative et les associations (CC13) : partir des forces, pas de la fatalité."]),
    cta(GEN)],
    cap("🏘️", "Éducation prioritaire : REP, REP+", "Un sujet fréquent à l'écrit (inégalités, mixité, climat, familles) que peu de candidats et de candidates maîtrisent.",
        ["Une politique de moyens à deux niveaux : REP et REP+", "Quatre repères historiques", "Indice social ou IPS : ne pas confondre",
         "Les moyens et ce qu'en dit la recherche"],
        ["Un diagnostic partagé, un cadre sécurisant, les familles et les partenaires (M3, M4, CC12, CC13)", "Éviter de stigmatiser l'établissement et ses élèves"],
        "Présenter l'éducation prioritaire comme un destin plutôt que comme un cadre de moyens.",
        SAVE + " Chiffres, dates et textes à vérifier avant de les citer à l'écrit.",
        "Quel levier d'un réseau d'éducation prioritaire te semble le plus efficace pour la vie scolaire ?"),
    "#educationprioritaire #rep #inegalites")

# 11. 5 jan : Condette
add("2027-01-05", "biblio-condette-mediation", 12, "s16", [
    cover("BIBLIOGRAPHIE 2026", "La médiation par les élèves", "Condette-Castelain et Hue-Nonin, Canopé, 2014", "Lire", 92),
    L("LA THÈSE", "Un outil précieux, à cadrer", [
        "Régler pacifiquement les petits conflits et former à la responsabilité et à la démocratie.",
        "À penser comme un dispositif d'établissement, accompagné par des adultes formés."]),
    L("L'OUVRAGE", "Une recherche-action", [
        "Cinq ans dans un collège d'environ 400 élèves, à la demande du chef d'établissement.",
        "Une quinzaine d'élèves médiateurs, quelques dizaines de médiations par an.",
        "Adultes : satisfaits mais déplorent la lourdeur. Élèves : utile."]),
    L("LES DÉRIVES", "Ce qu'il faut éviter", [
        "Sous-, fausse ou sur-responsabilisation des élèves.",
        "Une préparation « bricolée », non évaluée.",
        "Des médiateurs traités de « traîtres » ou victimes de représailles."]),
    L("LA DÉMARCHE", "Cinq étapes", [
        "Informer la communauté scolaire",
        "Former des adultes accompagnateurs",
        "Sensibiliser et recruter les élèves",
        "Former les élèves médiateurs",
        "Suivre par des bilans"], True),
    L("LES ENJEUX", "Trois niveaux", [
        "Pour l'élève : autonomie, responsabilité, estime de soi.",
        "Pour l'établissement : climat, compétences du socle, autorité.",
        "Pour la démocratie : vivre le conflit, construire des compromis."]),
    L("LE RÔLE DU CPE", "Un levier à manier avec précaution", [
        "Pour les petits conflits entre élèves, jamais pour le harcèlement (C2, M6).",
        "Porter le dispositif avec le chef d'établissement, former les adultes, suivre les bilans (C3, CC10).",
        "Une pratique encore marginale en France : à présenter avec nuance."]),
    fiche_cta(12)],
    cap("🤝", "Bibliographie 2026 : La médiation par les élèves", "Une lecture de l'ouvrage de Sylvie Condette-Castelain et Corinne Hue-Nonin (Canopé, 2014).",
        ["Une recherche-action de cinq ans dans un collège", "Les dérives à éviter", "Une démarche en cinq étapes", "Trois niveaux d'enjeux"],
        ["Réserver la médiation aux petits conflits, jamais au harcèlement (C2, M6)", "Porter un dispositif d'établissement avec des adultes formés (C3)"],
        "Proposer une médiation à une victime de harcèlement.",
        SAVE + " Chiffres de l'ouvrage à vérifier avant de les citer.",
        "Un dispositif de médiation existe-t-il dans ton établissement ?"),
    "#bibliographie2026 #mediation #pairs")

# 12. 6 jan : Garnier
add("2027-01-06", "biblio-garnier-societes-inclusives", 22, "s10", [
    cover("BIBLIOGRAPHIE 2026", "Sociétés inclusives", "Garnier, Derouet et Malet, PUR, 2020", "Lire", 100),
    L("L'OUVRAGE", "Un collectif de chercheurs", [
        "Quatorze contributions de vingt-sept chercheurs, issues d'un colloque (Corse, 2017).",
        "La question : comment rassembler les jeunes générations tout en leur permettant de ne pas se ressembler ?"]),
    L("LA THÈSE", "De l'indifférence à la reconnaissance", [
        "On passe de l'indifférence aux différences à leur reconnaissance : genre, origine, langue, culture, religion, âge, santé.",
        "L'inclusion ne tient ni à un dispositif ni au seul universalisme : elle suppose reconnaissance et évolution des mentalités."]),
    L("TROIS RAPPORTS À LA DIVERSITÉ", "Ignorance, intelligence, reconnaissance", [
        "Ignorance : ne pas classer, au risque de ne rien voir.",
        "Intelligence : connaître la diversité, adapter curriculum et pédagogie.",
        "Reconnaissance : un engagement mutuel, un vouloir-vivre ensemble, malgré les préjugés."]),
    L("TROIS DROITS", "Selon Bernstein", [
        "Le droit à développer son potentiel.",
        "Le droit à l'inclusion.",
        "Le droit à la participation."], True),
    L("LES LIMITES", "Quand l'aide marginalise", [
        "Cibler un groupe pour l'aider peut le marginaliser (élèves roms en République tchèque).",
        "L'« indifférence aux différences » peut stigmatiser (internats d'excellence).",
        "L'EMC est la piste scolaire la plus prometteuse."]),
    L("LE RÔLE DU CPE", "Reconnaître sans stigmatiser", [
        "Accueillir chaque élève dans sa singularité, sans le réduire à un groupe (CC4).",
        "Faire vivre l'inclusion à la vie scolaire et dans les instances (CC1, C6)."]),
    fiche_cta(22)],
    cap("🌍", "Bibliographie 2026 : Sociétés inclusives et reconnaissance des diversités", "Une lecture de l'ouvrage dirigé par Bruno Garnier, Jean-Louis Derouet et Régis Malet (PUR, 2020).",
        ["De l'indifférence aux différences à leur reconnaissance", "Ignorance, intelligence, reconnaissance de la diversité",
         "Les trois droits de Bernstein", "Les limites des dispositifs ciblés"],
        ["Accueillir chaque élève dans sa singularité, sans stigmatiser (CC4)", "Faire vivre l'inclusion au quotidien (CC1, C6)"],
        "Opposer universalisme et reconnaissance au lieu de les articuler.",
        SAVE + " Ouvrage universitaire centré sur les pays occidentaux : à vérifier dans le livre avant de citer.",
        "Où vois-tu, dans un établissement, l'indifférence aux différences produire de la stigmatisation ?"),
    "#bibliographie2026 #inclusion #diversite")

# 13. 7 jan : Marsollier
add("2027-01-07", "biblio-marsollier-vulnerabilites", 18, "s13", [
    cover("BIBLIOGRAPHIE 2026", "Les vulnérabilités des élèves", "Christophe Marsollier, Berger-Levrault", "Lire", 92),
    L("LA THÈSE", "Tous les élèves sont vulnérables", [
        "Des fragilités, passagères ou durables, orientent le parcours scolaire.",
        "La souffrance est souvent invisible, et l'école peut elle-même blesser.",
        "Repérer et accompagner relève de l'éthique professionnelle."]),
    L("UN MAL-ÊTRE QUI NE SE DIT PAS", "Quatre émotions douloureuses", [
        "Injustice, humiliation, impuissance, peur.",
        "L'élève n'ose pas parler par peur du jugement.",
        "Signaux : décrochage, repli sur soi, absentéisme, violences."]),
    L("UN DÉNI COLLECTIF", "L'action publique cible les EBEP", [
        "Selon l'ouvrage, au moins 6 millions d'élèves pourraient être comptés comme à besoins particuliers.",
        "Chiffres de l'ouvrage, sans source précisée : à vérifier avant de les citer."]),
    L("LA VIOLENCE PÉDAGOGIQUE ORDINAIRE", "Sans intention de nuire", [
        "Remontrances, paroles blessantes, sanctions, évaluation peuvent blesser, surtout les élèves en difficulté.",
        "Les violences éducatives ordinaires dans la famille sont un autre facteur de vulnérabilité."]),
    L("ACCOMPAGNER", "Un climat de bien-être", [
        "Une stratégie d'équipe, une relation éducative de qualité : empathie, confiance, écoute active, droit à l'erreur.",
        "Renforcer les compétences psychosociales des élèves et des personnels."]),
    L("LE RÔLE DU CPE", "Voir ce qui ne se dit pas", [
        "Repérer les signaux avec les AED et l'équipe, écouter, orienter (M3, M6, CC3, CC4).",
        "Veiller à sa manière de sanctionner : viser l'acte, pas la personne (CC6).",
        "Travailler avec l'infirmier, l'assistant de service social, le PsyEN (CC10)."]),
    fiche_cta(18)],
    cap("🫶", "Bibliographie 2026 : L'attention aux vulnérabilités des élèves", "Une lecture de l'ouvrage de Christophe Marsollier (Berger-Levrault).",
        ["La thèse : tous les élèves sont vulnérables", "Quatre émotions douloureuses : injustice, humiliation, impuissance, peur",
         "La violence pédagogique ordinaire", "Accompagner par un climat de bien-être"],
        ["Repérer les signaux, écouter, orienter (M3, M6, CC3, CC4)", "Sanctionner en visant l'acte, pas la personne (CC6)"],
        "Croire que seuls les élèves à besoins particuliers sont fragiles.",
        SAVE + " Chiffres de l'ouvrage, sans source précisée dans notre fiche : à vérifier dans le livre.",
        "Quel signal de fragilité t'a le plus marqué·e en stage ou en poste ?"),
    "#bibliographie2026 #marsollier #vulnerabilites")

# 14. 8 jan : Rayou
add("2027-01-08", "biblio-rayou-100-mots", None, "s15", [
    cover("BIBLIOGRAPHIE 2026", "Les 100 mots de l'éducation", "Rayou et van Zanten, PUF, Que sais-je ?", "Lire", 100),
    L("L'OUVRAGE", "Un dictionnaire, pas une thèse", [
        "Une centaine d'articles rédigés par une cinquantaine de spécialistes.",
        "Cinq parties : apprentissage et pédagogie, valeurs et politiques, institutions et dispositifs, processus et acteurs, disciplines et méthodes.",
        "Sa valeur : des définitions précises et nuancées pour cadrer un sujet."]),
    L("TROIS MOTS", "Des définitions à mobiliser", [
        "Autorité : une influence sans contrainte, à distinguer de l'autoritarisme.",
        "Décrochage : plus large que la déscolarisation, démobilisation même sans abandon.",
        "Compétence : connaissances, capacités et attitudes combinées."]),
    L("ÉGALITÉ ET ÉQUITÉ", "Deux mots à distinguer", [
        "Égalité d'accès, égalité des chances.",
        "Équité : un traitement inégal selon la condition sociale, pour être juste.",
        "Massification sans démocratisation : l'école reproduit largement les inégalités."]),
    L("DEUX TENSIONS", "Laïcité et judiciarisation", [
        "Laïcité : liberté religieuse, neutralité de l'État, indépendance politique par rapport au religieux.",
        "Judiciarisation : les familles contestent plus souvent les décisions devant les tribunaux."]),
    L("CE QUE DIT LA RECHERCHE", "Violence et redoublement", [
        "Violence scolaire : relative stabilité, concentration dans certains secteurs.",
        "La prévention exige une action globale d'établissement avec les partenaires.",
        "Le redoublement est globalement négatif selon les chercheurs."]),
    L("LE RÔLE DU CPE", "Un lexique pour l'écrit", [
        "Définir précisément les termes du sujet : le jury attend une conceptualisation.",
        "Relier chaque notion à une compétence : autorité et règles (C2), décrochage (C5), laïcité (CC1)."]),
    cta(GEN)],
    cap("📚", "Bibliographie 2026 : Les 100 mots de l'éducation", "Une lecture du dictionnaire dirigé par Patrick Rayou et Agnès van Zanten (PUF).",
        ["Un dictionnaire de définitions précises et nuancées", "Autorité, décrochage, compétence, laïcité", "Égalité et équité",
         "Ce que dit la recherche sur la violence et le redoublement"],
        ["Définir les termes du sujet avec précision", "Relier chaque notion à une compétence : C2, C5, CC1"],
        "Confondre autorité et autoritarisme, ou décrochage et déscolarisation.",
        SAVE + " Les chiffres de l'ouvrage viennent d'éditions plus anciennes : à actualiser avant de les citer.",
        "Quel mot de l'éducation as-tu le plus de mal à définir ?"),
    "#bibliographie2026 #rayou #vocabulaire")

# 15. 9 jan : Blanchard
add("2027-01-09", "biblio-blanchard-sociologie", 23, "s9", [
    cover("BIBLIOGRAPHIE 2026", "Sociologie de l'école", "Blanchard et Cayouette-Remblière, La Découverte, 2016", "Lire", 100),
    L("L'OUVRAGE", "Une synthèse d'un siècle de travaux", [
        "Pas une enquête nouvelle : des résultats établis sur les inégalités scolaires.",
        "La thèse : malgré la généralisation de l'école et les réformes, les inégalités sociales de réussite ne reculent guère."]),
    L("MASSIFICATION", "N'est pas démocratisation", [
        "Deux réseaux au XIXe siècle, collège unique en 1975, 80 % d'une classe d'âge visés au niveau du bac en 1989.",
        "L'accès s'élargit, mais les écarts se maintiennent dans les filières : une démocratisation ségrégative."]),
    L("DES INÉGALITÉS QUI SE COMBINENT", "Origine, sexe, histoire migratoire", [
        "L'origine sociale est la plus déterminante : les écarts apparaissent dès le CP.",
        "Les filles réussissent globalement mieux que les garçons, mais pas partout.",
        "Le handicap d'une histoire migratoire varie selon l'origine sociale."]),
    L("D'OÙ VIENNENT-ELLES ?", "Plusieurs niveaux", [
        "La famille, mais aussi l'établissement, la classe et l'enseignant.",
        "Orientation : effets primaires (résultats) et secondaires (information, aspirations, autocensure).",
        "À notes égales, les choix diffèrent selon l'origine sociale."]),
    L("LES POLITIQUES", "Des effets décevants", [
        "Éducation prioritaire depuis 1981 : résultats décevants et risque de stigmatisation, à relativiser.",
        "Carte scolaire : une ghettoïsation relative des établissements les plus défavorisés.",
        "Pas de fatalisme : le monde social n'est pas déterminé."]),
    L("LE RÔLE DU CPE", "Agir sur ce qui dépend de lui", [
        "Repérer l'autocensure à l'orientation et accompagner élèves et familles (M3, M4, CC5).",
        "Faire de la vie scolaire un lieu d'égalité : règles justes, accueil, assiduité (C2, CC4)."]),
    fiche_cta(23)],
    cap("🔎", "Bibliographie 2026 : Sociologie de l'école", "Une lecture de la synthèse de Marianne Blanchard et Joanie Cayouette-Remblière (La Découverte, 2016).",
        ["Massification n'est pas démocratisation", "Des inégalités qui se combinent : origine sociale, sexe, histoire migratoire",
         "Effets primaires et secondaires de l'orientation", "Éducation prioritaire et carte scolaire"],
        ["Repérer l'autocensure à l'orientation (M3, CC5)", "Faire de la vie scolaire un lieu d'égalité (C2, CC4)"],
        "Conclure au fatalisme : pour les auteurs, le monde social n'est pas déterminé.",
        SAVE + " Fiche de lecture construite par Prep'CPE : dates et chiffres à vérifier dans le livre.",
        "Où as-tu observé de l'autocensure à l'orientation ?"),
    "#bibliographie2026 #blanchard #sociologie")

# 16. 10 jan : quiz biblio
add("2027-01-10", "quiz-biblio-dimanche", None, "s7", [
    cover("QUIZ DU DIMANCHE", "3 questions, 3 lectures", "Teste ta bibliographie", "Quiz", 100),
    Q("Combien de principes caractérisent une sanction éducative selon Prairat ?", ["Quatre", "Deux", "Sept"]),
    A("A", "Quatre principes", [
        "Signification, objectivation, privation, socialisation (fiche 16).",
        "Le CPE fait dire la sanction et vise l'acte, pas la personne (C2)."]),
    Q("Pour quels conflits la médiation par les pairs est-elle adaptée ?",
      ["Le harcèlement dès le premier signalement", "Les petits conflits entre élèves", "Toutes les fautes graves de l'année"]),
    A("B", "Les petits conflits entre élèves", [
        "Condette-Castelain et Hue-Nonin : un dispositif d'établissement, avec des adultes formés (fiche 12).",
        "Le CPE la manie avec précaution, jamais pour le harcèlement (C2, M6)."]),
    Q("À partir de quand les écarts selon l'origine sociale apparaissent-ils, selon Blanchard et Cayouette-Remblière ?",
      ["Au lycée", "À l'université", "Dès le CP"]),
    A("C", "Dès le CP", [
        "L'origine sociale est la variable la plus déterminante.",
        "Le CPE accompagne l'orientation et repère l'autocensure (M3, CC5)."]),
    cta(GEN)],
    "🧠 Quiz du dimanche : 3 questions, 3 lectures\n\nTeste ta bibliographie 2026 : combien de principes pour une sanction éducative (Prairat), pour quels conflits la médiation par les pairs (Condette-Castelain et Hue-Nonin), à partir de quand les écarts sociaux apparaissent-ils (Blanchard et Cayouette-Remblière) ?\n\n🎯 Le rôle du CPE\n• Chaque réponse est reliée à une mission : règles de droit (C2), climat (M6), orientation (M3)\n\n📌 Toutes celles et ceux qui préparent le concours, enregistrez ce post pour vos révisions. Réponses à vérifier dans les livres.\n\n💬 Combien de bonnes réponses ? Dis-le en commentaire.\n\n👉 Lien en bio.",
    "#quiz #bibliographie2026")

# 17. 11 jan : Catheline
add("2027-01-11", "biblio-catheline-harcelement", 14, "s11", [
    cover("BIBLIOGRAPHIE 2026", "Le harcèlement scolaire", "Nicole Catheline, PUF, Que sais-je ?, 2023", "Lire", 100),
    L("LA THÈSE", "Ni rite de passage ni fatalité", [
        "Une dynamique de groupe et un contexte : climat, vigilance des adultes.",
        "Définition : une conduite agressive répétée et durable, sur fond de relation d'emprise.",
        "L'auteure est pédopsychiatre, formatrice auprès d'enseignants."]),
    L("UN SYSTÈME DE GROUPE", "Harceleur, harcelé, témoins", [
        "La différence sert de prétexte, le harceleur fédère le groupe.",
        "Quatre formes : physique, psychologique, sexuelle, cyber.",
        "Les témoins peuvent nourrir ou arrêter le harcèlement."]),
    L("LE CONTEXTE", "Où et pourquoi ?", [
        "Climat scolaire dégradé, adultes divisés qui « regardent ailleurs ».",
        "Des lieux sans vigilance : toilettes, vestiaires, couloirs, restaurant, bus."]),
    L("REPÉRER", "Les signes d'alerte", [
        "Résultats en baisse, affaires « oubliées » ou « volées », retards, refus d'EPS.",
        "Changement d'humeur ou de copains, troubles du sommeil, crises de larmes, douleurs.",
        "Plus le harcèlement dure, plus les conséquences sont lourdes, pour la victime comme pour l'auteur."]),
    L("AGIR", "Sur tous les leviers", [
        "Le programme pHARe : huit piliers, équipe ressource, élèves ambassadeurs.",
        "Parents associés, règles justes, apprentissage du débat et de la régulation des émotions.",
        "Numéros verts : 3020 et 3018."]),
    L("LE RÔLE DU CPE", "Voir, protéger, coordonner", [
        "Repérer avec les AED, surveiller les lieux sensibles (C1, M5).",
        "Protéger la victime, recadrer l'auteur de façon éducative (C2, M6).",
        "Informer les familles, coopérer avec l'équipe (CC12, CC10)."]),
    fiche_cta(14)],
    cap("🛡️", "Bibliographie 2026 : Le harcèlement scolaire", "Une lecture du « Que sais-je ? » de Nicole Catheline (PUF, 2023), angle repérage et contexte.",
        ["La thèse : ni rite de passage ni fatalité", "Un système de groupe : harceleur, harcelé, témoins", "Les lieux sans vigilance et les signes d'alerte",
         "Le programme pHARe et les leviers d'action"],
        ["Repérer avec les AED, surveiller les lieux sensibles (C1, M5)", "Protéger la victime, recadrer l'auteur de façon éducative (C2, M6)"],
        "Proposer une médiation à une victime de harcèlement.",
        SAVE + " Chiffres et dispositifs à actualiser avant de les citer à l'écrit.",
        "Quel lieu de ton établissement échappe le plus à la vigilance ?"),
    "#bibliographie2026 #catheline #harcelement")

# 18. 12 jan : fiche 5
add("2027-01-12", "projet-etablissement-volet-educatif", 5, "s16", [
    cover("PROJET D'ÉTABLISSEMENT · FICHE 5", "Le volet éducatif", "Du diagnostic aux indicateurs", "Projet", 100),
    L("L'ESSENTIEL", "Un projet pour l'autonomie", [
        "Adopté par le CA, sur rapport du chef d'établissement.",
        "Trois à cinq ans : la circulaire de 2024 retient cinq ans, comme le contrat d'objectifs.",
        "Le plan de lutte contre le harcèlement lui est annexé."]),
    L("LA DÉMARCHE", "Cinq temps", [
        "Diagnostic partagé",
        "Trois ou quatre priorités",
        "Objectifs et fiches actions",
        "Mise en œuvre et régulation",
        "Évaluation : bilan annuel au CA"], True),
    L("UNE FICHE ACTION", "Pas à pas", [
        "Constat chiffré (par exemple : 12 % des élèves de 4e ont plus de 10 demi-journées d'absence non justifiées).",
        "Objectif mesurable, public, responsable, partenaires.",
        "Calendrier, moyens, indicateurs, date du bilan."]),
    L("LE VOLET ÉDUCATIF", "Domaines et indicateurs", [
        "Climat scolaire : évolution des incidents, enquête de climat.",
        "Assiduité : taux d'absentéisme. Citoyenneté : participation aux élections.",
        "Santé, familles, internat : des indicateurs propres à chaque action."]),
    L("À NE PAS CONFONDRE", "Projet et contrat d'objectifs", [
        "Le contrat d'objectifs est conclu avec le recteur, parfois avec la collectivité.",
        "C'est une obligation de moyens, pas de résultats.",
        "Le CA l'approuve."]),
    L("LE RÔLE DU CPE", "Coordonner, pas rédiger seul", [
        "Impulser et coordonner le volet éducatif (C3, M1), souvent via le CESCE.",
        "Décliner le projet en projet de service de la vie scolaire (C4).",
        "Faire le lien entre pédagogie et éducation (C8)."]),
    fiche_cta(5, False)],
    cap("🏫", "Projet d'établissement : le volet éducatif", "Le volet éducatif est le cœur du rôle du CPE. Comment le construire ?",
        ["Les repères : adoption par le CA, trois à cinq ans", "La démarche en cinq temps", "Construire une fiche action",
         "Projet d'établissement et contrat d'objectifs"],
        ["Impulser et coordonner le volet éducatif (C3, M1)", "Décliner le projet en projet de service (C4)"],
        "Présenter le projet comme un catalogue d'actions, ou le CPE comme seul auteur du volet éducatif.", SAVE,
        "Quel indicateur choisirais-tu pour mesurer l'assiduité ?"),
    "#projetdetablissement #volet #educatif")

# 19. 13 jan : fiche 4 conseil de classe
add("2027-01-13", "conseil-de-classe-role-cpe", 4, "s12", [
    cover("CONSEIL DE CLASSE · FICHE 4", "Préparer un conseil de classe", "Le regard du CPE", "Instances", 100),
    L("QUI SIÈGE ?", "La composition", [
        "Présidé par le chef d'établissement ou son représentant, garant de l'équité entre élèves.",
        "Les professeurs de la classe, deux délégués des parents, deux délégués des élèves, le CPE, le PsyEN aux paliers d'orientation."]),
    L("SES ATTRIBUTIONS", "À quoi sert-il ?", [
        "Vie de classe, résultats, conseils pour progresser.",
        "Avis sur l'orientation et avis Parcoursup (fiche Avenir).",
        "En cas de désaccord, le chef d'établissement décide."]),
    L("AVANT LE CONSEIL", "La préparation du CPE", [
        "Avec les AED : bilan des absences, retards, punitions, passages à l'infirmerie.",
        "Rencontrer les délégués élèves pour préparer le bilan de la classe.",
        "Échanger avec le professeur principal sur les élèves en difficulté."], True),
    L("PENDANT ET APRÈS", "Une parole factuelle et éducative", [
        "Pendant : des faits observables, pas de jugement sur la personne.",
        "Après : recevoir élèves et familles concernés, suivre les décisions (contrat, tutorat, PPRE, rendez-vous avec le PsyEN)."]),
    S("UN CAS À TRAITER", "Un propos blessant", [
        "Un professeur : « Kevin, de toute façon, il ne fera rien de sa vie. » Les délégués sont mal à l'aise.",
        "Recentrer sur des faits et des pistes de progrès, puis faire un point avec les délégués sur la confidentialité."]),
    L("LE RÔLE DU CPE", "Une parole de cadre éducatif", [
        "Apporter le regard vie scolaire : assiduité, comportement, engagement (C5, M3).",
        "Rester éthique et discret (CC6), travailler avec l'équipe (C8)."]),
    fiche_cta(4, False)],
    cap("🗂️", "Préparer un conseil de classe", "Instance incontournable de l'EPLE : que doit savoir le CPE avant d'y siéger ?",
        ["Qui siège et qui préside", "Ses attributions", "La préparation avec les AED et les délégués", "Un cas à traiter en copie : un propos blessant"],
        ["Apporter une parole factuelle et éducative (C5, M3)", "Rester éthique et discret, travailler avec l'équipe (CC6, C8)"],
        "Porter un jugement sur la personne au lieu de s'en tenir aux faits.", SAVE,
        "Quelle information vie scolaire te paraît la plus utile en conseil de classe ?"),
    "#conseildeclasse #eple #instances")

# 20. 14 jan : situation jury fiche 9
add("2027-01-14", "situation-jury-participation-cvl", 9, "s13", [
    cover("SITUATION DE JURY · FICHE 9", "22 % de votants", "Que faites-vous ?", "Jury", 130),
    S("LA SITUATION", "Dans votre lycée", [
        "Le taux de participation aux élections du CVL est de 22 %.",
        "Les élus ne viennent plus aux réunions après novembre."]),
    L("1 · DIAGNOSTIQUER", "Comprendre le désintérêt", [
        "Interroger les élus et quelques élèves, par questionnaire, sur les raisons du désintérêt."], True),
    L("2 · DONNER DU POUVOIR RÉEL", "Une participation qui compte", [
        "Des projets financés (maison des lycéens, fonds de vie lycéenne).",
        "Une consultation effective avant chaque CA et des retours visibles des décisions."], True),
    L("3 · FORMER ET ACCOMPAGNER", "Les élus ne sont pas seuls", [
        "Formation des élus, référent vie lycéenne.",
        "Des réunions sur des créneaux libérés."], True),
    L("4 · COMMUNIQUER, VALORISER", "Rendre visible", [
        "Affichage, réseaux de l'établissement, compte rendu des réalisations.",
        "Valoriser l'engagement : bulletin, Parcoursup."], True),
    L("LE RÔLE DU CPE", "Compétences mobilisées", [
        "C6 : former à une citoyenneté participative. CC1 : faire partager les valeurs. CC10 : coopérer en équipe.",
        "Piège : instrumentaliser les élus comme relais de l'administration."]),
    fiche_cta(9)],
    cap("🎤", "Situation de jury : 22 % de votants au CVL", "Dans votre lycée, 22 % des élèves ont voté au CVL et les élus ne viennent plus aux réunions après novembre. Que faites-vous ?",
        ["Diagnostiquer", "Donner du pouvoir réel", "Former et accompagner", "Communiquer et valoriser l'engagement"],
        ["Former à une citoyenneté participative (C6), faire partager les valeurs (CC1), coopérer en équipe (CC10)"],
        "Instrumentaliser les élus comme relais de l'administration.",
        "Entraîne-toi à voix haute, puis enregistre ce post pour tes révisions.",
        "Quelle autre action proposerais-tu ?"),
    "#oral #situationdejury #cvl")

# ---- Remplacements écrit uniquement (demande de Tanguy du 26 déc.) ----
# 21. 4 jan : dossier documentaire
add("2027-01-04", "dossier-documentaire", None, "s11", [
    cover("MÉTHODO DE L'ÉCRIT · DOSSIER", "Exploiter un dossier documentaire", "Ce que le jury reproche, ce qui paie", "Dossier", 92),
    L("LE CONSTAT DU JURY", "Des documents mal exploités", [
        "Session 2026 : documents paraphrasés sans hiérarchie, documents de l'établissement sous-exploités.",
        "Session 2025 : citer chaque document par son numéro, sans le recopier ni le paraphraser."]),
    L("ÉTAPE 1", "Lire tout le dossier une fois", [
        "Surligner par couleur : acteurs, textes, chiffres, enjeux.",
        "Repérer le contexte de l'établissement : le jury note ce que la copie oublie."], True),
    L("ÉTAPE 2", "Lire les questions, puis y revenir", [
        "Pour chaque question : noter les documents utiles et les textes à ajouter de mémoire.",
        "Répartir le temps selon les points attribués à chaque question."], True),
    L("ÉTAPE 3", "Une réponse en quatre gestes", [
        "Une phrase qui répond directement à la question.",
        "Deux ou trois arguments appuyés sur les documents (« doc. 3 »), croisés entre eux.",
        "Un texte de référence, puis un exemple ou une action concrète de CPE."], True),
    L("LES PIÈGES", "À éviter", [
        "Paraphraser le dossier sans l'exploiter.",
        "Lister sans hiérarchiser.",
        "Rester dans l'opinion, sans texte ni auteur.",
        "Oublier le rôle du CPE."]),
    L("LE RÔLE DU CPE", "Lire un dossier comme un cadre éducatif", [
        "Synthétiser des informations pour éclairer le chef d'établissement (M1).",
        "Croiser données de vie scolaire, textes et avis des acteurs avant de proposer (C3, CC10)."]),
    cta(GEN)],
    cap("📑", "Méthodo de l'écrit : exploiter un dossier documentaire", "Un dossier se lit, se croise et se cite : il ne se recopie pas.",
        ["Le constat des jurys 2025 et 2026", "Lire le dossier une fois, surligner par couleur", "Lire les questions, répartir le temps",
         "Une réponse en quatre gestes : réponse, documents, texte, exemple"],
        ["Synthétiser pour éclairer la décision du chef d'établissement (M1)", "Croiser données, textes et avis des acteurs (C3, CC10)"],
        "Paraphraser le dossier sans l'exploiter, ou lister sans hiérarchiser.",
        SAVE + " Méthode proposée par Prep'CPE d'après les rapports de jury 2025 et 2026 (education.gouv.fr) ; les formules du jury sont reformulées.",
        "Quel type de document te prend le plus de temps à exploiter ?"),
    "#methodo #ecrit #dossier #rapportdejury")

# 22. 5 jan : fiche 13 diagnostic et plan d'action
add("2027-01-05", "climat-diagnostic-plan-action", 13, "s16", [
    cover("CLIMAT SCOLAIRE · FICHE 13", "Du diagnostic au plan d'action", "Mesurer pour agir", "Climat", 100),
    L("DÉFINITION", "Une perception mesurable", [
        "La qualité de vie et de communication perçue : relations, sécurité, justice, appartenance.",
        "Elle se mesure par la perception des élèves, des personnels et des parents.",
        "Effets démontrés : réussite, bien-être, moins de violence et d'absentéisme."]),
    L("MESURER", "Des outils pour le diagnostic", [
        "Enquêtes locales de climat scolaire (élèves, personnels, parents), à répéter.",
        "Données de vie scolaire : absences, retards, punitions, passages à l'infirmerie.",
        "Parole des élèves : CVC, CVL, délégués."]),
    L("LA DÉMARCHE", "Six étapes", [
        "Diagnostic partagé",
        "Analyse en équipe",
        "Deux ou trois priorités",
        "Actions avec indicateurs",
        "Validation : CESCE, CA",
        "Évaluation : nouvelle enquête"], True),
    S("UN CAS", "30 % des élèves de 6e ne se sentent pas en sécurité", [
        "L'enquête locale le montre pour la cour et les toilettes.",
        "Approfondir : marche exploratoire avec des délégués, analyse des incidents par lieu et par horaire.",
        "Agir : surveillance repensée, zones calmes, ambassadeurs pHARe, aménagements avec la collectivité."]),
    L("LES PIÈGES", "À éviter", [
        "Réduire le climat scolaire à la discipline ou à la sécurité.",
        "Confondre bienveillance et laxisme.",
        "Agir sans diagnostic ni indicateurs.",
        "Citer un chiffre national sans date."]),
    L("LE RÔLE DU CPE", "Piloter, avec l'équipe", [
        "Piloter le diagnostic, proposer un plan, suivre les indicateurs (M6, C3).",
        "Agir sur les espaces, les temps, la sécurité (C1) et garantir une justice scolaire lisible (C2).",
        "Le climat est une stratégie d'équipe : le CPE n'en est pas le seul responsable (CC10)."]),
    fiche_cta(13, False)],
    cap("🌤️", "Climat scolaire : du diagnostic au plan d'action", "Thème central des dossiers : savoir mesurer le climat, puis construire un plan d'action.",
        ["Une définition fondée sur la perception", "Des outils : enquêtes locales, données de vie scolaire, parole des élèves",
         "Une démarche en six étapes", "Un cas : 30 % des élèves de 6e ne se sentent pas en sécurité"],
        ["Piloter le diagnostic, proposer un plan, suivre les indicateurs (M6, C3)", "Agir sur les espaces, les temps, la sécurité (C1)"],
        "Agir sans diagnostic ni indicateurs, ou citer un chiffre national sans date.", SAVE,
        "Quel indicateur suivrais-tu en premier ?"),
    "#climatscolaire #diagnostic #planaction")

# 23. 7 jan : quel auteur pour quel sujet
add("2027-01-07", "quel-auteur-quel-sujet", None, "s11", [
    cover("BIBLIOGRAPHIE 2026 · À L'ÉCRIT", "Quel auteur pour quel sujet ?", "Un tableau de révision", "Auteurs", 100),
    L("CITOYENNETÉ ET PARTICIPATION", "Rouyer, Haeberli, Bidar", [
        "Rouyer et al. : citoyenneté, engagement, délégués, socialisation.",
        "Haeberli et al. : participation des élèves, CVC et CVL, conseil de classe.",
        "Bidar et Meirieu : finalités de l'école, la participation comme méthode d'éducation."]),
    L("SANCTION, RÈGLES, CLIMAT", "Prairat, Debarbieux, Jellab", [
        "Prairat : règlement intérieur, sanction éducative, autorité.",
        "Debarbieux : punitions et sanctions, alternatives, climat scolaire.",
        "Jellab et Marsollier : bienveillance et exigence, bien-être, justice scolaire."]),
    L("HARCÈLEMENT ET BIEN-ÊTRE", "Galand, Catheline, Marsollier, Petiot", [
        "Galand : harcèlement, idées reçues, réponse collective.",
        "Catheline : dynamique de groupe, lieux, climat.",
        "Marsollier ; Petiot et Visioli : vulnérabilités, émotions, bien-être."]),
    L("INÉGALITÉS ET DIVERSITÉ", "Blanchard, Duru-Bellat, Garnier", [
        "Blanchard et Cayouette-Remblière : inégalités, orientation, éducation prioritaire.",
        "Duru-Bellat et Dubet : massification, démocratie, mixité.",
        "Garnier et al. : diversité, inclusion, laïcité, reconnaissance."]),
    L("LE MÉTIER ET LES MOTS", "Delahaye et Véran, Rayou et van Zanten", [
        "Delahaye et Véran : identité et missions du CPE, enseigner et éduquer.",
        "Rayou et van Zanten : des définitions précises pour cadrer un sujet."]),
    L("LE RÔLE DU CPE", "Comment l'employer en copie", [
        "En ouverture, en argument ou en nuance : une idée de l'auteur, jamais une citation décorative.",
        "Toujours reliée à une action et à une compétence du CPE (C2, C6, M6).",
        "Vérifier dans le livre les chiffres et les citations."]),
    cta(GEN)],
    cap("🗺️", "Quel auteur pour quel sujet ?", "Un tableau de révision des lectures de la bibliographie 2026, pour savoir quoi mobiliser en copie.",
        ["Citoyenneté et participation : Rouyer, Haeberli, Bidar", "Sanction, règles, climat : Prairat, Debarbieux, Jellab", "Harcèlement et bien-être : Galand, Catheline, Marsollier, Petiot",
         "Inégalités et diversité : Blanchard, Duru-Bellat, Garnier", "Le métier et les mots : Delahaye et Véran, Rayou et van Zanten"],
        ["Employer une idée d'auteur en ouverture, en argument ou en nuance, reliée à une action et à une compétence"],
        "Placer une citation décorative sans lien avec la problématique.",
        SAVE + " Tableau construit par Prep'CPE à partir de nos fiches de lecture : vérifier chiffres et citations dans les livres.",
        "Quel auteur mobilises-tu le plus souvent ?"),
    "#bibliographie2026 #auteurs #ecrit")

# 24. 11 jan : 5 pièges en copie
add("2027-01-11", "cinq-pieges-en-copie", None, "s13", [
    cover("COPIE · À ÉVITER", "5 pièges à éviter en copie", "Repérés dans nos fiches", "Pièges", 100),
    L("PIÈGE 1", "Confondre punition et sanction", [
        "Punition : mesure d'ordre intérieur, tous les personnels. Sanction : échelle réglementaire, chef d'établissement ou conseil de discipline.",
        "Ne pas présenter le CPE comme l'autorité qui sanctionne."]),
    L("PIÈGE 2", "Une médiation pour du harcèlement", [
        "Le harcèlement suppose un déséquilibre de pouvoir : pas de médiation entre la victime et l'auteur.",
        "Protéger la victime, recadrer l'auteur, mobiliser les témoins, suivre."]),
    L("PIÈGE 3", "Faire du CPE le seul responsable", [
        "La sécurité relève du chef d'établissement.",
        "Le climat scolaire est une stratégie d'équipe ; le CPE coordonne le volet éducatif, il ne le rédige pas seul."]),
    L("PIÈGE 4", "Promettre le secret", [
        "Face à un danger, on ne promet pas la confidentialité totale.",
        "Écouter sans enquêter, puis transmettre sans délai : information préoccupante ou signalement."]),
    L("PIÈGE 5", "Agir ou citer sans repères", [
        "Agir sans diagnostic ni indicateurs : partir de données, prévoir un bilan.",
        "Citer un chiffre sans date ou un texte dépassé : les missions relèvent de la circulaire de 2015, non de celle de 1982."]),
    L("LE RÔLE DU CPE", "Le réflexe de cadre éducatif", [
        "Distinguer règle, sanction et éducation (C2).",
        "Protéger, transmettre, travailler en équipe (CC6, CC10).",
        "Fonder son action sur des données et des textes à jour (C3)."]),
    cta(GEN)],
    cap("⚠️", "5 pièges à éviter en copie", "Cinq erreurs qui reviennent dans nos fiches, et le bon réflexe pour chacune.",
        ["Confondre punition et sanction", "Proposer une médiation pour du harcèlement", "Faire du CPE le seul responsable",
         "Promettre le secret", "Agir ou citer sans repères"],
        ["Distinguer règle, sanction et éducation (C2)", "Protéger, transmettre, travailler en équipe (CC6, CC10)"],
        "Tomber dans l'un de ces cinq pièges : relis la rubrique « Pièges à éviter » de chaque fiche.", SAVE,
        "Quel piège t'a déjà coûté des points ?"),
    "#ecrit #pieges #methodo")

# 25. 14 jan : fiche 19 démarche
add("2027-01-14", "assiduite-demarche", 19, "s10", [
    cover("ASSIDUITÉ · FICHE 19", "Absentéisme : la démarche", "Du premier appel au dialogue", "Assiduité", 100),
    L("LE CADRE", "Une obligation", [
        "L'assiduité est obligatoire pour tous les élèves (art. L. 511-1).",
        "Toute absence est signalée à la famille le jour même, qui en fait connaître le motif.",
        "Quatre demi-journées non justifiées dans le mois : dialogue, équipe éducative, personnel référent, information de l'IA-DASEN."]),
    L("COMPRENDRE", "Cinq types d'absentéisme", [
        "Perlé, lié à un mal-être, social ou familial, décrochage, de confort.",
        "Chaque type appelle une réponse : infirmier, assistant de service social, GPDS, dialogue.",
        "Le refus scolaire anxieux demande un soin, pas une sanction."]),
    L("LE PROTOCOLE", "Pas à pas", [
        "Appel à chaque heure, saisie immédiate",
        "Information des familles dans la matinée",
        "Seuils d'alerte suivis chaque semaine",
        "Rencontre avec la famille, équipe éducative, référent",
        "Si persistance : l'IA-DASEN avertit, puis convoque",
        "Bilan annuel au CA"], True),
    S("UN CAS", "Léa, 4e : six demi-journées en trois semaines", [
        "Absences justifiées « pour fatigue » ; les professeurs la voient s'isoler.",
        "Entretien avec Léa, rencontre de la famille sans posture accusatrice, infirmier, PsyEN, vérification d'un possible harcèlement.",
        "Plan d'accompagnement avec un référent et un point hebdomadaire."]),
    L("LES PIÈGES", "À éviter", [
        "Réduire l'absentéisme à un problème de discipline.",
        "Attendre la fin du trimestre pour réagir.",
        "Citer la suspension des allocations familiales : supprimée en 2013."]),
    L("LE RÔLE DU CPE", "Suivre chaque élève", [
        "Organiser le contrôle quotidien et suivre chaque élève absentéiste (M3, C5).",
        "Fixer les protocoles d'appel et de relance (C1, C4), dialoguer avec les familles (M4, CC12).",
        "Appliquer la procédure de l'article L. 131-8 (CC2)."]),
    fiche_cta(19)],
    cap("📞", "Absentéisme : la démarche, du premier appel au dialogue", "Une procédure précise est attendue dans les copies sur le suivi des élèves et la coéducation.",
        ["Le cadre : obligation d'assiduité, seuil de quatre demi-journées", "Cinq types d'absentéisme, cinq réponses", "Le protocole pas à pas",
         "Un cas : Léa, 4e"],
        ["Organiser le contrôle de l'assiduité et suivre chaque élève (M3, C5)", "Dialoguer avec les familles dès les premières absences (M4, CC12)"],
        "Réduire l'absentéisme à un problème de discipline, ou attendre la fin du trimestre pour réagir.",
        SAVE + " Seuils et textes à vérifier dans la fiche 19 avant de les citer.",
        "Quel signal d'absentéisme perlé repères-tu le plus facilement ?"),
    "#absenteisme #assiduite #coeducation")


if __name__ == "__main__":
    out = os.path.join(HERE, "posts_jan.json")
    json.dump(P, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for p in P:
        assert len(p["slides"]) == 8 and len(p["styles"]) == 8, (p["slug"], len(p["slides"]))
    covers = [p["style"] for p in P]
    print(len(P), "ok", covers)
