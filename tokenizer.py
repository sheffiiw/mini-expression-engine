def tokenize(text):
    tokens = []
    i = 0

    while i < len(text):
        c = text[i]

        # skip spaces
        if c.isspace():
            i += 1
            continue

        # numbers (int + float)
        if c.isdigit() or c == ".":
            num = c
            i += 1
            while i < len(text) and (text[i].isdigit() or text[i] == "."):
                num += text[i]
                i += 1

            # validation
            if num.count(".") > 1:
                raise ValueError(f"Invalid number: {num}")

            tokens.append(("NUMBER", float(num)))
            continue

        # identifiers (variables + functions + keywords)
        if c.isalpha() or c == "_":
            word = c
            i += 1
            while i < len(text) and (text[i].isalnum() or text[i] == "_"):
                word += text[i]
                i += 1

            # keywords (optional future use)
            if word in ("and", "or", "not"):
                tokens.append(("BOOL_OP", word))
            else:
                tokens.append(("IDENT", word))
            continue

        # multi-character operators
        if i + 1 < len(text):
            two_char = text[i:i+2]
            if two_char in ("==", "!=", ">=", "<="):
                tokens.append(("OP", two_char))
                i += 2
                continue

        # single-character operators
        if c in "+-*/()=<>,!":
            tokens.append(("OP", c))
            i += 1
            continue

        raise ValueError(f"Unknown character: {c}")

    return tokens