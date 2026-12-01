def proverb(*args, qualifier=None):
    # Return proberbs as an array of strings
    # Edge cases: args is empty and qualifier is None
    proverbs = []
    for index in range(len(args) - 1):
        proverbs.append(f"For want of a {args[index]} the {args[index + 1]} was lost.")
    if args:
        if qualifier:
            proverbs.append(f"And all for the want of a {qualifier} {args[0]}.")
        else:
            proverbs.append(f"And all for the want of a {args[0]}.")
    return proverbs
    