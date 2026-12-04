#!/usr/bin/env python3

# Multiples of 3 or 5
# If we list all the natural numbers below 10 that are multiples of
# 3 or 5, we get 3, 5, 6, and 9. The sum of these multiples is 23.

# Find the sum of all the multiples of 3 or 5 below 1000.
def multiples(limit):
	total = 0
	for k in range(limit):
		if k % 3 == 0 or k % 5 == 0:
			total += k;
	return total;

print(multiples(1000))
