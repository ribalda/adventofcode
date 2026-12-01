import sys
import math
from collections import Counter


ids = Counter(map(int, sys.stdin.readlines()))
vals = tuple(map(lambda x: x[0], ids.most_common()))

print("Step 1:", math.prod(vals[:3]))
print("Step 2:", math.prod(vals[-3:]))
