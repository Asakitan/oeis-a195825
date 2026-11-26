"""Compute each column from the signed polygonal shifts, not from its product."""
from itertools import groupby, accumulate


def column(k, end):
    shifts = []
    h = 1
    while True:
        pair = [a*((k+2)*a-k)//2 for a in (h, -h)]
        if min(pair) > end:
            break
        shifts.extend((d, 1 if h % 2 else -1) for d in pair if d <= end)
        h += 1
    terms = [1]
    for n in range(1, end+1):
        terms.append(sum(s*terms[n-d] for d, s in shifts if d <= n))
    return terms


def heights(limit):
    p = [1]+[0]*limit
    for size in range(1, limit+1):
        for _ in range(3):
            for n in range(size, limit+1):
                p[n] += p[n-size]
    return list(accumulate(p))


def check():
    height = heights(20)
    for k in range(1, 41):
        m = k+2
        expected = [(t*(m+1), (t+1)*(m-1)-1, height[t]) for t in range((k+1)//2)]
        end = expected[-1][1]+2*m+3
        observed = []
        start = 0
        for value, run in groupby(column(k, end)):
            size = sum(1 for _ in run)
            if size > 1:
                observed.append((start, start+size-1, value))
            start += size
        assert observed == expected, (k, observed, expected)
    print("Verified exact plateau locations and heights in columns 1..40; "
          "included a strictly growing tail after each last plateau.")


if __name__ == "__main__":
    check()
