def knapsack_select(parcels, capacity):
    """
    0/1 Knapsack DP. Weights are converted to integer tenths of kg so
    sample fractional weights remain supported without float-index issues.
    Returns selected parcel dictionaries and total weight/value.
    """
    scale = 10
    cap = int(round(capacity * scale))
    weights = [int(round(p["weight"] * scale)) for p in parcels]
    n = len(parcels)
    dp = [[0] * (cap + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, val = weights[i-1], int(parcels[i-1]["value"])
        for c in range(cap + 1):
            dp[i][c] = dp[i-1][c]
            if w <= c:
                dp[i][c] = max(dp[i][c], dp[i-1][c-w] + val)
    chosen, c = [], cap
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i-1][c]:
            chosen.append(parcels[i-1])
            c -= weights[i-1]
    chosen.reverse()
    return {
        "selected": chosen,
        "total_weight": round(sum(p["weight"] for p in chosen), 2),
        "total_value": sum(int(p["value"]) for p in chosen),
        "dp_table": dp
    }
