def _inv(mapping: dict, valor):

    for k, v in mapping.items():
        if v == valor:
            return k
    return valor
