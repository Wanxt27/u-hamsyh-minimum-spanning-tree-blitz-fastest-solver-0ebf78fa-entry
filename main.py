import glob
import os


def main():
    ins = glob.glob("/input/*.in")
    src = ins[0]
    cid = os.path.basename(src)[:-3]
    with open(src, "rb") as fh:
        raw = fh.read()
    nums = list(map(int, raw.split()))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    vals = nums[2:]
    # edges as (w, u, v) via sliced zips: no per-edge Python loop at parse time
    edges = sorted(zip(vals[2::3], vals[0::3], vals[1::3]))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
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
