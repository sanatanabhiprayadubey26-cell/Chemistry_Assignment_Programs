
print("===== FIRST 20 ELEMENTS DATABASE =====")

elements = [
    (1, "H", "1s1", 1),
    (2, "He", "1s2", 2),
    (3, "Li", "1s2 2s1", 1),
    (4, "Be", "1s2 2s2", 2),
    (5, "B", "1s2 2s2 2p1", 3),
    (6, "C", "1s2 2s2 2p2", 4),
    (7, "N", "1s2 2s2 2p3", 5),
    (8, "O", "1s2 2s2 2p4", 6),
    (9, "F", "1s2 2s2 2p5", 7),
    (10, "Ne", "1s2 2s2 2p6", 8),
    (11, "Na", "1s2 2s2 2p6 3s1", 1),
    (12, "Mg", "1s2 2s2 2p6 3s2", 2),
    (13, "Al", "1s2 2s2 2p6 3s2 3p1", 3),
    (14, "Si", "1s2 2s2 2p6 3s2 3p2", 4),
    (15, "P", "1s2 2s2 2p6 3s2 3p3", 5),
    (16, "S", "1s2 2s2 2p6 3s2 3p4", 6),
    (17, "Cl", "1s2 2s2 2p6 3s2 3p5", 7),
    (18, "Ar", "1s2 2s2 2p6 3s2 3p6", 8),
    (19, "K", "1s2 2s2 2p6 3s2 3p6 4s1", 1),
    (20, "Ca", "1s2 2s2 2p6 3s2 3p6 4s2", 2)
]

print("Atomic No.  Symbol  Electronic Configuration  Valence")

for element in elements:
    print(element[0], "       ", element[1],
          "     ", element[2], "       ", element[3])
