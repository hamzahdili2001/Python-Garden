from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed: list[str] = dark_spell_allowed_ingredients()
    lowers: str = ingredients.lower()
    if any(item in lowers for item in allowed):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
