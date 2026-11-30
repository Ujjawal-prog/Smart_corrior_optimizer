def merge_sort_parcels(parcels):
    """Stable merge sort: earliest deadline first, then higher priority, then ID."""
    if len(parcels) <= 1:
        return list(parcels)
    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])
    result, i, j = [], 0, 0
    def key(p):
        return (p["deadline"], -p["priority"], p["id"])
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:]); result.extend(right[j:])
    return result
