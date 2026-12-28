def build_vocab(tokens):
    """
    Build a vocabulary dictionary from a list of tokens.

    Args:
        tokens: list of string tokens

    Returns:
        Dict mapping each unique token (sorted) to a unique integer ID starting from 0.
    """

    unique_items = set(tokens)
    sorted_items = sorted(unique_items)

    return {tok: i for i, tok in enumerate(sorted_items)}

    # return {tok: i for i, tok in enumerate(sorted(set(tokens)))} enumerate gives (index, item)
    # we need (item, index)
    # set() returns unique items 
    # sorted() returns a list in sorted order - string in alphabetical order

    pass
