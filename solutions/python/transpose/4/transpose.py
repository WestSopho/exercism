def transpose(text):
    # Return the transpose of a string as a string.
    # Edge cases: empty string, a shorter row than below;
    # a real space in a row before a line.
    if len(text) == 0:
        return ""
    rows = text.split("\n")
    max_len_row = len(max(rows, key=len))
    padded_rows = [row.ljust(max_len_row, "*") for row in rows]
    cols = list(zip(*padded_rows))
    joined_cols = ["".join(col).rstrip("*").replace("*", " ") for col in cols]
    return "\n".join(joined_cols)