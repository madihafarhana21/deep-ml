import re

def tokenize(vocab, text, mode):
    """
    vocab: dict[str, int] containing '<|unk|>' and '<|endoftext|>'
    text: str (if mode='encode') or list[int] (if mode='decode')
    mode: 'encode' or 'decode'
    """

    

    if mode == 'encode':
        result = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        tokens = [item.strip() for item in result if item.strip()]
        return [vocab.get(tok, vocab["<|unk|>"]) for tok in tokens]
    elif mode =='decode':
        inv = {i: tok for tok, i in vocab.items()}
        out = " ".join(inv[i] for i in text)
        return re.sub(r'\s+([,.:;?!"()\'])', r'\1', out)






    pass