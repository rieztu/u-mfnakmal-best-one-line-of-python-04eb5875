import sys
print(' '.join(sorted(dict.fromkeys(sys.stdin.read().split()), key=len)[-3:]))
