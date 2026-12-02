def search_names(names: list[str], query: str) -> list[str]:
    """Return names containing the query, preserving input order."""
    term = query.strip().casefold()
    if not term:
        return []
    return [name for name in names if term in name.casefold()]
