"""
LICENSE MIT
Copyright (c) 2025 Piyxu
https://github.com/piyxu/CWR-4096/
"""
import sys
from math import comb

MAX_BITS = 4090
LIST_FILE = "list.txt"


def load_prefix_map_reverse():
    """
    Reads list.txt and builds a reverse lookup map.
    Example file format:
        2048 00000
    This function returns a mapping like:
        { "00000": 2048 }
    """
    rmap = {}
    with open(LIST_FILE, "r") as f:
        for line in f:
            parts = line.strip().split()
            if len(parts) == 2:
                number = int(parts[0])
                prefix = parts[1]
                rmap[prefix] = number
    return rmap


def unrank_combination(N, k, rank):
    """
    Reconstructs a constant-weight bitstring from its combinatorial rank.
    rank: zero-based rank value.
    This performs the inverse of the combination ranking process.
    """
    bits = []
    remaining_ones = k

    for i in range(N):
        if remaining_ones == 0:
            bits.append('0')
            continue

        count = comb(N - i - 1, remaining_ones)

        if rank < count:
            bits.append('0')
        else:
            bits.append('1')
            rank -= count
            remaining_ones -= 1

    return ''.join(bits)


def main():

    # Load mapping: prefix → number of ones
    prefix_reverse = load_prefix_map_reverse()

    # Read encode.txt
    with open("encode.txt", "r") as f:
        encoded_lines = [line.strip() for line in f.readlines()]

    decoded_bits = []

    for line in encoded_lines:
        prefix = line[:5]              # first 5 bits: prefix
        rank_bin = line[5:]            # remaining 4090 bits: rank field

        if prefix not in prefix_reverse:
            print(f"ERROR: Prefix not found: {prefix}")
            return

        ones = prefix_reverse[prefix]  # original number of ones

        # Convert binary rank field into integer
        rank = int(rank_bin, 2)

        # Encoder added +1 to rank → remove it
        rank -= 1

        # Recover original bitstring via unranking
        original_bits = unrank_combination(4096, ones, rank)
        decoded_bits.append(original_bits)

    # Write decoded outputs
    with open("decode.txt", "w") as d:
        for bits in decoded_bits:
            d.write(bits + "\n")

    # Compare with original.txt
    with open("original.txt", "r") as o:
        orig_lines = [line.strip() for line in o.readlines()]

    total = len(orig_lines)
    match_count = 0

    for a, b in zip(orig_lines, decoded_bits):
        if a == b:
            match_count += 1

    print("=== DECODE REPORT ===")
    print(f"Total lines     : {total}")
    print(f"Matching lines  : {match_count}")
    print(f"Incorrect lines : {total - match_count}")
    print(f"Success ratio   : {match_count / total * 100:.2f}%")

    # Save report
    with open("decode_report.txt", "w") as r:
        r.write("=== DECODE REPORT ===\n")
        r.write(f"Total lines     : {total}\n")
        r.write(f"Matching lines  : {match_count}\n")
        r.write(f"Incorrect lines : {total - match_count}\n")
        r.write(f"Success ratio   : {match_count / total * 100:.2f}%\n")

    print("\ndecode.txt and decode_rapor.txt have been created.")


if __name__ == "__main__":
    main()
