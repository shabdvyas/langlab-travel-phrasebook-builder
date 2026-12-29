# Travel Phrasebook Builder - categorized survival phrases in 3 languages.
from collections import Counter

# category -> english -> {lang: phrase}
PHRASEBOOK = {
    "Greetings": {
        "Hello": {"es": "Hola", "fr": "Bonjour", "hi": "Namaste"},
        "Good evening": {"es": "Buenas tardes", "fr": "Bonsoir", "hi": "Shubh sandhya"},
        "See you later": {"es": "Hasta luego", "fr": "A plus tard", "hi": "Phir milenge"},
        "Nice to meet you": {"es": "Mucho gusto", "fr": "Enchante", "hi": "Aapse milkar khushi hui"},
    },
    "Food & Drink": {
        "The menu, please": {"es": "El menu, por favor", "fr": "Le menu, s'il vous plait", "hi": "Menu dijiye"},
        "Water, please": {"es": "Agua, por favor", "fr": "De l'eau, s'il vous plait", "hi": "Paani dijiye"},
        "The bill, please": {"es": "La cuenta, por favor", "fr": "L'addition, s'il vous plait", "hi": "Bill dijiye"},
        "Delicious!": {"es": "Delicioso!", "fr": "Delicieux!", "hi": "Bahut swadisht!"},
        "No spice, please": {"es": "Sin picante, por favor", "fr": "Pas epice, s'il vous plait", "hi": "Kam mirch, kripaya"},
    },
    "Transport": {
        "Where is the station?": {"es": "Donde esta la estacion?", "fr": "Ou est la gare?", "hi": "Station kahan hai?"},
        "One ticket, please": {"es": "Un billete, por favor", "fr": "Un billet, s'il vous plait", "hi": "Ek ticket dijiye"},
        "Stop here, please": {"es": "Pare aqui, por favor", "fr": "Arretez ici, s'il vous plait", "hi": "Yahan rukiye"},
        "How far is it?": {"es": "A que distancia esta?", "fr": "C'est a quelle distance?", "hi": "Kitni door hai?"},
    },
    "Shopping": {
        "How much is this?": {"es": "Cuanto cuesta esto?", "fr": "Combien coute ceci?", "hi": "Yeh kitne ka hai?"},
        "Too expensive": {"es": "Demasiado caro", "fr": "Trop cher", "hi": "Bahut mehenga hai"},
        "I will take it": {"es": "Me lo llevo", "fr": "Je le prends", "hi": "Main yeh lunga"},
    },
    "Emergency": {
        "Help!": {"es": "Ayuda!", "fr": "Au secours!", "hi": "Madad!"},
        "Call a doctor": {"es": "Llame a un medico", "fr": "Appelez un medecin", "hi": "Doctor ko bulaiye"},
        "I am lost": {"es": "Estoy perdido", "fr": "Je suis perdu", "hi": "Main kho gaya hoon"},
        "Where is the hospital?": {"es": "Donde esta el hospital?", "fr": "Ou est l'hopital?", "hi": "Aspatal kahan hai?"},
    },
}
LANG_NAMES = {"es": "Spanish", "fr": "French", "hi": "Hindi"}

def build(categories, lang, title):
    lines = [f"--- {title} ({LANG_NAMES[lang]}) ---"]
    for cat in categories:
        lines.append(f"\n[{cat}]")
        for english, translations in PHRASEBOOK[cat].items():
            lines.append(f"  {english:<26} -> {translations[lang]}")
    return "\n".join(lines)

def coverage():
    total = sum(len(v) for v in PHRASEBOOK.values())
    per_cat = Counter({cat: len(items) for cat, items in PHRASEBOOK.items()})
    return total, per_cat

def search(keyword):
    hits = []
    for cat, items in PHRASEBOOK.items():
        for english in items:
            if keyword.lower() in english.lower():
                hits.append((cat, english))
    return hits

def itinerary_phrasebooks():
    trips = [("Madrid weekend", ["Greetings", "Food & Drink", "Transport"], "es"),
             ("Paris trip", ["Greetings", "Shopping", "Food & Drink"], "fr"),
             ("Delhi visit", ["Greetings", "Transport", "Emergency"], "hi")]
    for title, cats, lang in trips:
        print("\n" + build(cats, lang, title))

if __name__ == "__main__":
    print("=" * 64); print("TRAVEL PHRASEBOOK BUILDER"); print("=" * 64)
    total, per_cat = coverage()
    print(f"\n{total} phrases across {len(PHRASEBOOK)} categories x {len(LANG_NAMES)} languages.")
    for cat, n in per_cat.items():
        print(f"  {cat:<16} {n} phrases")
    itinerary_phrasebooks()
    print("\nSearch 'please':")
    for cat, phrase in search("please"):
        print(f"  [{cat}] {phrase}")
    print("\nEmergency card (all languages):")
    for english, tr in PHRASEBOOK["Emergency"].items():
        print(f"  {english:<26} ES:{tr['es']:<28} FR:{tr['fr']:<28} HI:{tr['hi']}")

def essentials_card(lang):
    # One-line-per-category survival card: first phrase of each category.
    print(f"\nPocket essentials card ({LANG_NAMES[lang]}):")
    for cat, items in PHRASEBOOK.items():
        english = next(iter(items))
        print(f"  {cat:<16} {english} -> {items[english][lang]}")

def phrase_count_by_language():
    counts = {lang: 0 for lang in LANG_NAMES}
    for items in PHRASEBOOK.values():
        for tr in items.values():
            for lang in tr:
                counts[lang] += 1
    return counts

if __name__ == "__main__":
    for lang in LANG_NAMES:
        essentials_card(lang)
    print("\nPhrases available per language:", phrase_count_by_language())
