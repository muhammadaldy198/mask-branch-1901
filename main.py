# Minimum vertex cover via maximum independent set.
# MCS maximum clique on the complement graph with a greedy
# colouring bound over bitmasks; a greedy independent set
# seeds the bound. Exact for every graph up to 40 vertices.

# Standard library only.
import os


def mis_size(adj, n):
    full = (1 << n) - 1
    comp = [full & ~adj[v] & ~(1 << v) for v in range(n)]
    best = 0
    taken = 0
    for v in sorted(range(n), key=lambda x: adj[x].bit_count()):
        if not (taken >> v) & 1:
            best += 1
            taken |= adj[v] | (1 << v)

    def expand(r, p):
        nonlocal best
        ordered = []
        colors = []
        uncolored = p
        color = 0
        while uncolored:
            color += 1
            avail = uncolored
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                ordered.append(v)
                colors.append(color)
                uncolored &= ~lsb
                avail &= ~lsb
                avail &= ~comp[v]
        prefix = 0
        prefixes = []
        for v in ordered:
            prefixes.append(prefix)
            prefix |= 1 << v
        for i in range(len(ordered) - 1, -1, -1):
            if r + colors[i] <= best:
                return
            v = ordered[i]
            new_p = prefixes[i] & comp[v]
            if new_p:
                expand(r + 1, new_p)
            elif r + 1 > best:
                best = r + 1

    expand(0, full)
    return best


def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = [f for f in os.listdir(inp) if f.endswith('.in')][0]
    data = list(map(int, open(os.path.join(inp, name), 'rb').read().split()))
    it = iter(data)
    t = next(it)
    answers = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(n - mis_size(adj, n)))
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, name[:-3] + '.out'), 'w') as f:
        f.write('\n'.join(answers) + '\n')


# One answer per graph, in input order.
if __name__ == '__main__':
    main()
