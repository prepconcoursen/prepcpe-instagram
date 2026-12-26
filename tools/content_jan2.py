"""Carrousels 2 au 11 janvier 2027 (posts manquants) et 15 au 29 janvier 2027 (brouillons). Écrit uniquement.
Usage : python3 tools/content_jan2.py  puis  POSTS_JSON=tools/posts_jan2.json OUT_DIR=<dossier> node tools/carrousel.js
Sources : fiches 1, 2, 4, 5, 9, 13, 16, 17, 18, 20, 22, 23, 24, 26, 27, 28, 31 du site et fiches de lecture de la bibliographie 2026."""
import json, os
from content_dec import cover, L, S, Q, A, cta, GEN, styles, TAGS, HERE
from content_jan import cap, SAVE, fiche_cta

P = []


def add(date, slug, fiche, cov, slides, caption, tags):
    i = len(P)
    P.append(dict(slug=f"{date}-{slug}", date=date, fiche=fiche, style=cov, styles=styles(cov, i + 90), slides=slides,
                  caption=caption + "\n\n" + TAGS + " " + tags, title=slug))


# ---------------- 2 janvier : 10 notions en une phrase (fiche 31) ----------------
add("2027-01-02", "dix-notions-en-une-phrase", 31, "s11", [
    cover("COPIE · FICHE 31", "10 notions en une phrase", "Des définitions prêtes pour l'introduction", "Définir", 100),
    L("1 · AUTORITÉ", "Et sanction éducative", [
        "Autorité : pouvoir reconnu comme légitime, qui obtient l'obéissance sans force ni persuasion (Arendt, Robbes, Prairat).",
        "Sanction éducative : réponse à un manquement qui s'adresse à un sujet responsable, porte sur un acte, vise la réparation et la réintégration (Prairat)."]),
    L("2 · CLIMAT SCOLAIRE", "Et microviolences", [
        "Climat scolaire : qualité de vie et de relations perçue dans l'établissement (Debarbieux, Cohen).",
        "Microviolences : la répétition de petits faits pèse le plus lourd dans la violence vécue (Debarbieux)."]),
    L("3 · DÉCROCHAGE", "Et inclusion", [
        "Décrochage : processus de désengagement qui aboutit à une sortie sans diplôme (Bernard et Michaut).",
        "Inclusion : l'école s'adapte à chaque élève, alors que dans l'intégration c'est l'élève qui s'adapte (Ebersold)."]),
    L("4 · MÉRITOCRATIE", "Et reproduction sociale", [
        "Égalité des chances, méritocratie : égalité d'accès aux positions selon le mérite, critiquée car elle légitime les inégalités (Dubet, Duru-Bellat).",
        "Reproduction sociale : l'école transforme des inégalités sociales en inégalités scolaires par le capital culturel (Bourdieu et Passeron)."]),
    L("5 · COÉDUCATION", "Et participation", [
        "Coéducation : partage de la responsabilité éducative entre l'école et les familles (Auduc, Périer).",
        "Participation : prise de part réelle des élèves aux décisions qui les concernent (Bozec, Haeberli, Condette)."]),
    L("LE RÔLE DU CPE", "Une définition, un usage en EPLE", [
        "Une référence, c'est un auteur, une idée et un usage en établissement : jamais un catalogue.",
        "Relier chaque notion à une action et à une compétence (CC3, CC14, C2, C3).",
        "Vérifier l'auteur dans l'onglet Bibliographie avant de l'attribuer."]),
    fiche_cta(31)],
    cap("📚", "10 notions en une phrase", "Une notion bien définie en introduction structure toute la copie. Voici dix définitions utilisables à l'écrit.",
        ["Autorité et sanction éducative", "Climat scolaire et microviolences", "Décrochage et inclusion",
         "Méritocratie et reproduction sociale", "Coéducation et participation"],
        ["Relier chaque notion à une action en EPLE et à une compétence (CC3, C2, C3)", "Se former et s'appuyer sur la recherche (CC14)"],
        "Citer un auteur sans expliquer son idée, ou lui attribuer la thèse d'un autre.", SAVE,
        "Quelle notion te résiste le plus à définir ?"),
    "#notions #definir #ecrit")

# ---------------- 3 janvier : quiz ----------------
add("2027-01-03", "quiz-metier-et-instances", None, "s9", [
    cover("QUIZ DU DIMANCHE", "3 questions, 3 fiches", "Le métier, le projet, les instances", "Quiz", 100),
    Q("Combien de rendez-vous de carrière jalonnent la carrière d'un CPE ?",
      ["Un seul, à mi-carrière", "Cinq, un tous les cinq ans", "Trois"]),
    A("C", "Trois rendez-vous", [
        "2e année du 6e échelon, 8e échelon, 2e année du 9e échelon (fiche 1).",
        "Le référentiel de 2013 sert de grille pour préparer ces rendez-vous (CC14)."]),
    Q("Le contrat d'objectifs conclu avec le recteur est une obligation…",
      ["De résultats chiffrés", "De moyens", "D'évaluation individuelle"]),
    A("B", "Une obligation de moyens", [
        "Pas de résultats garantis : le CA approuve le contrat (fiche 5).",
        "Le CPE nourrit le volet éducatif du projet qu'il sert (C3, M1)."]),
    Q("Au conseil de discipline, la place du CPE est…",
      ["Un CPE y est membre de droit", "Il y siège seulement s'il a signalé les faits", "Il y est seulement témoin"]),
    A("A", "Un CPE membre de droit", [
        "Le conseil de discipline compte 14 membres (13 sans adjoint), présidé par le chef d'établissement (fiche 4).",
        "Le CPE n'y préside pas : à l'écrit, évite de le présenter comme l'autorité qui sanctionne (C2)."]),
    cta(GEN)],
    "🧠 Quiz du dimanche : 3 questions, 3 fiches\n\nTeste tes bases : combien de rendez-vous de carrière, quelle nature pour le contrat d'objectifs, quelle place pour le CPE au conseil de discipline ?\n\n🎯 Le rôle du CPE\n• Chaque réponse est reliée à une compétence : carrière (CC14), volet éducatif (C3), règles de droit (C2)\n\n📌 Fiches 1, 4 et 5 sur Prep'CPE. Toutes celles et ceux qui préparent le concours, enregistrez ce post pour vos révisions.\n\n💬 Combien de bonnes réponses ? Dis-le en commentaire.\n\n👉 Lien en bio.",
    "#quiz #dimanche")

# ---------------- 4 janvier : le conseil d'administration (fiche 4) ----------------
add("2027-01-04", "conseil-administration", 4, "s12", [
    cover("EPLE · FICHE 4", "Le conseil d'administration", "Qui y siège, ce qu'il décide", "CA", 100),
    L("QUI SIÈGE", "Un conseil tripartite", [
        "Un tiers de membres de droit : administration, collectivités, personnalités qualifiées.",
        "Un tiers de représentants des personnels.",
        "Un tiers de représentants des parents et des élèves.",
        "30 membres en lycée et en collège de plus de 600 élèves (ou avec SEGPA), 24 dans les autres collèges et en EREA."]),
    L("CE QU'IL DÉCIDE", "L'organe délibérant", [
        "Il adopte le projet d'établissement, le règlement intérieur, le budget, l'organisation pédagogique et les conventions.",
        "Il se réunit au moins trois fois par an.",
        "Il approuve le contrat d'objectifs et reçoit le bilan annuel."]),
    L("QUI DÉCIDE ?", "Deux autorités, un chef", [
        "L'EPLE a deux autorités de rattachement : l'État et la collectivité territoriale.",
        "Le chef d'établissement est à la fois représentant de l'État et organe exécutif : il préside, il exécute les délibérations.",
        "Le CA délibère, il ne gère pas au quotidien."]),
    L("À CÔTÉ DU CA", "Le bon réflexe", [
        "Quelle instance décide, laquelle est consultée, laquelle suit ?",
        "Exemple : le CA adopte le règlement intérieur, le CVL est consulté, la commission éducative suit un élève.",
        "Le conseil pédagogique prépare la partie pédagogique du projet, le CESCE le volet santé et citoyenneté."]),
    L("PIÈGES", "À éviter en copie", [
        "Confondre le CA, qui délibère, et le conseil pédagogique, qui propose.",
        "Écrire que le CPE préside une instance.",
        "Oublier que le CVL est réuni avant chaque CA.",
        "Oublier l'obligation de discrétion des membres."]),
    L("LE RÔLE DU CPE", "Préparer et porter", [
        "Préparer avec le chef d'établissement les dossiers éducatifs présentés au CA (M1).",
        "Faire vivre le CESCE et porter les projets éducatifs devant le CA (C3).",
        "Peut être élu au CA au titre des personnels ; connaître chaque instance (CC11)."]),
    fiche_cta(4)],
    cap("🏛️", "Le conseil d'administration de l'EPLE", "Instance centrale de l'établissement, souvent citée en copie : voici l'essentiel à maîtriser.",
        ["Une composition tripartite", "Ce que le CA adopte et approuve", "Deux autorités de rattachement, un chef d'établissement", "Qui décide, qui est consulté, qui suit"],
        ["Préparer les dossiers éducatifs avec le chef d'établissement (M1)", "Porter les projets éducatifs devant le CA (C3)"],
        "Écrire que le CPE préside le CA ou confondre CA et conseil pédagogique.", SAVE,
        "Quelle instance confonds-tu le plus souvent ?"),
    "#eple #conseiladministration #instances")

# ---------------- 5 janvier : Blanchard recentré ----------------
add("2027-01-05", "biblio-blanchard-effets-etablissement", 23, "s16", [
    cover("BIBLIOGRAPHIE 2026", "Sociologie de l'école", "Blanchard et Cayouette-Remblière, La Découverte, 2016", "Lire", 100),
    L("L'OUVRAGE", "Une synthèse sur les inégalités", [
        "Pas une enquête nouvelle : des résultats établis sur la production des inégalités scolaires.",
        "Pour les auteures, le monde social n'est pas déterminé : on peut agir sur ce qui se joue à l'école."]),
    L("DEUX EFFETS", "Primaires et secondaires", [
        "Effets primaires : les écarts de résultats scolaires selon l'origine sociale.",
        "Effets secondaires : à résultats égaux, des choix d'orientation différents selon le milieu (information, aspirations, autocensure).",
        "L'orientation est un moment clé de production des inégalités."]),
    L("PLUSIEURS NIVEAUX", "Établissement, classe, enseignant", [
        "Les inégalités ne viennent pas que de la famille : l'établissement, la classe et l'enseignant jouent aussi.",
        "L'effet établissement tient au climat, à la direction, à l'équipe (voir aussi la fiche 31).",
        "Un établissement peut renforcer ou atténuer les écarts."]),
    L("DES PÉDAGOGIES INVISIBLES", "Quand les codes restent implicites", [
        "Des attentes non dites avantagent les élèves qui maîtrisent déjà les codes de l'école.",
        "D'où l'intérêt de rendre explicites les règles, les méthodes et les attendus.",
        "À vérifier dans le livre avant de citer le terme."]),
    L("LES POLITIQUES", "Effets décevants, pas de fatalisme", [
        "Éducation prioritaire : résultats décevants et risque de stigmatisation, à relativiser.",
        "Carte scolaire : une ghettoïsation relative des établissements les plus défavorisés."]),
    L("LE RÔLE DU CPE", "Agir sur ce qui dépend de lui", [
        "Repérer l'autocensure à l'orientation et accompagner élèves et familles (M3, M4, CC5).",
        "Rendre explicites les règles et les attentes de la vie scolaire (C2, CC4).",
        "Travailler avec le PsyEN : le CPE n'est pas conseiller d'orientation."]),
    fiche_cta(23)],
    cap("🔎", "Bibliographie 2026 : Sociologie de l'école", "Une lecture de la synthèse de Marianne Blanchard et Joanie Cayouette-Remblière (La Découverte, 2016), centrée sur ce qui sert en copie.",
        ["Effets primaires et effets secondaires", "Effet établissement, effet classe, effet enseignant", "Des pédagogies invisibles", "Éducation prioritaire et carte scolaire"],
        ["Repérer l'autocensure à l'orientation (M3, CC5)", "Rendre explicites règles et attentes (C2, CC4)"],
        "Conclure au fatalisme : pour les auteures, le monde social n'est pas déterminé.",
        SAVE + " Fiche de lecture construite par Prep'CPE : à vérifier dans le livre.",
        "Où as-tu observé de l'autocensure à l'orientation ?"),
    "#bibliographie2026 #blanchard #sociologie")

# ---------------- 6 janvier : parcours citoyen (fiche 9) ----------------
add("2027-01-06", "parcours-citoyen-engagement", 9, "s10", [
    cover("CITOYENNETÉ · FICHE 9", "Le parcours citoyen", "Savoirs, engagement et valorisation", "Parcours", 100),
    L("LE PARCOURS CITOYEN", "De l'élémentaire à la terminale", [
        "Il articule l'EMC, l'éducation aux médias et à l'information, la participation aux instances et l'engagement associatif.",
        "Il comprend journées commémoratives, actions de mémoire, de défense et de sécurité.",
        "Les programmes d'EMC ont été rénovés en 2024 (mise en œuvre progressive)."]),
    L("LES TEMPS FORTS", "Au fil de l'année", [
        "Semaines de l'engagement.",
        "Semaine de la démocratie scolaire, la sixième semaine après la rentrée.",
        "Mise en place des instances, journées commémoratives, bilan au CA."]),
    L("LA RECHERCHE", "Le cours ne suffit pas", [
        "Bozec (CNESCO, 2016) : le cours améliore les connaissances, pas automatiquement les attitudes.",
        "Un climat ouvert, des pédagogies actives et la participation ont des effets positifs, surtout chez les élèves de milieux défavorisés.",
        "Haeberli, Pagoni et Maulini : participation réelle ou alibi ?"]),
    L("UN CONSTAT", "Rendre le parcours lisible", [
        "La Cour des comptes (octobre 2021) juge le parcours citoyen peu lisible et peu évalué.",
        "Le SNU : extinction annoncée le 19 septembre 2025, effective au 1er janvier 2026. Ne plus le présenter comme en vigueur."]),
    L("VALORISER", "L'engagement des élèves", [
        "Au collège : domaine 3 du socle commun, formation de la personne et du citoyen.",
        "Au lycée : bulletin, bilan et Parcoursup.",
        "La citoyenneté concerne tous les élèves, pas seulement les élus."]),
    L("LE RÔLE DU CPE", "Faire vivre le parcours", [
        "Animer les temps forts, former les élus, faire vivre les instances (M2, C6).",
        "Relier chaque action aux valeurs de la République (CC1) et valoriser l'engagement (C7).",
        "Construire avec les professeurs d'EMC et le documentaliste (C8)."]),
    fiche_cta(9)],
    cap("🗳️", "Le parcours citoyen", "Un parcours qui ne se réduit pas à des élections : ce qu'il contient, ce que dit la recherche, comment valoriser l'engagement.",
        ["Le contenu du parcours citoyen et les temps forts", "Ce que montrent Bozec et la Cour des comptes", "La valorisation de l'engagement", "Un point d'actualité : le SNU n'est plus en vigueur"],
        ["Animer les temps forts et former les élus (M2, C6)", "Valoriser l'engagement dans le parcours (C7)"],
        "Réduire la citoyenneté à des élections, ou présenter le SNU comme actuel.", SAVE,
        "Quel temps fort citoyen as-tu vu fonctionner ?"),
    "#citoyennete #parcourscitoyen #emc")

# ---------------- 8 janvier : référentiel, citer en copie ----------------
add("2027-01-08", "referentiel-citer-en-copie", 2, "s15", [
    cover("COPIE · FICHE 2", "Citer le référentiel en copie", "Du code de compétence à l'exemple concret", "Citer", 100),
    L("LA RÈGLE", "Un code, un intitulé court, une action", [
        "Ne pas réciter la liste : choisir une ou deux compétences qui servent l'argument.",
        "Formule type : « le CPE (C2) garantit le respect du règlement intérieur, par exemple en... ».",
        "Référentiel du 1er juillet 2013 : 14 compétences communes (CC) et 8 spécifiques (C)."]),
    L("COMPÉTENCES COMMUNES", "CC1 à CC5", [
        "CC1 valeurs de la République : projet laïcité, journée du 9 décembre.",
        "CC2 cadre réglementaire : respect du contradictoire en procédure disciplinaire.",
        "CC3 connaître les élèves : repérer les besoins d'un élève.",
        "CC4 diversité : accueillir un élève à besoins éducatifs particuliers.",
        "CC5 parcours : entretiens d'orientation avec le professeur principal et le PsyEN."]),
    L("COMPÉTENCES COMMUNES", "CC6 à CC14, repères utiles", [
        "CC6 éthique : signalement d'un enfant en danger, discrétion professionnelle.",
        "CC10 équipe, CC12 parents, CC13 partenaires : travail avec les professeurs principaux, café des parents, conventions.",
        "CC14 développement professionnel : formation continue, analyse de pratiques."]),
    L("COMPÉTENCES SPÉCIFIQUES", "C1 à C4", [
        "C1 organiser les conditions de vie des élèves : sécurité, espaces, internat.",
        "C2 respect des règles de vie et de droit : règlement intérieur, punitions et sanctions.",
        "C3 impulser le volet éducatif : diagnostic, CESCE, actions de prévention.",
        "C4 animer l'équipe de vie scolaire : AED, emploi du temps, réunions."]),
    L("COMPÉTENCES SPÉCIFIQUES", "C5 à C8", [
        "C5 accompagner le parcours : suivi individuel, assiduité, décrochage.",
        "C6 citoyenneté participative : élections, formation des délégués, CVL.",
        "C7 construire les parcours : Avenir, citoyen, santé.",
        "C8 équipe pédagogique : co-intervention, heures de vie de classe."]),
    L("LE RÔLE DU CPE", "Relier chaque compétence à une mission", [
        "Les codes M1 à M7 relient chaque compétence à la circulaire de 2015.",
        "Cite le texte (arrêté de 2013, circulaire de 2015), puis l'exemple.",
        "Le référentiel sert aussi à préparer ses rendez-vous de carrière (CC14)."]),
    fiche_cta(2)],
    cap("🧩", "Citer le référentiel de compétences en copie", "Le référentiel de 2013 ne se récite pas : il se cite avec un exemple concret.",
        ["La formule : code, intitulé court, action", "CC1 à CC14 : un exemple pour chacune", "C1 à C8 : les compétences spécifiques du CPE", "Relier compétences et missions M1 à M7"],
        ["Relier chaque compétence à une action concrète et à une mission", "Utiliser le référentiel pour analyser sa pratique (CC14)"],
        "Réciter la liste sans l'appuyer sur un exemple ni sur le bon texte.", SAVE,
        "Quelle compétence cites-tu le moins ?"),
    "#referentiel #competences #ecrit")

# ---------------- 11 janvier : bilan des deux semaines ----------------
add("2027-01-11", "bilan-deux-semaines", None, "s9", [
    cover("BILAN · 27 DÉC.–10 JANV.", "Deux semaines de révisions", "Ce que tu as vu, ce que tu retiens", "Bilan", 100),
    L("LECTURES", "Cinq ouvrages de la bibliographie 2026", [
        "Haeberli et al. : la participation des élèves.",
        "Garnier et al. : sociétés inclusives. Rayou et van Zanten : 100 mots de l'éducation.",
        "Rouyer et al. : éducation et citoyenneté. Blanchard et Cayouette-Remblière : sociologie de l'école."]),
    L("TEXTES ET MÉTIER", "Les repères à maîtriser", [
        "Six repères de fin d'année, puis le référentiel de 2013 cité avec un exemple.",
        "Le conseil d'administration : composition, rôle, pièges.",
        "Le parcours citoyen et la valorisation de l'engagement."]),
    L("LA MÉTHODE", "Pour écrire", [
        "Dix notions en une phrase pour l'introduction.",
        "Quel auteur pour quel sujet : un tableau de révision.",
        "Cinq pièges à éviter en copie."]),
    L("DEUX QUIZ", "Pour te tester", [
        "Le métier, le projet, les instances (3 janvier).",
        "Les lectures de la bibliographie (10 janvier).",
        "Refais-les sans regarder, puis compare avec les fiches."]),
    L("LA SEMAINE À VENIR", "Du 12 au 18 janvier", [
        "Volet éducatif du projet d'établissement (12 janvier).",
        "Conseil de classe et rôle du CPE (13 janvier).",
        "Absentéisme : la démarche (14 janvier)."]),
    L("LE RÔLE DU CPE", "Un fil rouge", [
        "Chaque notion retenue doit conduire à une action en établissement.",
        "Cite le texte, nomme la compétence, donne un exemple.",
        "Un bilan hebdomadaire de tes fiches vaut mieux qu'une longue séance."]),
    cta(GEN)],
    cap("📆", "Bilan : deux semaines de révisions", "Un bilan des posts du 27 décembre au 10 janvier, pour faire le point avant la semaine suivante.",
        ["Les lectures de la bibliographie 2026", "Les textes et le métier", "La méthode pour écrire", "Les deux quiz"],
        ["Chaque notion retenue doit conduire à une action en établissement", "Citer le texte, nommer la compétence, donner un exemple"],
        "Réviser en accumulant des fiches sans les relier à des actions de terrain.", SAVE,
        "Quelle fiche vas-tu reprendre cette semaine ?"),
    "#bilan #revisions #ecrit")


# =============== BROUILLONS 15 AU 29 JANVIER (sujets types, écrit uniquement) ===============
def sujet(date, slug, fiche, cov, kicker, title, note, sticker, enonce, definir, probleme, plan, refs, role, caption, tags):
    add(date, slug, fiche, cov, [
        cover(kicker, title, note, sticker, 100),
        S("LE SUJET", "Sujet d'entraînement", [enonce, "Par où commencer ?"]),
        L("1 · DÉFINIR", definir[0], definir[1]),
        L("2 · PROBLÉMATISER", probleme[0], probleme[1]),
        L("3 · LE PLAN", "Trois parties", plan, True),
        L("4 · LES RÉFÉRENCES", "À mobiliser", refs),
        L("LE RÔLE DU CPE", role[0], role[1]),
        fiche_cta(fiche)], caption, tags)


sujet("2027-01-15", "sujet-climat-scolaire", 13, "s12", "SUJET TYPE · FICHE 13", "Améliorer le climat scolaire", "Un sujet traité de A à Z", "Sujet",
      "Comment le CPE peut-il contribuer à améliorer le climat scolaire d'un établissement ?",
      ("Les notions", ["Climat scolaire : qualité de vie et de relations perçue par les élèves, les personnels et les parents (Debarbieux, Cohen).",
                       "Il se mesure par la perception, pas seulement par les incidents.",
                       "À situer : sept facteurs d'action retenus par le ministère."]),
      ("Une question à poser", ["Comment passer d'un climat subi à une stratégie d'équipe, fondée sur un diagnostic ?",
                                "Le CPE y contribue sans en être le seul responsable."]),
      ["Comprendre : perception, sept facteurs, microviolences.", "Agir : diagnostic, plan de prévention, justice scolaire, vie scolaire.",
       "Évaluer et nuancer : indicateurs, bienveillance et exigence, stratégie d'équipe."],
      ["Debarbieux, rapport de 2012 : microviolences répétées, communauté d'adultes.", "Cohen (2006) : le climat conditionne l'apprentissage.",
       "Jellab et Marsollier (2018) : bienveillance n'est pas laxisme.", "Romano (2016) : le cadre matériel pèse sur le bien-être."],
      ("Coordonner, pas porter seul", ["Impulser le volet éducatif et le diagnostic (C3), faire respecter les règles (C2).",
                                       "Animer une vie scolaire qui contribue au climat (C4, M6).",
                                       "Le plan de prévention est annexé au projet d'établissement."]),
      cap("🌤️", "Sujet type : améliorer le climat scolaire", "Un sujet d'entraînement traité en quatre étapes : définir, problématiser, planifier, référencer.",
          ["Définir le climat scolaire", "Une problématique qui évite le catalogue", "Un plan en trois parties", "Les références à mobiliser"],
          ["Coordonner le volet éducatif et le diagnostic (C3)", "Faire de la vie scolaire un levier du climat (C4, M6)"],
          "Faire du CPE le seul responsable du climat scolaire.", SAVE, "Quel indicateur choisirais-tu pour mesurer le climat ?"),
      "#climatscolaire #sujetcpe #ecrit")

sujet("2027-01-16", "sujet-sanction-et-education", 16, "s9", "SUJET TYPE · FICHES 16 ET 17", "Sanctionner pour éduquer", "Règle de droit et finalité éducative", "Sujet",
      "En quoi la sanction peut-elle être éducative ? Quel rôle pour le CPE ?",
      ("Les notions", ["Punition : mesure d'ordre intérieur pour les manquements mineurs, tout personnel peut en prononcer.",
                       "Sanction : réponse à une atteinte aux personnes ou aux biens, du ressort du chef d'établissement ou du conseil de discipline.",
                       "Éducative : qui vise la compréhension de la règle et la réparation (Prairat)."]),
      ("Une question à poser", ["Comment une sanction garde-t-elle un sens éducatif sans cesser d'être juridique ?",
                                "Deux logiques à tenir ensemble : le droit et l'éducation."]),
      ["Un cadre de droit : légalité, contradictoire, proportionnalité, individualisation, motivation.",
       "Une finalité éducative : finalités et principes de la sanction (Prairat).",
       "Des alternatives : commission éducative, mesure de responsabilisation, discipline positive."],
      ["Prairat (2021) : trois finalités, quatre principes.", "Debarbieux (2022) : l'impasse de la punition, six alternatives.",
       "Jellab et Marsollier (2018) : exigence et bienveillance.", "Hue (2014) : médiation et démarches réparatrices."],
      ("Éduquer dans le cadre du droit", ["Garantir les règles de vie et de droit (C2), ne pas se présenter comme l'autorité qui sanctionne.",
                                          "Suivre l'élève après la sanction (C5), mobiliser la commission éducative.",
                                          "Préparer les dossiers de procédure avec le chef d'établissement."]),
      cap("⚖️", "Sujet type : la sanction peut-elle être éducative ?", "Un sujet d'entraînement sur la sanction, avec problématique, plan et références.",
          ["Distinguer punition et sanction", "Une problématique entre droit et éducation", "Un plan en trois parties", "Les auteurs à mobiliser"],
          ["Garantir les règles de vie et de droit (C2)", "Assurer le suivi après la sanction (C5)"],
          "Présenter la commission éducative comme une instance de sanction.", SAVE, "Quelle alternative à la punition t'inspire le plus ?"),
      "#sanction #reglement #sujetcpe")

# 17 janvier : quiz
add("2027-01-17", "quiz-alternatives-et-citoyennete", None, "s15", [
    cover("QUIZ DU DIMANCHE", "3 questions, 3 lectures", "Alternatives, citoyenneté, cyberviolence", "Quiz", 100),
    Q("Parmi ces approches, laquelle fait partie des six alternatives à la punition présentées par Debarbieux ?",
      ["Les cercles restauratifs", "Le retrait de points collectif", "L'exclusion de cours systématique"]),
    A("A", "Les cercles restauratifs", [
        "Debarbieux (dir.), L'impasse de la punition à l'école (2022) : discipline positive, justice restaurative, cercles restauratifs, etc.",
        "Le CPE les propose en alternative à l'exclusion répétée (C2, M6)."]),
    Q("Selon la Cour des comptes (octobre 2021), le parcours citoyen est…",
      ["Un parcours très bien évalué", "Obligatoire dans tous les lycées", "Peu lisible et peu évalué"]),
    A("C", "Peu lisible et peu évalué", [
        "Rapport La formation à la citoyenneté (fiche 9).",
        "Le CPE rend le parcours lisible et valorise l'engagement (M2, C7)."]),
    Q("Selon Catherine Blaya (2025), la cyberviolence est souvent liée…",
      ["À des inconnus sans lien avec l'école", "Aux relations de l'établissement", "Uniquement aux jeux vidéo en ligne"]),
    A("B", "Aux relations de l'établissement", [
        "Elle prolonge souvent le harcèlement vécu à l'école (fiche 28).",
        "L'établissement agit dès qu'il existe un lien avec la scolarité (M6, C2)."]),
    cta(GEN)],
    "🧠 Quiz du dimanche : 3 questions, 3 lectures\n\nTeste-toi : une alternative à la punition (Debarbieux), le constat de la Cour des comptes sur le parcours citoyen, la cyberviolence selon Catherine Blaya.\n\n🎯 Le rôle du CPE\n• Chaque réponse est reliée à une mission : règles de droit (C2), citoyenneté (M2), climat (M6)\n\n📌 Toutes celles et ceux qui préparent le concours, enregistrez ce post pour vos révisions. Réponses à vérifier dans les ouvrages et les fiches 9, 16 et 28.\n\n💬 Combien de bonnes réponses ? Dis-le en commentaire.\n\n👉 Lien en bio.",
    "#quiz #dimanche")

sujet("2027-01-18", "sujet-decrochage", 20, "s7", "SUJET TYPE · FICHE 20", "Prévenir le décrochage", "Un processus, pas un événement", "Sujet",
      "Comment le CPE contribue-t-il à prévenir le décrochage scolaire ?",
      ("Les notions", ["Décrochage : processus de désengagement qui aboutit à une sortie sans diplôme (Bernard et Michaut).",
                       "Prévention (avant), intervention (pendant), remédiation (raccrochage).",
                       "Obligation de formation de 16 à 18 ans, loi du 26 juillet 2019."]),
      ("Une question à poser", ["Comment repérer tôt un processus multifactoriel sans le réduire à un problème de l'élève ?",
                                "Le décrochage se prépare dès le collège."]),
      ["Comprendre : un processus scolaire, familial, social, de santé et de climat.",
       "Agir : repérer, GPDS, référent décrochage, suivi de l'assiduité, dialogue avec les familles.",
       "Raccrocher : droit au retour en formation, missions locales, continuité de l'accompagnement."],
      ["Bernard et Michaut (2016) : les motifs révèlent l'expérience scolaire ; un tiers sans proposition après la sortie.", "Debarbieux : le climat est un facteur du décrochage.",
       "Duru-Bellat et Dubet (2020) : la compétition produit des perdants qui se retirent.", "Durovic et Duvoux (2024) : les inégalités de diplôme pèsent sur l'insertion."],
      ("Repérer et accompagner", ["Suivre l'assiduité et alerter dès les premiers signes (M3, C5).",
                                  "Participer au GPDS avec le référent décrochage, associer les familles (M4, CC12).",
                                  "Ne pas se contenter de signaler : accompagner."]),
      cap("🧭", "Sujet type : prévenir le décrochage", "Un sujet d'entraînement sur le décrochage : notions, problématique, plan et références.",
          ["Le décrochage comme processus", "Prévenir, intervenir, remédier", "Un plan en trois parties", "Les travaux de Bernard et Michaut"],
          ["Suivre l'assiduité et alerter tôt (M3, C5)", "Participer au GPDS et associer les familles (M4, CC12)"],
          "Voir le décrochage comme un problème du seul élève ou de sa famille.", SAVE, "À quel âge repères-tu les premiers signes ?"),
      "#decrochage #sujetcpe #ecrit")

# 19 janvier : accroches sourcées
add("2027-01-19", "accroches-sourcees", None, "s16", [
    cover("INTRODUCTION · ACCROCHES", "Ouvrir avec un chiffre sourcé", "Quatre accroches datées", "Accroche", 100),
    L("LA RÈGLE", "Date, source, périmètre", [
        "Un chiffre cité sans date est un piège classique.",
        "Toujours : le chiffre, l'année, l'organisme, le public concerné.",
        "Puis une phrase qui relie le chiffre à la problématique."]),
    L("CLIMAT SCOLAIRE", "Se sentir bien à l'école", [
        "93 % des collégiens déclarent se sentir bien dans leur collège (enquête DEPP 2022), 91 % des lycéens dans leur lycée (enquête 2023).",
        "Phrase possible : « Une majorité d'élèves va bien, mais une minorité cumule victimations et mal-être. »"]),
    L("ÉCOLE INCLUSIVE", "Handicap et accompagnement", [
        "Environ 550 000 élèves en situation de handicap en milieu ordinaire et environ 140 000 AESH (rentrée 2025, ministère).",
        "Phrase possible : « L'inclusion concerne désormais une part importante des classes. »"]),
    L("ORIENTATION ET GENRE", "Des écarts qui persistent", [
        "Environ 40 % de filles parmi les élèves suivant les mathématiques en terminale.",
        "Phrase possible : « L'orientation reproduit des écarts sociaux et de genre. »"]),
    L("SANCTION", "La punition à l'école", [
        "Environ deux élèves sur trois sont punis au cours de leur scolarité (Debarbieux, 2022).",
        "Phrase possible : « La punition est massive, mais elle ne suffit pas à éduquer. »"]),
    L("LE RÔLE DU CPE", "Un chiffre n'est pas une action", [
        "Relier le chiffre à ce que le CPE met en place : diagnostic, suivi, prévention (C3, C5).",
        "Citer le chiffre avec prudence : « selon », « environ ».",
        "Vérifier la dernière publication de la DEPP avant l'examen."]),
    fiche_cta(13)],
    cap("📊", "Ouvrir une introduction avec un chiffre sourcé", "Quatre accroches issues de nos fiches, avec date, source et phrase de liaison.",
        ["Climat scolaire : 93 % et 91 % (DEPP)", "École inclusive : 550 000 élèves, 140 000 AESH", "Orientation et genre : environ 40 % de filles en mathématiques", "Sanction : deux élèves sur trois punis (Debarbieux)"],
        ["Relier le chiffre à une action du CPE (C3, C5)", "Citer avec prudence : selon, environ, date et source"],
        "Citer un chiffre national sans date ni source.", SAVE + " Chiffres à vérifier dans les dernières publications avant de les citer.",
        "Quelle accroche utiliserais-tu pour ton introduction ?"),
    "#introduction #chiffres #ecrit")

sujet("2027-01-20", "sujet-ecole-inclusive", 22, "s11", "SUJET TYPE · FICHE 22", "L'école inclusive", "Quand l'école s'adapte", "Sujet",
      "L'école inclusive : quel rôle pour le CPE ?",
      ("Les notions", ["Inclusion : l'école s'adapte à chaque élève ; dans l'intégration, c'est l'élève qui s'adapte (Ebersold).",
                       "Principe : le service public veille à la scolarisation inclusive de tous les enfants (L. 111-1, loi du 8 juillet 2013).",
                       "Loi du 11 février 2005 : droit à la scolarisation en milieu ordinaire."]),
      ("Une question à poser", ["Comment l'établissement peut-il s'adapter à chaque élève sans que la vie scolaire pose de diagnostic ?",
                                "L'inclusion transforme l'école entière."]),
      ["Un cadre : droit à la scolarisation, PAS, PIAL, AESH.",
       "Une vie scolaire qui s'adapte : accueil, aménagements, repérage, alerte.",
       "Des nuances : PAP, PAI, PPRE, PPS, confidentialité, inclusion partagée."],
      ["Garnier, Derouet et Malet (2020) : l'inclusion transforme l'école entière.", "Bacqué et Metz (2021) : l'élève hors cadre ou le cadre qui peine ?",
       "Marsollier (2023) : l'attention aux vulnérabilités.", "Ebersold : intégration contre inclusion."],
      ("Repérer, alerter, adapter", ["Le CPE ne pose aucun diagnostic : il repère, alerte, adapte la vie scolaire (M3, CC4).",
                                     "Participer aux équipes de suivi avec le chef d'établissement et les enseignants (C8).",
                                     "Respecter la confidentialité des informations médicales."]),
      cap("🧩", "Sujet type : l'école inclusive", "Un sujet d'entraînement sur l'école inclusive, avec notions, problématique, plan et références.",
          ["Intégration, inclusion : la distinction d'Ebersold", "Un plan en trois parties", "Les ouvrages de la bibliographie 2026", "Le rôle du CPE sans diagnostic"],
          ["Repérer, alerter et adapter la vie scolaire (M3, CC4)", "Participer aux équipes de suivi (C8)"],
          "Confondre PAP, PAI, PPRE et PPS, ou attribuer l'AESH par décision du CPE.", SAVE, "Quel aménagement de vie scolaire t'a marqué ?"),
      "#ecoleinclusive #sujetcpe #ecrit")

sujet("2027-01-21", "sujet-orientation-inegalites", 23, "s13", "SUJET TYPE · FICHE 23", "L'orientation reproduit-elle les inégalités ?", "Un sujet classique de sociologie", "Sujet",
      "L'orientation contribue-t-elle à reproduire les inégalités scolaires ? Quel rôle pour le CPE ?",
      ("Les notions", ["Orientation : processus d'information, de choix et de décision de l'élève (éducation à l'orientation de la 5e à la terminale).",
                       "Reproduction sociale : l'école transforme des inégalités sociales en inégalités scolaires (Bourdieu et Passeron).",
                       "Ne pas confondre inégalités sociales et inégalités scolaires."]),
      ("Une question à poser", ["Comment garantir un choix libre quand l'autocensure et les stratégies familiales pèsent sur les vœux ?"]),
      ["Un moment clé : écarts de résultats, autocensure, stratégies des familles favorisées.",
       "Une procédure encadrée : intentions, avis, décision du chef d'établissement, appel.",
       "Des leviers : parcours Avenir, information, accompagnement des familles."],
      ["Blanchard et Cayouette-Remblière (2016) : l'orientation produit des inégalités.", "Duru-Bellat : autocensure, choix selon le sexe et le milieu.",
       "van Zanten : familles favorisées et stratégies d'orientation.", "Durovic et Duvoux (2024) : jeunesses inégales face à l'insertion."],
      ("Accompagner sans orienter seul", ["Accompagner élèves et familles avec le PsyEN, qui reste le conseiller d'orientation (CC5, M3).",
                                          "Vérifier l'égalité de traitement dans les décisions et les stages (CC4).",
                                          "Coordonner l'éducation à l'orientation avec le professeur principal (C7)."]),
      cap("🧭", "Sujet type : orientation et inégalités", "Un sujet d'entraînement sur l'orientation et les inégalités scolaires.",
          ["Définir orientation et reproduction sociale", "Un plan en trois parties", "Les sociologues à mobiliser", "Ce que fait le CPE sans se substituer au PsyEN"],
          ["Accompagner élèves et familles avec le PsyEN (CC5, M3)", "Coordonner l'éducation à l'orientation (C7)"],
          "Présenter le CPE comme conseiller d'orientation, ou confondre information (Région) et orientation (État).", SAVE,
          "Quel sujet d'orientation t'inquiète le plus ?"),
      "#orientation #inegalites #sujetcpe")

sujet("2027-01-22", "sujet-coeducation", 24, "s10", "SUJET TYPE · FICHE 24", "La coéducation avec les familles", "Construire la confiance", "Sujet",
      "Comment le CPE peut-il construire une relation de confiance avec les familles ?",
      ("Les notions", ["Coéducation : partage de la responsabilité éducative entre l'école et les familles (Auduc, Périer).",
                       "Les parents sont membres de la communauté éducative (L. 111-4).",
                       "Une relation régulière, qui ne se limite pas aux problèmes."]),
      ("Une question à poser", ["Comment aller vers les familles éloignées de l'école sans les stigmatiser ?",
                                "L'invisibilité de certains parents n'est pas de la démission."]),
      ["Des droits : information, représentation, espace dans l'établissement.",
       "Des obstacles : langue, souvenir scolaire, sentiment d'illégitimité, horaires.",
       "Une relation à entretenir : accueil, courriers clairs, autorité parentale, confidentialité."],
      ["Auduc et al. (2019) : la coéducation se construit par la confiance.", "Périer : l'invisibilité n'est pas de la démission.",
       "van Zanten : les familles favorisées maîtrisent les codes.", "Delahaye et Véran (2026) : la relation aux familles est une mission à part entière (M4)."],
      ("Aller vers les familles", ["Contacter les familles aussi hors problèmes, accueillir avec bienveillance (M4, CC12).",
                                   "Proposer des espaces d'échange : espaces parents, cafés des parents.",
                                   "Rédiger des courriers clairs, sans jargon (CC7)."]),
      cap("🤝", "Sujet type : la coéducation avec les familles", "Un sujet d'entraînement sur la relation aux familles, avec problématique, plan et références.",
          ["Définir la coéducation", "Un plan en trois parties", "Les auteurs de la bibliographie", "Le rôle du CPE"],
          ["Entretenir une relation régulière avec les familles (M4, CC12)", "Rédiger des courriers clairs (CC7)"],
          "Parler de parents démissionnaires ou ne contacter les familles qu'en cas de problème.", SAVE, "Quelle initiative d'accueil as-tu vue fonctionner ?"),
      "#coeducation #familles #sujetcpe")

sujet("2027-01-23", "sujet-numerique-et-ia", 28, "s12", "SUJET TYPE · FICHE 28", "Numérique et vie scolaire", "Interdire ou éduquer ?", "Sujet",
      "Face au numérique et à l'intelligence artificielle, faut-il interdire ou éduquer ? Quel rôle pour le CPE ?",
      ("Les notions", ["Cyberharcèlement : forme de harcèlement qui prolonge souvent celui de l'établissement.",
                       "Éducation aux médias et à l'information, avec le professeur documentaliste et le CLEMI.",
                       "Cadre d'usage de l'IA en éducation : usage encadré, usage non autorisé en évaluation possible fraude."]),
      ("Une question à poser", ["Comment concilier protection des élèves et éducation à un usage critique du numérique ?"]),
      ["Un cadre qui se durcit : portable interdit au collège, étendu au lycée en 2026, réseaux sociaux censurés.",
       "Protéger : cyberharcèlement, données personnelles, droit à l'image.",
       "Éduquer : EMI, parcours Pix, usage raisonné de l'IA."],
      ["Blaya (2025) : la cyberviolence liée aux relations de l'établissement.", "Couchot-Schiex et Moignard (2020) : le cybersexisme.",
       "Tisseron : repères 3-6-9-12 et empathie numérique.", "Tricot (2024) : le numérique n'améliore pas l'apprentissage par lui-même."],
      ("Protéger et éduquer", ["Appliquer le règlement intérieur sur les usages du portable (C2).",
                               "Repérer le cyberharcèlement et agir dès qu'il y a lien avec la scolarité (M6).",
                               "Ne jamais fouiller un téléphone d'élève ; éduquer aux usages (CC9)."]),
      cap("📱", "Sujet type : numérique, interdire ou éduquer ?", "Un sujet d'entraînement sur le numérique et l'IA à l'école.",
          ["Cadre juridique : portable, réseaux sociaux, IA", "Protéger : cyberharcèlement, données personnelles", "Éduquer : EMI et usage critique", "Un plan en trois parties"],
          ["Appliquer le règlement intérieur (C2)", "Agir contre le cyberharcèlement (M6) et éduquer aux usages (CC9)"],
          "Présenter l'interdiction des réseaux sociaux aux moins de 15 ans comme en vigueur : elle a été censurée en août 2026.", SAVE,
          "Interdire ou éduquer : où places-tu le curseur ?"),
      "#numerique #ia #sujetcpe")

# 24 janvier : quiz
add("2027-01-24", "quiz-parcours-et-equipe", None, "s9", [
    cover("QUIZ DU DIMANCHE", "3 questions, 3 fiches", "Numérique, équipe, engagement", "Quiz", 100),
    Q("Dans quels niveaux le parcours Pix sur l'IA est-il proposé ?",
      ["En 6e et en 1re", "En 4e et en 2de", "En CM2 et en terminale"]),
    A("B", "En 4e et en 2de", [
        "Il accompagne le cadre d'usage de l'IA en éducation (fiche 28).",
        "Le CPE contribue à l'éducation aux usages numériques (CC9)."]),
    Q("Qui recrute les AED et signe leurs contrats, après délibération du CA ?",
      ["Le CPE de l'établissement", "Le recteur de l'académie", "Le chef d'établissement"]),
    A("C", "Le chef d'établissement", [
        "Le CPE organise et anime l'équipe, sans en être le supérieur hiérarchique statutaire (fiche 27).",
        "À l'écrit : animer, former, coordonner (C4)."]),
    Q("Au collège, l'engagement des élèves est valorisé dans…",
      ["Le domaine 3 du socle", "Le domaine 2 du socle, méthodes et outils", "Le domaine 5 du socle, représentations du monde"]),
    A("A", "Le domaine 3 du socle", [
        "Formation de la personne et du citoyen (fiche 9).",
        "Le CPE valorise l'engagement dans le parcours citoyen (C7)."]),
    cta(GEN)],
    "🧠 Quiz du dimanche : 3 questions, 3 fiches\n\nTeste-toi : le parcours Pix sur l'IA, qui recrute les AED, où valorise-t-on l'engagement au collège ?\n\n🎯 Le rôle du CPE\n• Chaque réponse est reliée à une compétence : usages numériques (CC9), animation de l'équipe (C4), parcours citoyen (C7)\n\n📌 Fiches 9, 27 et 28 sur Prep'CPE. Toutes celles et ceux qui préparent le concours, enregistrez ce post pour vos révisions.\n\n💬 Combien de bonnes réponses ? Dis-le en commentaire.\n\n👉 Lien en bio.",
    "#quiz #dimanche")

sujet("2027-01-25", "sujet-sante-bien-etre", 18, "s15", "SUJET TYPE · FICHE 18", "Santé et bien-être des élèves", "Repérer sans soigner", "Sujet",
      "Quelle place pour le CPE dans la promotion de la santé et du bien-être des élèves ?",
      ("Les notions", ["Parcours éducatif de santé : éducation, prévention, protection.",
                       "CESCE : conçoit, met en œuvre et évalue les actions de santé, de citoyenneté et d'environnement.",
                       "Compétences psychosociales : capacités cognitives, émotionnelles et sociales."]),
      ("Une question à poser", ["Comment prévenir et repérer la souffrance des élèves sans jamais jouer le rôle d'un soignant ?"]),
      ["Un cadre : parcours éducatif de santé, CESCE, santé mentale priorité nationale.",
       "Des actions : compétences psychosociales, EVARS, protocole de repérage.",
       "Une posture : repérer, écouter, orienter, alerter ; secret médical."],
      ["IFÉ (2024) : la santé mentale des jeunes s'est dégradée depuis 2020.", "Marsollier (2023) : attention aux vulnérabilités.",
       "Petiot et Visioli (2022) : les émotions en contexte scolaire.", "Tisseron (2024) : l'empathie."],
      ("Repérer, orienter, coordonner", ["Membre de droit du CESCE, souvent coordinateur (C3).",
                                         "Repérer et orienter vers l'infirmier, le PsyEN, l'assistant de service social (M3).",
                                         "Ne jamais promettre le secret face à un danger."]),
      cap("💚", "Sujet type : santé et bien-être des élèves", "Un sujet d'entraînement sur la santé et le bien-être à l'école.",
          ["Parcours éducatif de santé et CESCE", "Un plan en trois parties", "Les travaux à mobiliser", "Le rôle du CPE qui n'est pas soignant"],
          ["Coordonner les actions de santé au CESCE (C3)", "Repérer et orienter (M3)"],
          "Se poser en thérapeute ou garder une confidence de danger.", SAVE, "Quel signal te semble le plus difficile à repérer ?"),
      "#sante #bienetre #sujetcpe")

sujet("2027-01-26", "sujet-equipe-vie-scolaire", 27, "s11", "SUJET TYPE · FICHE 27", "Animer une équipe de vie scolaire", "Leviers et limites", "Sujet",
      "Comment le CPE anime-t-il une équipe de vie scolaire ?",
      ("Les notions", ["Service de vie scolaire : CPE, assistants d'éducation, parfois assistants pédagogiques et volontaires du service civique.",
                       "Le CPE organise et anime ; le chef d'établissement recrute les AED.",
                       "La vie scolaire recouvre tous les temps hors classe, à valeur éducative."]),
      ("Une question à poser", ["Comment faire d'une équipe d'AED, souvent étudiants et en contrat court, un collectif éducatif ?"]),
      ["Une équipe : AED, contrats, services, service civique.",
       "Des leviers : formation, projet de service, réunions, emplois du temps.",
       "Des limites : pas de supérieur hiérarchique statutaire, pas de substitution."],
      ["Delahaye et Véran (2026) : fiches pratiques sur l'organisation du service.", "Michoux (2022) : le CPE définit son territoire professionnel.",
       "Mintzberg : management et coopération.", "Perrenoud : culture d'équipe."],
      ("Animer et former", ["Organiser et animer l'équipe de vie scolaire (C4).",
                            "Former les AED et tenir compte de leurs contraintes d'études (CC14).",
                            "Confier les missions sans jamais remplacer un AED par un volontaire du service civique."]),
      cap("👥", "Sujet type : animer une équipe de vie scolaire", "Un sujet d'entraînement sur l'animation du service de vie scolaire.",
          ["Qui compose l'équipe", "Des leviers d'animation", "Des limites à connaître", "Les auteurs à mobiliser"],
          ["Organiser et animer l'équipe (C4)", "Former les AED (CC14)"],
          "Se présenter comme le supérieur hiérarchique statutaire des AED.", SAVE, "Quel levier d'animation utiliserais-tu en premier ?"),
      "#vieScolaire #AED #sujetcpe")

# 27 janvier : partenariats (fiche 29)
sujet("2027-01-27", "sujet-partenariats", 29, "s7", "SUJET TYPE · FICHE 29", "Travailler avec les partenaires", "Conventions, intervenants, territoire", "Sujet",
      "Comment le CPE peut-il s'appuyer sur des partenaires extérieurs pour mener des actions éducatives ?",
      ("Les notions", ["Partenariat : un objectif commun, des rôles distincts, une formalisation par convention.",
                       "L'école garde la responsabilité éducative et pédagogique ; le partenaire apporte une expertise.",
                       "Les associations éducatives complémentaires de l'enseignement public font partie de la communauté éducative."]),
      ("Une question à poser", ["Comment ouvrir l'établissement à des partenaires sans déléguer sa responsabilité éducative ?"]),
      ["Un cadre : convention autorisée par le CA, agrément, laïcité et neutralité.",
       "Des partenaires : collectivités, police, justice, associations, contrat local de sécurité, PEDT, cités éducatives.",
       "Une vigilance : intervenant préparé, jamais seul face aux élèves, suivi des actions."],
      ["Moignard et Rubi (2025) : les acteurs éducatifs se multiplient, la coordination devient un métier.", "van Zanten : l'établissement est inscrit dans un territoire.",
       "Rouyer, Beaumatin et Fondeville (2020) : regards croisés chercheurs et praticiens.", "Articles du Code de l'éducation cités dans la fiche 29."],
      ("Coordonner sans déléguer", ["Construire des actions avec les partenaires dans le volet éducatif (C3, CC13).",
                                    "Préparer l'intervention avec le partenaire et veiller à la neutralité (CC1, CC2).",
                                    "Présenter la convention au chef d'établissement, puis au CA."]),
      cap("🤝", "Sujet type : travailler avec les partenaires", "Un sujet d'entraînement sur les partenariats de l'établissement.",
          ["Ce qu'est un partenariat formalisé", "Un plan en trois parties", "Les travaux à mobiliser", "Ce que le CPE coordonne"],
          ["Construire des actions avec les partenaires (C3, CC13)", "Veiller à la neutralité et à la laïcité (CC1, CC2)"],
          "Citer des partenaires sans les nommer ni préciser leur rôle, ou leur déléguer la responsabilité éducative.", SAVE,
          "Quel partenaire mobiliserais-tu en priorité ?"),
      "#partenariats #conventions #sujetcpe")

sujet("2027-01-28", "sujet-autorite-exigence", 31, "s16", "SUJET TYPE · FICHES 16 ET 31", "Autorité et exigence", "Faire respecter les règles", "Sujet",
      "Comment le CPE fait-il respecter les règles tout en restant dans une relation éducative ?",
      ("Les notions", ["Autorité : pouvoir reconnu comme légitime, qui obtient l'obéissance sans force ni persuasion (Arendt, Robbes, Prairat, Marcelli).",
                       "Bienveillance : attention portée à l'élève, compatible avec l'exigence (Jellab et Marsollier)."]),
      ("Une question à poser", ["Comment concilier exigence et bienveillance pour qu'une règle soit reconnue plutôt que subie ?"]),
      ["Une autorité fondée sur la règle : légitimité, explication, justice.",
       "Exigence et bienveillance : poser des limites, écouter, réparer.",
       "Sanction éducative et reconnaissance : sens de la règle et réintégration."],
      ["Prairat (2021) : la sanction éducative.", "Jellab et Marsollier (2018) : bienveillance n'est pas laxisme.",
       "Debarbieux (2022) : l'impasse de la punition.", "Robbes, Arendt : les fondements de l'autorité."],
      ("Un cadre partagé", ["Garantir le respect des règles de vie et de droit avec tous les personnels (C2).",
                            "Expliquer les règles, accompagner l'élève après la sanction (C5).",
                            "Construire l'autorité avec l'équipe éducative (CC10)."]),
      cap("🧱", "Sujet type : autorité et exigence", "Un sujet d'entraînement sur l'autorité éducative, avec problématique, plan et références.",
          ["Définir autorité et bienveillance", "Un plan en trois parties", "Les auteurs à mobiliser", "Le rôle du CPE avec l'équipe"],
          ["Garantir les règles de vie et de droit (C2)", "Construire l'autorité avec l'équipe (CC10)"],
          "Opposer bienveillance et exigence : elles vont ensemble.", SAVE, "Comment expliques-tu une règle à un élève ?"),
      "#autorite #exigence #sujetcpe")

# 29 janvier : bilan du mois
add("2027-01-29", "bilan-du-mois", None, "s13", [
    cover("BILAN · 27 DÉC.–28 JANV.", "Un mois de révisions", "Ce que tu as vu, ce que tu retiens", "Bilan", 100),
    L("LE MÉTIER ET LES TEXTES", "À maîtriser", [
        "Statut et missions (circulaire de 2015), référentiel de 2013 cité avec un exemple.",
        "Le conseil d'administration, le conseil de classe, le projet d'établissement.",
        "Les instances et le rôle de chaque personnel."]),
    L("LES ÉLÈVES", "Ce que le CPE accompagne", [
        "Absentéisme, décrochage, orientation et inégalités.",
        "École inclusive, santé et bien-être.",
        "Sanction éducative et autorité."]),
    L("LES LECTURES", "La bibliographie 2026", [
        "Haeberli, Garnier, Rayou, Rouyer, Blanchard.",
        "Quel auteur pour quel sujet : un tableau de révision.",
        "Trois quiz pour tester les lectures et les fiches."]),
    L("LA MÉTHODE", "Pour écrire", [
        "Dix notions, cinq pièges, accroches sourcées.",
        "Des sujets types : problématique, plan, références, rôle du CPE.",
        "Les cinq étapes de la méthodologie de l'écrit."]),
    L("À FAIRE CETTE SEMAINE", "Trois gestes", [
        "Choisir un sujet type et écrire l'introduction en vingt minutes.",
        "Refaire un quiz sans regarder les fiches.",
        "Relire le rôle du CPE de chaque fiche travaillée."]),
    L("LE RÔLE DU CPE", "Un fil rouge", [
        "Chaque notion conduit à une action en établissement.",
        "Cite le texte, nomme la compétence, donne un exemple.",
        "Dans le doute : protéger, éduquer, travailler en équipe."]),
    cta(GEN)],
    cap("📆", "Un mois de révisions : le bilan", "Un bilan des posts du 27 décembre au 28 janvier, avant de repartir sur de nouveaux thèmes.",
        ["Le métier et les textes", "Les élèves et leur accompagnement", "Les lectures de la bibliographie 2026", "La méthode pour écrire"],
        ["Chaque notion conduit à une action en établissement", "Protéger, éduquer, travailler en équipe"],
        "Réviser en accumulant des fiches sans s'entraîner à écrire.", SAVE,
        "Quel thème vas-tu retravailler ce week-end ?"),
    "#bilan #revisions #ecrit")

if __name__ == "__main__":
    out = os.path.join(HERE, "posts_jan2.json")
    json.dump(P, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for p in P:
        assert len(p["slides"]) == 8 and len(p["styles"]) == 8, (p["slug"], len(p["slides"]))
    print(len(P), [(p["date"][5:], p["style"]) for p in P])
