import re
FAM=[("Chicken breast fillet",r"BRUSTFILET|INNENFILET|HAEHN\.BRUST|HAEHN\. STREIFEN"),
("Eggs",r"EIER|BB-EI"),("Paneer",r"FRESH PANEER|NVF FRESH PANEER|AYURVEDA FRESH PANEER"),("Ghee",r"GHEE"),
("Basmati rice",r"BASMATI"),("Milk",r"VOLLMILCH$|ESL MILCH|FRISCHMILCH|WEIDEMIL|MAGERMIL|BIO WEIDEMILCH"),
("Coffee milk",r"KAFFEE-MILCH"),("Yoghurt",r"JOG|JOHG|JOGH"),("Butter",r"^BUTTER M|MEERSALZBUTTER|LANDLIEBE BUTTER|KRAEUTERBUTTER"),
("Orange juice",r"ORANGENSAFT"),("Tomatoes",r"TOMATE(?!N PASS|N STUECK| FRITO)|RISPENTOMATE"),("Red onions",r"ZWIEBEL"),
("Coriander",r"KORIANDER|CORIANDER 2"),("Mint",r"MINZE|MINT LEAVES"),("Green chillies",r"GREEN CHILLIES|CHILI/JALAPENO"),
("Ginger",r"INGWER"),("Mini cucumbers",r"GURKE"),("Spinach",r"SPINAT"),("Bananas",r"BANANE"),("Mango",r"MANGO(?! LIME)"),
("Berries",r"BEERE|BROMBEERE"),("Nescafe",r"NESCAFE"),("Red Bull",r"RED BULL|RB "),("Aloe vera drink",r"ALOE"),
("Sunflower oil",r"SONNENBLUMENOEL"),("Toast bread",r"TOAST"),("Frozen parathas & kulcha",r"PARATHA|KULCHA|RAGI ROTI"),
("Malabar parotta",r"PAROTTA"),("Poha",r"POHA"),("Idli/dosa batter",r"BATTER"),("Sev & namkeen",r"SEV|BOONDI|MIXTURE|NAMKEEN|CHANACHUR|BHEL"),
("Maggi noodles",r"MAGGI NOODLES|MAGGI MASALA ATTA"),("Red Label tea",r"RED LABEL"),("Gulab jamun",r"GULAB JAMUN"),("Papaya",r"PAPAYA"),
("Caramel",r"^CARAMEL$"),("Ayran",r"AYRAN"),("Fanta / Cola / Sprite",r"FANTA|COLA|SPRITE|CC "),("Bottle deposit (net)",r"PFAND|LEERG")]
_c=[(n,re.compile(p)) for n,p in FAM]
def family(name):
    u=name.upper()
    for n,rx in _c:
        if rx.search(u): return n
    return name.title() if name.isupper() else name
