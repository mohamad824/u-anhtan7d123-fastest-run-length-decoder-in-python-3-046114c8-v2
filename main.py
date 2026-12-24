#!/usr/bin/env python3
import os


def main():
    input_dir = '/input'
    output_dir = '/output'

    # Find the .in file in /input
    in_files = sorted([f for f in os.listdir(input_dir) if f.endswith('.in')])
    in_file = in_files[0]
    in_id = in_file[:-3]  # Remove .in extension

    # Read input as bytes
    with open(os.path.join(input_dir, in_file), 'rb') as f:
        data = f.read()

    # Build translation table: map a-z (97-122) to space (32), other bytes unchanged
    table = bytes(32 if 97 <= i <= 122 else i for i in range(256))

    # Extract letters by removing digits and LF
    letters = bytes(d for d in data if d not in b'0123456789\n')

    # Extract counts by mapping a-z to space and splitting
    counts_data = data.translate(table)
    counts = counts_data.split()

    # Precompute repeat cache REP indexed by letter byte (list size 256)
    # REP[c][k] = bytes((c,)) * k for k in 0..128 built once
    REP = [[bytes((i,)) * k for k in range(129)] for i in range(256)]

    # Decode: zip letters and counts
    parts = []
    for c, count_str in zip(letters, counts):
        if len(count_str) == 1:
            # Single digit: use REP cache without int() call
            parts.append(REP[c][count_str[0] - 48])
        elif len(count_str) == 2:
            # Two-digit counts (10-99) are always < 129
            parts.append(REP[c][int(count_str)])
        elif len(count_str) == 3 and count_str < b'129':
            # Three-digit counts (100-128) - lexicographic compare works for same-length
            parts.append(REP[c][int(count_str)])
        else:
            # Counts >= 129 (129-999 or 1000+)
            parts.append(bytes((c,)) * int(count_str))

    # Write output: decoded bytes + exactly one LF
    os.makedirs(output_dir, exist_ok=True)
    out_file = os.path.join(output_dir, f'{in_id}.out')
    with open(out_file, 'wb') as f:
        f.write(b''.join(parts) + b'\n')


if __name__ == '__main__':
    main()