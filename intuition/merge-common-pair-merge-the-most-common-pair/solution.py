def merge_once(tokens):
    # tokens: a list of symbols, like ["h", "u", "g", "_", "p", "u", "g"]
    # glue ONE kind of neighbour pair into a new symbol, everywhere it fits
    # return the new list of symbols

    if len(tokens) < 2:
        return list(tokens)
    
    def apply(pair):
        out, i = [], 0
        while i < len(tokens):
            if i + 1 < len(tokens) and (tokens[i], tokens[i+1]) == pair:
                out.append(tokens[i] + tokens[i+1])
                i += 2 
            else:
                out.append(tokens[i])
                i += 1 
        return out 
    
    best, seen = None, set()

    for i in range(len(tokens) - 1):
        pair = (tokens[i], tokens[i+1])
        if pair in seen:
            continue
        seen.add(pair)
        merged = apply(pair)
        if best is None or len(merged) < len(best):
            best = merged
    return best
    pass
