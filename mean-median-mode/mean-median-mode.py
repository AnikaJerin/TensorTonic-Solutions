from collections import Counter

def mean_median_mode(x: list) -> dict:
    n = len(x)
    a = sorted(x)
    counts = Counter(a)

    return {
        'mean': float(sum(x) / n),
        'median': (float(a[(n-1)//2]) + float(a[n//2])) / 2,
        'mode': float(max(counts, key=counts.get))
    }