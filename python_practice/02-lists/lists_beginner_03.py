movies = []

title_1 = input("Movie 1: ")
movies.append(title_1)
title_2 = input("Movie 2: ")
movies.append(title_2)
title_3 = input("Movie 3: ")
movies.append(title_3)


print(f"Movies: {movies}")
print(f"Total movies: {len(movies)}")
print(f"Last added: {movies[-1]}")