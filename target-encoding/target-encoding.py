def target_encoding(categories: list, targets: list) -> list:
    """
    Returns each category replaced by its mean target.
    """
    # Write code here
    cats = dict()
    for i in range(len(categories)):
        if categories[i] in cats:
            cats[categories[i]].append(targets[i])
        else:
            cats[categories[i]] = [targets[i]]

    for k,v in cats.items():
        mean = sum(v)/len(v)
        cats[k] = mean
    res = []
    for i in categories:
        res.append(cats[i])
    return res
    pass