"""Italian regional pasta atlas: shapes, regions, sauces and quantities (stdlib only)."""

# shape -> (region, classic sauce, cook_min, sauce_ml per serving)
SHAPES = {
    "orecchiette": ("puglia", "broccoli_rabe", 9, 110),
    "trofie": ("liguria", "pesto", 6, 70),
    "tagliatelle": ("emilia_romagna", "bolognese", 7, 120),
    "bucatini": ("lazio", "amatriciana", 9, 110),
    "paccheri": ("campania", "seafood", 13, 130),
    "casarecce": ("sicily", "norma", 10, 120),
    "pici": ("tuscany", "aglione", 12, 100),
    "malloreddus": ("sardinia", "sausage_saffron", 10, 110),
}
APPETITE_G = {"light": 80, "standard": 100, "hearty": 125}  # dry pasta per serving
DEMO = {"shape": "tagliatelle", "servings": 4, "appetite": "standard"}


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    shape = str(data.get("shape", ""))
    servings = data.get("servings", 0)
    appetite = str(data.get("appetite", ""))
    if shape not in SHAPES:
        raise ValueError("unknown shape: " + shape)
    if not isinstance(servings, (int, float)) or int(servings) != servings \
            or servings < 1 or servings > 100:
        raise ValueError("servings must be an integer in [1, 100]")
    if appetite not in APPETITE_G:
        raise ValueError("unknown appetite: " + appetite)
    servings = int(servings)
    region, sauce, cook_min, sauce_per = SHAPES[shape]
    dry_g = APPETITE_G[appetite] * servings
    water_ml = dry_g * 10          # classic 1 L water per 100 g pasta
    salt_g = round(water_ml / 1000 * 10, 1)   # 10 g salt per litre
    warnings = ["reserve_water"]
    if sauce == "pesto":
        warnings.append("no_heat_pesto")
    if sauce == "seafood":
        warnings.append("serve_immediately")
    if shape in ("pici", "trofie"):
        warnings.append("hand_rolled")
    return {"shape": shape, "region": region, "classic_sauce": sauce,
            "servings": servings, "dry_pasta_g": dry_g,
            "sauce_ml": sauce_per * servings, "pasta_water_ml": water_ml,
            "salt_g": salt_g, "cook_min": cook_min, "warnings": warnings}
