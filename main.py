print(" ".join(sorted(set(open(0).read().split()), key=len)[-3:]))
# Reads words from stdin and prints the three longest unique words.
