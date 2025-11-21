"""
LICENSE MIT
Copyright (c) 2025 Piyxu
https://github.com/piyxu/CWR-4096/
"""
import sys
import random
from math import comb

# === CONSTANTS ===
MAX_BITS = 4090
LIST_FILE = "list.txt"


def load_prefix_map():
    """
    Loads prefix mapping from list.txt.
    Expected format per line:
        <ones_value> <5-bit_prefix>
    Returns:
        { ones_value: prefix }
    """
    prefix_map = {}
    with open(LIST_FILE, "r") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 2:
                number = int(parts[0])
                prefix = parts[1]
                prefix_map[number] = prefix
    return prefix_map


def rank_combination(bits):
    """
    Computes the combinatorial rank of the given constant-weight bitstring.
    Rank is zero-based.
    """
    N = len(bits)
    k = bits.count("1")
    rank = 0
    ones_left = k

    for i in range(N):
        if bits[i] == "1":
            rank += comb(N - i - 1, ones_left)
            ones_left -= 1

    return rank


def generate_random_bitstring(n_bits, ones):
    """
    Generates a random constant-weight bitstring of length n_bits
    with exactly `ones` number of 1s.
    """
    arr = ['0'] * n_bits
    positions = random.sample(range(n_bits), ones)
    for p in positions:
        arr[p] = '1'
    return ''.join(arr)


def main():
    if len(sys.argv) != 2:
        print("Usage: python data.py <count>")
        print("Example: python data.py 10")
        return

    count = int(sys.argv[1])
    N = 4096

    # Load prefix mapping
    prefix_map = load_prefix_map()

    rank_lengths = []

    with open("original.txt", "w") as f_orig, \
         open("encode.txt", "w") as f_enc:

        for _ in range(count):

            # Random ones count between 2033–2064
            ones = random.randint(2033, 2064)

            # Get prefix
            if ones not in prefix_map:
                print(f"ERROR: No prefix found in list.txt for ones={ones}!")
                return

            prefix = prefix_map[ones]

            bits = generate_random_bitstring(N, ones)

            # Compute rank
            rank = rank_combination(bits)
            rank += 1  # convert to 1-based rank

            rank_bin = bin(rank)[2:]
            rank_lengths.append(len(rank_bin))

            # Limit check
            if len(rank_bin) > MAX_BITS:
                print("TEST FAILED: Rank exceeded limit!")
                print(f"Rank length : {len(rank_bin)} bits")
                print(f"Limit       : {MAX_BITS} bits")

                with open("failed_bits.txt", "w") as fb:
                    fb.write(bits + "\n")

                with open("fail_log.txt", "w") as flog:
                    flog.write("=== TEST FAILED ===\n")
                    flog.write(f"Rank length : {len(rank_bin)} bits\n")
                    flog.write(f"Limit       : {MAX_BITS} bits\n")
                    flog.write(f"Ones used   : {ones}\n")
                    flog.write(f"Prefix      : {prefix}\n\n")
                    flog.write("=== Bitstring ===\n")
                    flog.write(bits + "\n\n")
                    flog.write("=== Rank (binary) ===\n")
                    flog.write(rank_bin + "\n\n")
                    flog.write("=== Rank (decimal) ===\n")
                    flog.write(str(rank) + "\n")

                return

            # Zero-pad to 4090 bits
            rank_bin = rank_bin.zfill(MAX_BITS)

            # PREFIX + RANK → encode.txt
            f_enc.write(prefix + rank_bin + "\n")

            # Save original
            f_orig.write(bits + "\n")

    # REPORT
    with open("report.txt", "w") as r:
        r.write("=== Rank Binary Length Report ===\n")
        r.write(f"Total generated : {count}\n")
        r.write(f"Minimum length  : {min(rank_lengths)} bits\n")
        r.write(f"Maximum length  : {max(rank_lengths)} bits\n")
        r.write(f"Average length  : {sum(rank_lengths)/len(rank_lengths):.2f} bits\n\n")

        r.write("=== Length Distribution ===\n")
        length_hist = {}
        for L in rank_lengths:
            length_hist[L] = length_hist.get(L, 0) + 1

        for L in sorted(length_hist.keys()):
            r.write(f"{L} bits : {length_hist[L]} entries\n")

    print("original.txt, encode.txt and report.txt have been created.")


if __name__ == "__main__":
    main()
