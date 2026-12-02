def search_names(names: list[str], query: str) -> list[str]:
    """Return names containing the query, preserving input order."""
    term = query.strip().casefold()
    if not term:
        return []
    return [name for name in names if _contains_folded_term(name, term)]


def _contains_folded_term(name: str, term: str) -> bool:
    """Find a folded term between original character boundaries."""
    folded_name = name.casefold()
    start = folded_name.find(term)
    if start == -1:
        return False
    # Each character folds to at least one character.
    if len(folded_name) == len(name):
        return True

    folded_boundaries = {0}
    offset = 0
    for character in name:
        offset += len(character.casefold())
        folded_boundaries.add(offset)

    while start != -1:
        if start in folded_boundaries and start + len(term) in folded_boundaries:
            return True
        # A complete occurrence can overlap a partial one.
        start = folded_name.find(term, start + 1)
    return False
