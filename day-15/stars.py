def stars(n):
    for i in range(n):
        yield "*" * (i + 1)

for star in stars(3):
    print(star)