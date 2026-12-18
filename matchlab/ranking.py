def rank_score(history, intent, coverage):
    if intent is None:
        return 0.8 * history + 0.2 * coverage
    return 0.25 * history + 0.65 * intent + 0.10 * coverage
