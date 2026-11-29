# Routine Prep'CPE Instagram (publication quotidienne)

Compte : @prep_concours_cpe (IG id 17841441275723815). Jeton Page injecté par le proxy réseau (secret « Authorization » pour graph.facebook.com) : ne jamais le chercher ni l'afficher.

## Chaque jour
1. Ouvrir `lot-XX/LEGENDES.md` du lot en cours (le calendrier donne la date de chaque Reel). Prendre le Reel daté d'aujourd'hui (Europe/Paris).
2. Vérifier `PUBLISHED.log` (racine du dépôt) : si la date y figure déjà, ne rien publier.
3. Publier : `tools/publish_reel.sh lot-XX NN "<légende copiée de LEGENDES.md>"`.
4. Ajouter une ligne `AAAA-MM-JJ lot-XX NN <permalien>` à `PUBLISHED.log`, commit, push sur main.
5. Annoncer le titre du Reel et le permalien dans la réponse finale (notification à Tanguy).

## Chaque dimanche : préparer la semaine suivante
Si moins de 8 Reels restent à publier : créer le lot suivant (`lot-03`, etc.) de 7 Reels, un par jour, avec le même moteur (`tools/` : content.py, render.js, music.py, build.py ; voir lot-02 pour le format). Contenu issu des fiches du site https://prep-cpe.netlify.app, en alternant quiz, notion, méthode, repères, situation de jury, bilan ; styles s1 à s4 en alternance ; une musique lofi différente par Reel. Ne rien affirmer que les fiches ne disent pas. Générer vidéos + `LEGENDES.md` (même format que lot-02), pousser sur main.
Lot 3 : build avec LOUD=-28 (musique discrète).
Musiques ambiantes : music3.py + LOUD=-30 (lot 3).

Règle de légende (demande de Tanguy, 2026-10-29) : chaque légende se termine par une question qui invite à répondre en commentaire (avant « Lien en bio. »). Pour les nouveaux lots, respecter cette règle.

Règle de cohérence (échange avec Tanguy, 2026-10-30) : un thème par semaine, puis le thème suivant dans l'ordre des fiches, avec des formats variés (quiz, notion ou auteur, repère, situation de jury, fiche, bilan le dimanche). Les quiz de la semaine portent sur les fiches du thème, le bilan les récapitule. Pas de saut aléatoire d'une fiche à l'autre, mais pas de monotonie non plus.

Rappels d'inscription (demande de Tanguy, 2026-10-30) : en plus de la série, deux Reels `rappels/` sont publiés par des tâches planifiées dédiées le 18 novembre (J-7) et le 24 novembre (J-1) 2026 à 12 h, via `VIDEO_URL=<raw rappels/...> tools/publish_reel.sh x x "<légende>"`. Ne pas les inclure dans le calendrier quotidien.

Calendrier du lot 2 avancé d'un jour (demande de Tanguy, 2026-10-30) : le Reel 2 (Bourdieu) est publié le soir du 30 octobre à 17h49 (publication manuelle par Claude), puis un Reel par jour : le 31 octobre = Reel 3, etc. jusqu'au 11 novembre = Reel 14. Un Reel est considéré comme publié s'il figure dans PUBLISHED.log (lot et numéro) : ne jamais republier un Reel déjà au journal.

Lot 4 (2026-10-30) : 7 Reels du 12 au 18 novembre (fiche 8, discriminations), générés avec tools/content_lot04.py et la palette musicale élargie tools/music4.py (styles lofi, ambient, piano, pluck, pulse ; demande de Tanguy : varier davantage la musique d'un Reel à l'autre). Pour les prochains lots, utiliser music4.py et alterner les styles.

Musique du lot 2 refaite (2026-10-30, demande de Tanguy : varier davantage d'un Reel à l'autre) : Reels 3 à 14 remixés avec tools/remix_lot02.py (palette music4.py), vidéos muettes inchangées. Les Reels 1 et 2 étaient déjà publiés.

## Depuis le 2026-11-04 : carrousels sans musique, plus de Reels (demande de Tanguy : « les musiques ne vont pas du tout », « bascule tous les réels en carrousel »)
- Les anciens Reels du calendrier sont convertis en carrousels 1080×1350 : `python3 tools/make_carrousels.py` produit `tools/posts_carrousel.json`, puis `node tools/carrousel.js [slug...]` génère `posts/auto/<date>/01.jpg… + LEGENDE.md`.
- Calendrier : 5-11 nov (lot 2 n°8-14), 12-18 nov (lot 4), 19-28 nov (lot 3), rappels `2026-11-18-rappel-j7` et `2026-11-24-rappel-j1` à 12 h.
- Publication : `bash tools/publish_carrousel.sh <slug>` (branche `claude/project-thread-ezz2z0`, ne pas la supprimer : les images y sont servies par raw.githubusercontent.com). Journal : `PUBLISHED.log` de cette branche, ligne `AAAA-MM-JJ posts/auto/<slug> carrousel <permalien>`.
- Ne jamais publier de Reel avec musique sans accord de Tanguy. Publication quotidienne à 17 h 49 (Europe/Paris), sans validation préalable ; Tanguy est prévenu par la notification de la réponse finale.

Règle de contenu (demande de Tanguy, 2026-11-13) : chaque carrousel doit contenir une image « Le rôle du CPE » qui relie la notion à la fonction de CPE (compétences de la circulaire, ex. CC4, C2), et un contenu riche tiré de la fiche (définition, cadre juridique, démarche), pas un survol. Palettes sans bleu, variées d'un jour à l'autre mais harmonieuses (moutarde, sapin, crème, aubergine, corail, brique, prune).

Règle de couleur (demande de Tanguy, 2026-11-15) : la première image (couverture) de chaque carrousel doit avoir une couleur différente de celle de la veille. Palette élargie avec s15 (rose poudré, couverture du 15 nov) et s16 (vert sauge, couverture du 16 nov).

Règle de légende (demande de Tanguy, 2026-11-29) : les légendes Instagram ne sont plus un seul bloc. Format : titre court (📌), puces (•) pour les listes, 🎯 rôle du CPE, ⚠️ piège, 💾 enregistrer et fiche, 💬 question d'engagement, 🔗 Lien en bio, puis hashtags dans un dernier bloc séparé, chaque bloc séparé par une ligne vide. `python3 tools/format_legende.py posts/auto/<slug>/LEGENDE.md` reformate une légende existante sans changer le texte. Les légendes du 30 nov. au 25 déc. sont déjà reformatées sur la branche claude/project-thread-d2n1rx ; content_dec.py contient encore l'ancien texte en un bloc.
