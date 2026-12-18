from math import log2


def measure(rows, labels, k):
    grades = [labels.get(r["job"]["id"], 0) for r in rows[:k]]

    def dcg(xs):
        return sum((2**grade - 1) / log2(i+2) for i, grade in enumerate(xs))

    ideal = dcg(sorted(labels.values(), reverse=True)[:k])
    return {"precision": sum(g > 0 for g in grades) / k,
            "ndcg": dcg(grades) / ideal if ideal else 0,
            "violation": sum(bool(r["conflicts"]) for r in rows[:k]) / max(1, len(grades)),
            "returned": len(grades)}
