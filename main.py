import os
from bisect import bisect_left as B

f = os.listdir("/input")[0]
d = list(map(int, open("/input/" + f, "rb").read().split()))
i = 1
o = []
for _ in range(d[0]):
    n = d[i]
    i += 1
    t = []
    for x in d[i:i + n]:
        p = B(t, x)
        if p == len(t):
            t.append(x)
        else:
            t[p] = x
    i += n
    o.append(str(len(t)))
open("/output/" + f[:-3] + ".out", "w").write("\n".join(o) + "\n")
