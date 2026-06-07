CLASS_NAMES = ["Fishing", "Cargo", "Bunker", "Passenger"]
CLASS_TO_ID = {name: i for i, name in enumerate(CLASS_NAMES)}
ID_TO_CLASS = {i: name for i, name in enumerate(CLASS_NAMES)}
CLASS_KEYWORDS = [
    ("fishing", 0),
    ("cargo", 1),
    ("bunker", 2),
    ("passenger", 3),
]


def normalize_text(value):
    return str(value).strip().lower()


def match_ship_class(value):
    text = normalize_text(value)
    for keyword, class_id in CLASS_KEYWORDS:
        if keyword in text:
            return class_id
    return None


def map_ship_class(row):
    for column in ["category", "Elaborated_type", "Ship_Type", "gfw_shiptype", "gfw_geartype"]:
        class_id = match_ship_class(row.get(column, ""))
        if class_id is not None:
            return class_id

    return None
