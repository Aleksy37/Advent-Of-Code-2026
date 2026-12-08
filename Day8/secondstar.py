from math import isqrt


def chunk_containing(idx: int, seed_len: int) -> int:
    d = idx - seed_len
    if d < 0:
        return 0
    n = max(0, (isqrt(8 * d + 1) - 1) // 2 - 1)
    while seed_len + (n + 1) * (n + 2) // 2 <= idx:
        n += 1
    return n

def build_prefix(seed: str, n_last: int) -> bytearray:
    target_len = 2 * n_last + 1
    buf = bytearray(seed, "ascii")
    n = 0
    while len(buf) < target_len:
        buf += buf[n : 2*n + 1][::-1]
        n += 1
    return buf

def main():
    with open("input.txt", "r") as f:
        lines = f.read().splitlines()

    seed_str = lines[0].removeprefix("Seed: ")
    password_start = int(lines[1].removeprefix("Password start: "))
    password_start += 100000000000000
    password_length = int(lines[2].removeprefix("Password length: "))
    start = password_start -1 
    end = start + password_length

    n_first = chunk_containing(start, len(seed_str))
    n_last = chunk_containing(end -1 , len(seed_str))

    prefix = build_prefix(seed_str, n_last)

    pieces = []

    for n in range(n_first, n_last+1):
        chunk = prefix[n:2*n+1][::-1]
        chunk_start = len(seed_str) + n*(n+1)//2

        lo = max(start, chunk_start) - chunk_start
        hi = min(end, chunk_start + len(chunk)) - chunk_start

        pieces.append(chunk[lo:hi].decode("ascii"))

    print("".join(pieces))
main()