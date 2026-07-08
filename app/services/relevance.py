POSITIVE = [
    "many-body",
    "correlation",
    "exciton",
    "quantum",
    "topological",
    "moiré",
    "moire",
    "twisted",
    "fermion",
    "boson",
    "hamiltonian",
    "theory",
    "model",
    "simulation",
    "first principles"
]


NEGATIVE = [
    "photocatalyst",
    "device fabrication",
    "sensor",
    "efficiency",
    "growth",
    "synthesis",
    "polycrystalline"
]


def physics_relevance(paper):

    text = (
        paper.get("title","")
        +
        " "
        +
        paper.get("abstract","")
    ).lower()


    score = 0


    for word in POSITIVE:
        if word in text:
            score += 1


    for word in NEGATIVE:
        if word in text:
            score -= 2


    return score 
