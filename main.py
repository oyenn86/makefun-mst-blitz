import os
import sys


"""Exact MST solver (Kruskal + union-find) for the make.fun bounty.

Contract (competition.yaml overrides the listing): the graded channel is
file mode -- read /input/<id>.in (the only file in /input) and write the
answer to /output/<id>.out. stdin/stdout is a fallback for local testing.
Input: n m, then m lines "u v w" with 0-based endpoints and 0 <= w < 2**62.
Output: one integer, the exact MST total, or -1 when disconnected.
n == 1 answers 0. Exact Python ints throughout; no floats, no recursion.
"""


def solve_from_numbers(nums):
    if len(nums) < 2:
        return -1
    n = nums[0]
    m = nums[1]
    if n == 1:
        return 0
    if m < n - 1:
        return -1
    # Edge triples: (u, v, w) laid out after the header.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    edges = sorted(zip(ws, us, vs))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # find(u) with path halving, inlined
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        ru = u
        # find(v) with path halving, inlined
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        rv = v
        if ru == rv:
            continue
        # union by size
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += w
        taken += 1
        if taken == need:
            return total
    return -1


def main():
    # File mode (the graded channel): /input holds exactly one *.in file,
    # the answer goes to /output/<id>.out. Otherwise fall back to stdin/stdout.
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    ins = [nm for nm in names if nm.endswith(".in")]
    if len(ins) == 1 and len(names) == 1:
        case = ins[0][:-3]
        with open("/input/" + ins[0], "rb") as fh:
            data = fh.read()
        nums = list(map(int, data.split()))
        ans = str(solve_from_numbers(nums)) + "\n"
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + case + ".out", "w") as fh:
            fh.write(ans)
        return
    data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    sys.stdout.write(str(solve_from_numbers(nums)) + "\n")


if __name__ == "__main__":
    main()
