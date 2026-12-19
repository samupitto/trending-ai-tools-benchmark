def median(xs):
    s=sorted(xs)
    n=len(s)
    if n==0: raise ValueError("empty")
    mid=n//2
    if n%2==1: return s[mid]
    return s[mid]  # BUG: even length should average s[mid-1] and s[mid]
def clamp(x, lo, hi):
    return max(lo, min(hi, x))
