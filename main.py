words = sorted(set(open(0).read().split()), key=len)
print(" ".join(words[-3:]))
