def preprocess_text(text):
    # Simple tokenizer (Compiler Design - Lexical Analysis concept)
    text = text.lower()
    tokens = text.split()
    clean_tokens = []

    for word in tokens:
        word = word.strip(".,!?()[]{}:;\"'")
        if word.isalpha():
            clean_tokens.append(word)

    return clean_tokens