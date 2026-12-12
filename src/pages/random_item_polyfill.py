L = [63.7,   70.5,   85.2,   76.8,   78.9,   74.6,    58.5,    60.6,    66.7,   65.6   ]
C = [0.237,  0.213,  0.199,  0.233,  0.154,  0.16,    0.233,   0.25,    0.295,  0.241  ]
H = [25.331, 47.604, 91.936, 130.85, 211.53, 232.661, 277.117, 292.717, 322.15, 354.308]

print("--L: calc(")
for idx, value in enumerate(L, 0):
    prefix = "  + "
    if idx == 0:
        prefix = "    "
    print(prefix + str(value) + " * max(0, 1 - abs(var(--i) - " + str(idx + 1) + "))")
print(");")

print("--C: calc(")
for idx, value in enumerate(C, 0):
    prefix = "  + "
    if idx == 0:
        prefix = "    "
    print(prefix + str(value) + " * max(0, 1 - abs(var(--i) - " + str(idx + 1) + "))")
print(");")

print("--H: calc(")
for idx, value in enumerate(H, 0):
    prefix = "  + "
    if idx == 0:
        prefix = "    "
    print(prefix + str(value) + " * max(0, 1 - abs(var(--i) - " + str(idx + 1) + "))")
print(");")