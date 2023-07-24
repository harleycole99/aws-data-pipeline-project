import random

def pair_names(names):
    random.shuffle(names)
    pairs = []
    for i in range(0, 6, 2):
        pairs.append((names[i], names[i+1]))
    return pairs

names = ["Harry", "Holly", "Harley", "Amreet", "Valentine", "David"]
pairs = pair_names(names)
print(pairs)
