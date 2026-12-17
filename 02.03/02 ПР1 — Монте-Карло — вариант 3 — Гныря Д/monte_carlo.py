import random, math
SEED = 43
def run(seed, test, ns, factor=1):
    rng = random.Random(seed)
    hits = 0
    for i in range(1, max(ns)+1):
        x,y = rng.random(), rng.random()
        hits += test(x,y)
        if i in ns:
            print(i, hits, factor*hits/i)
run(SEED, lambda x,y: x*x+y*y<=1, [100,1000,10000,100000,1000000], 4)
run(SEED, lambda x,y: y<=x*x, [1000,10000,100000])
for s in (42,42,43):
    run(s, lambda x,y: x*x+y*y<=1, [10000], 4)
run(SEED, lambda x,y: y <= x*x*x, [1000,10000,100000])
