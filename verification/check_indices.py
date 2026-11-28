"""Check the selected-time indexing and all nontrivial root-of-unity residues."""

for m in range(5):
    for width in range(1, 7):
        exponent = m + width
        size = 2**width
        times = [2**m * index for index in range(size)]
        assert len(set(times)) == size
        assert times[-1] == 2**exponent - 2**m < 2**exponent
        for difference in range(1, size):
            counts = [0] * size
            for digit in range(size):
                counts[(difference * digit) % size] += 1
            shift = difference % size
            assert shift != 0
            assert all(counts[index] == counts[(index + shift) % size] for index in range(size))
print("Checked 30 finite indexing cases and every nonzero Fourier frequency.")
