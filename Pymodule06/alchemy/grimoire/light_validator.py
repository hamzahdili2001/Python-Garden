from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed: list[str] = light_spell_allowed_ingredients()
    lowers: str = ingredients.lower()
    if any(item in lowers for item in allowed):
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
