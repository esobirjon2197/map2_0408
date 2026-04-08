
# 11-m
roy = [2, 4, 6, 8]
print(roy)

t = list(map(lambda el: el + 1, roy))
print(t)


# 12-m
roy = ["a", "b", "c"]
print(roy)

t = list(map(lambda el: el * 3, roy))
print(t)


# 13-m
roy = [7, 14, 21]
print(roy)

t = list(map(lambda el: el / 7, roy))
print(t)


# 14-m
roy = ["Python", "Java", "C++"]
print(roy)

t = list(map(lambda el: el.lower(), roy))
print(t)


# 15-m
roy = [1, 2, 3, 4]
print(roy)

t = list(map(lambda el: f"son: {el}", roy))
print(t)


# 16-m
roy = ["10", "20", "30"]
print(roy)

t = list(map(lambda el: int(el), roy))
print(t)


# 17-m
roy = [9, 16, 25]
print(roy)

t = list(map(lambda el: el ** 0.5, roy))
print(t)


# 18-m
roy = ["olma", "anor", "uzum"]
print(roy)

t = list(map(lambda el: el[0], roy))
print(t)


# 19-m
roy = [11, 22, 33, 44]
print(roy)

t = list(map(lambda el: str(el), roy))
print(t)


# 20-m
roy = ["python", "map", "function"]
print(roy)

t = list(map(lambda el: len(el) * 2, roy))
print(t)
