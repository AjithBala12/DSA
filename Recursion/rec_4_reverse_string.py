def reverse_string(s):
    if s == "":
        return s
    return reverse_string(s[1:]) + s[0]
