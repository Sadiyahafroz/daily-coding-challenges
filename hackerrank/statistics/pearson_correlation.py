# Pearson's correlation coefficient from scratch

a = [15, 12, 8, 8, 7, 7, 7, 6, 5, 3]
b = [10, 25, 17, 11, 13, 17, 20, 13, 9, 15]

a_mean = sum(a) / len(a)
b_mean = sum(b) / len(b)

num = sum((x - a_mean) * (y - b_mean) for x, y in zip(a, b))
dena = sum((x - a_mean) ** 2 for x in a)
denb = sum((y - b_mean) ** 2 for y in b)
den = (dena * denb) ** 0.5

r = num / den
print(f"{r:.3f}")
