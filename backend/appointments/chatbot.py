import re

RESPONSES = {
    "bonjour": "Bonjour ! Je suis le conseiller capillaire LuxeSalon. Posez-moi des questions sur les coiffures, les soins ou les tendances !",
    "salut": "Salut ! Comment puis-je vous aider avec vos cheveux aujourd'hui ?",
    "hello": "Hello ! I'm LuxeSalon's hair assistant. Ask me about hairstyles and hair care!",
    "merci": "De rien, avec plaisir ! N'hesitez pas si vous avez d'autres questions.",
    "bye": "Au revoir et prenez soin de vos cheveux !",
}

HAIR_TYPES = {
    "crepus": "Pour les cheveux crepus (type 4), l'hydratation est essentielle. Utilisez un leave-in quotidien, privilegiez les coiffures protectrices (tresses, vanilles), lavez avec un shampooing doux 1x/semaine, et dormez avec un bonnet en satin. Le beurre de karite et l'huile de coco sont vos meilleurs allies.",
    "boucles": "Les cheveux boucles (type 3) ont besoin de definition et d'hydratation. Utilisez la methode LOC (Liquid-Oil-Cream), une mousse ou un gel pour definir les boucles, et faites une coupe reguliere tous les 2-3 mois. Un diffuseur pour seche-cheveux aide a obtenir de belles boucles rebondies.",
    "lisses": "Les cheveux lisses graissent plus vite. Lavez-les 2-3x par semaine max, utilisez un shampooing sec entre les lavages, et appliquez toujours un spray de protection thermique avant chaleur. Un spray texturisant peut donner du mouvement.",
    "afro": "Les cheveux afro (type 4) sont magnifiques ! Faites un masque capillaire 1x/semaine, portez des coiffures protectrices (tresses, nattes, locks), demêlez avec un peigne a dents larges sur cheveux mouilles, et utilisez de l'huile de ricin pour la pousse.",
}

STYLES = {
    "tresses": "Plusieurs types de tresses sont disponibles : Box braids (individuelles, 4-8 semaines), Cornrows (collees au scalp), Ghana braids (epaisses avec rajouts), Knotless (sans noeud, plus legeres). Prix : 15 000 - 40 000 FCFA selon longueur et complexite.",
    "dreadlocks": "Les dreadlocks peuvent etre naturelles (freeform), fines (sisterlocks) ou temporaires (faux locs). L'entretien comprend un lavage toutes les 1-2 semaines et un retwist toutes les 4-6 semaines. Prix : 20 000 - 60 000 FCFA pour la pose.",
    "vanilles": "Les vanilles (twists) sont elegantes et protectrices. En deux brins (two-strand), fines senegalaises (Senegalese twists) ou epaisses (Havana twists). Duree : 4-6 semaines. Prix : 20 000 - 50 000 FCFA.",
    "weave": "Le weave/les extensions permettent de changer de look instantanement. Sew-in (tissage cousu), wig (perruque) ou fusion (colle a chaud). Faites toujours appel a un professionnel. Prix : 30 000 - 80 000 FCFA pose comprise.",
    "defrisage": "Le defrisage est un lissage chimique permanent. Le lissage bresilien est a la keratine (semi-permanent). Le botox capillaire est un soin lissant sans formol. Espacez les defrisages de 8 a 12 semaines minimum pour proteger vos cheveux.",
}

CONCERNS = {
    "chute": "La chute de cheveux peut etre due au stress, aux carences, aux hormones ou aux coiffures trop serrees. Solutions : massage a l'huile de ricin 3x/semaine, alimentation riche en fer (epinards, oeufs, avocat), eviter les coiffures tendues. Consultez un dermatologue si la chute persiste.",
    "pellicules": "Il existe des pellicules seches (petits flocons blancs) ou grasses (jaunes). Utilisez un shampooing antipelliculaire a l'acide salicylique ou au zinc, faites un rinçage au vinaigre de cidre dilue 1x/semaine, et massez avec de l'huile d'arbre a the. Evitez les shampooings trop agressifs.",
    "secs": "Les cheveux secs manquent d'eau. Adoptez cette routine : 1) Shampooing doux sans sulfate, 2) Apres-shampooing hydratant, 3) Leave-in conditioner, 4) Huile scellante (coco, jojoba, karite). La methode LOC (Liquid-Oil-Cream) retient l'hydratation plus longtemps.",
    "cassants": "Les cheveux cassants manquent de proteines ou d'humidite. Faites un masque a l'oeuf et au yaourt 1x/semaine, appliquez du beurre de karite pur apres le lavage, reduisez la chaleur, et protegez les pointes avec une huile legere. Evitez les elastiques nus, preferez les scrunchies en satin.",
    "courts": "Les cheveux courts sont tendance ! Idees de coupes : Pixie cut (tres courte), Bob (carre elegant), TWA (Teeny Weeny Afro). Avantages : facile a coiffer, moins de produits, look moderne et dynamique.",
}

EVENTS = {
    "mariage": "Pour un mariage, optez pour un chignon elegant avec accessoires (perles, fleurs), des tresses ornees de bijoux, des vanilles avec chute de cheveux pour plus de volume, ou un defrisage avec boucles souples. Budget : 30 000 - 100 000 FCFA. Faites un essai 1 mois avant.",
    "soiree": "Pour une soiree, suggestions : chignon haut avec bijoux, tresses collees en motifs geometriques, lissage brillant avec meches, ou demi-queue avec boucles. Ajoutez des accessoires (barrettes, perles, chaines) pour un effet glamour.",
    "bureau": "Pour le bureau, choisissez un look soigne : chignon bas classique, tresses collees discretes, vanilles courtes, ou afro naturelle bien hydratee. Une coiffure qui tient au moins une semaine est ideale.",
}

RECOMMENDATIONS = {
    "chaud": "Pour la saison chaude, privilegiez les vanilles ou tresses legeres, les chignons hauts, l'afro naturelle ou les noeuds bantous. Utilisez un spray hydratant a l'eau de rose pour rafraichir vos cheveux.",
    "pluie": "Pour la saison des pluies, optez pour des tresses collees (cornrows), des vanilles, des chignons bas ou un foulard/headwrap protecteur. Un bonnet de douche en satin protege votre coiffure les jours de pluie.",
}

PRODUCTS = {
    "naturels": "Produits naturels incontournables : beurre de karite (hydratation intense), huile de coco (penetration capillaire), huile de ricin (stimule la pousse), aloe vera (apaise et hydrate), miel (humectant naturel), vinaigre de cidre (equilibre le pH).",
    "marques": "Marques disponibles au Cameroun : SheaMoisture (hydratation), Mielle Organics (cheveux textures), ORS (soins cremeux), Dark & Lovely (coloration et defrisage), Afro Love (marque locale camerounaise), Kemi Oyl (huiles naturelles premium).",
}

SALON_TIPS = {
    "choisir": "Pour choisir un bon salon, verifiez : la proprete et l'hygiene, le portfolio des realisations, les avis des clients, la transparence des prix, et les produits utilises. Sur LuxeSalon, vous pouvez consulter les avis et reserver directement.",
    "prix": "Tarifs indicatifs au Cameroun : Box braids 15 000-40 000 FCFA, Vanilles 20 000-50 000 FCFA, Defrisage 10 000-25 000 FCFA, Coupe et brushing 5 000-15 000 FCFA, Soin profond 7 000-15 000 FCFA, Perruque 30 000-80 000 FCFA. Les prix varient selon la longueur et la complexite.",
}

GENERAL_ADVICE = (
    "Hydratez vos cheveux regulierement, protegez-les la nuit avec un bonnet en satin, "
    "evitez la chaleur excessive, faites des coupes regulieres, et utilisez des produits adaptes a votre type de cheveux."
)

KEYWORDS = [
    # (keywords, response_fn)
]

def match_any(text, words):
    text_lower = text.lower()
    for w in words:
        if w in text_lower:
            return True
    return False

def get_response(message):
    msg = message.strip().lower()

    if not msg:
        return RESPONSES["bonjour"]

    # Short greetings (exact or near-start match, but only if very short)
    if len(msg.split()) <= 3:
        for greeting, response in RESPONSES.items():
            if msg == greeting or msg.startswith(greeting):
                return response

    # Hair types
    if match_any(msg, ["crepu", "type 4", "4a", "4b", "4c"]):
        return HAIR_TYPES["crepus"]
    if match_any(msg, ["boucle", "type 3"]):
        return HAIR_TYPES["boucles"]
    if match_any(msg, ["lisse", "type 1", "type 2"]):
        return HAIR_TYPES["lisses"]
    if match_any(msg, ["afro", "naturel"]):
        return HAIR_TYPES["afro"]

    # Concerns
    if match_any(msg, ["chute", "perd mes cheveux", "tombe"]):
        return CONCERNS["chute"]
    if match_any(msg, ["pellicule", "demange", "pique"]):
        return CONCERNS["pellicules"]
    if match_any(msg, ["cheveux sec", "dessèche", "manque d eau"]):
        return CONCERNS["secs"]
    if match_any(msg, ["casse", "fourche", "cassant", "se casse"]):
        return CONCERNS["cassants"]
    if match_any(msg, ["court", "pousse", "coupe courte", "pixie", "bob"]):
        return CONCERNS["courts"]

    # Styles
    if match_any(msg, ["tresse", "braid", "box braid", "cornrow", "ghana"]):
        return STYLES["tresses"]
    if match_any(msg, ["dread", "lock", "sisterlock", "faux loc"]):
        return STYLES["dreadlocks"]
    if match_any(msg, ["vanille", "twist", "senegalaise", "havana"]):
        return STYLES["vanilles"]
    if match_any(msg, ["weave", "tissage", "extension", "perruqu", "wig", "sew-in", "fusion"]):
        return STYLES["weave"]
    if match_any(msg, ["defris", "lissage", "choco", "bresilien", "botox capillaire", "keratine"]):
        return STYLES["defrisage"]

    # Events
    if match_any(msg, ["mariage", "mariee", "marie"]):
        return EVENTS["mariage"]
    if match_any(msg, ["soiree", "fete", "gala", "party"]):
        return EVENTS["soiree"]
    if match_any(msg, ["bureau", "travail", "professionnel", "entretien"]):
        return EVENTS["bureau"]

    # Seasonal
    if match_any(msg, ["chaud", "soleil", "ete", "canicule"]):
        return RECOMMENDATIONS["chaud"]
    if match_any(msg, ["pluie", "humide", "saison"]):
        return RECOMMENDATIONS["pluie"]

    # Products
    if match_any(msg, ["produit naturel", "karite", "huile de coco", "huile de ricin", "aloe vera"]):
        return PRODUCTS["naturels"]
    if match_any(msg, ["marque", "acheter", "sheamoisture", "mielle", "afro love"]):
        return PRODUCTS["marques"]

    # Salon
    if match_any(msg, ["choisir un salon", "bon salon", "trouver un salon"]):
        return SALON_TIPS["choisir"]
    if match_any(msg, ["prix", "tarif", "combien coute", "cout"]):
        return SALON_TIPS["prix"]

    # General advice / recommendation
    if match_any(msg, ["conseil", "recommande", "astuce", "comment faire", "idee"]):
        return "Voici quelques conseils generaux : " + GENERAL_ADVICE + "\n\nDites-moi votre type de cheveux ou ce que vous cherchez pour des conseils plus precis."

    # Fallback with greeting detection for longer messages
    if match_any(msg, ["bonjour", "salut", "hello", "hey"]):
        return RESPONSES["salut"] + "\n\n" + GENERAL_ADVICE + "\n\nQue cherchez-vous comme information capillaire ?"

    if match_any(msg, ["merci"]):
        return RESPONSES["merci"]

    import random
    fallbacks = [
        "Je n'ai pas bien compris votre demande. Essayez de me dire quel type de cheveux vous avez, ou ce que vous cherchez (coiffure, soin, conseil).",
        "Pouvez-vous reformuler ? Je peux vous aider avec les types de cheveux (crepus, boucles, afro), les coiffures (tresses, vanilles, locks), ou les problemes (chute, secheresse, pellicules).",
        "Desole, je n'ai pas de reponse precise. Essayez : conseils cheveux crepus, quelle coiffure pour un mariage, ou soins cheveux secs.",
    ]
    return random.choice(fallbacks)
