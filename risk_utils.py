def classify_risk(score: float) -> str:
    """Convertit une probabilité de fraude en niveau de risque."""
    value = float(score)

    if not 0 <= value <= 1:
        raise ValueError("Le score doit être compris entre 0 et 1.")

    if value >= 0.8:
        return "high"
    if value >= 0.5:
        return "medium"
    return "low"
