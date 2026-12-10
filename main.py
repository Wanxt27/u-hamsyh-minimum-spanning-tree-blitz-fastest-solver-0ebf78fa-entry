import glob
import os


def main():
    ins = glob.glob("/input/*.in")
    src = ins[0]
    cid = os.path.basename(src)[:-3]
    with open(src, "rb") as fh:
        raw = fh.read()
    nums = raw.split()
    n = int(nums[0])
    m = int(nums[1]) if len(nums) > 1 else 0
    edges = []
    ap = edges.append
    k = 2
    for _ in range(m):
        u = int(nums[k])
        v = int(nums[k + 1])
        w = int(nums[k + 2])
        k += 3
        if u != v:
            ap((w, u, v))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # find root of u with path halving
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        # find root of v with path halving
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + cid + ".out", "w") as fh:
        fh.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
