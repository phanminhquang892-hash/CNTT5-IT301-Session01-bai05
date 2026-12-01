def loyal_customers(buyers, min_orders):
    buyers = [b.strip().upper() for b in buyers]
    result = []
    for b in buyers:
        if buyers.count(b) >= min_orders and b not in result:
            result.append(b)
    return sorted(result)


def loyal_customers_fast(buyers, min_orders):
    codes = sorted(b.strip().upper() for b in buyers)
    result = []
    i = 0
    while i < len(codes):
        j = i + 1
        while j < len(codes) and codes[j] == codes[i]:
            j += 1
        if j - i >= min_orders:
            result.append(codes[i])
        i = j
    return result


if __name__ == "__main__":
    tests = [(["KH01"], 1), (["kh01 ", "KH01"], 1), (["KH09", "KH09", "KH02", "KH02"], 1), ([], 2), (["KH01", "KH02"], 2), (["KH01", "KH01", "KH01"], 2)]
    for buyers, min_orders in tests:
        print(buyers, min_orders, loyal_customers(buyers, min_orders), loyal_customers_fast(buyers, min_orders))
