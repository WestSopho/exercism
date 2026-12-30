def flatten(iterable):
    # Return a flattened list containing all the elements in iterable.
    # Edge cases: elements are None; elements can be lists.
    flattened = []
    for item in iterable:
        if isinstance(item, list):
            flattened.extend(flatten(item))
        elif item is not None:
            flattened.append(item)
    return flattened