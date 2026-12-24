def first_repeat(names):
    note = set()
    for name in names:
        if name in note:
            return name
        note.add(name)
    return None

