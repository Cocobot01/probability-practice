"""Check the answer by going through every PIN from 0000 to 9999."""
by_formula = 10 * 9 * 8 * 7
by_listing = sum(1 for n in range(10_000) if len(set(f"{n:04d}")) == 4)

print("Multiplying:", by_formula)
print("Checking every PIN:", by_listing)
assert by_formula == by_listing == 5040
