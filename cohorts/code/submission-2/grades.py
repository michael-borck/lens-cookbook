grades = {"Ada":82,"Ben":64,"Cleo":48,"Dan":91}

def do(g):
    t = 0
    for k in g:
        t = t + g[k]
    a = t / len(g)
    hi = ""
    hiv = -1
    lo = ""
    lov = 999
    p = 0
    for k in g:
        if g[k] > hiv:
            hiv = g[k]
            hi = k
        if g[k] < lov:
            lov = g[k]
            lo = k
        if g[k] >= 50:
            p = p + 1
    print("Average: " + str(a))
    print("Top: " + hi + ", Bottom: " + lo)
    print("Passed: " + str(p) + "/" + str(len(g)))

do(grades)
