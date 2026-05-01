def valid_query(niche: str, city: str) -> bool:
    return bool(niche.strip() and city.strip())
