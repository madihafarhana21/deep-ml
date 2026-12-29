import re

def encode(text, vocab):
    result = re.split(r'([,.:;?_!"()\']|--|\s)', text)
    tokens = [item.strip() for item in result if item.strip()]

    return [vocab[tok] for tok in tokens]
    pass

def decode(ids, vocab):
    inv = {i: tok for tok, i in vocab.items()}

    text = " ".join(inv[i] for i in ids)
    return re.sub(r'\s+([,.?!"()\'])', r'\1', text)
    
    
    
    pass