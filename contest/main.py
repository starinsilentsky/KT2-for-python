def create_phone_number(lst: list) -> str:
    """Решение для Задачи 1"""
    return f"({lst[0]}{lst[1]}{lst[2]}) {lst[3]}{lst[4]}{lst[5]}-{lst[6]}{lst[7]}{lst[8]}{lst[9]}"


def duplicate_encode(text: str) -> str:
    """Решение для Задачи 2"""
    lower_text = text.lower()
    result = ""

    for char in lower_text:
        if lower_text.count(char) == 1:
            result += "("
        else:
            result += ")"

    return result


def is_valid_walk(walk: list) -> bool:
    """Решение для Задачи 3"""
    if len(walk) != 10:
        return False

    x = 0
    y = 0

    for step in walk:
        if step == "n":
            y += 1
        elif step == "s":
            y -= 1
        elif step == "e":
            x += 1
        elif step == "w":
            x -= 1

    return x == 0 and y == 0


def move_zeros(lst: list) -> list:
    """Решение для Задачи 4"""
    non_zeros = [x for x in lst if x != 0 or isinstance(x, bool)]
    zeros = [x for x in lst if x == 0 and not isinstance(x, bool)]
    return non_zeros + zeros


def find_uniq(lst: list):
    """Решение для Задачи 5"""
    a, b, c = lst[0], lst[1], lst[2]

    if a == b:
        common = a
    elif a == c:
        common = a
    else:
        common = b

    for num in lst:
        if num != common:
            return num