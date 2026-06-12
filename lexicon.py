# Customizable sentiment lexicon
WORD_BANKS = {
    "tech_positive": {"efficient","scalable","robust","innovative","reliable","optimized","seamless"},
    "tech_negative": {"buggy","unstable","slow","complex","deprecated","fragile","clunky"},
    "food_positive": {"delicious","savory","fresh","tasty","flavorful","authentic","crispy"},
    "food_negative": {"bland","overcooked","stale","greasy","salty","burnt","dry"},
}

def merge_lexicons(*categories):
    """Merge multiple word bank categories into one pos/neg pair."""
    pos = set(); neg = set()
    for cat in categories:
        pos.update(WORD_BANKS[cat]["_positive"] if "_positive" in WORD_BANKS[cat] else WORD_BANKS[cat])
        # Simplified merge
    return pos, neg
