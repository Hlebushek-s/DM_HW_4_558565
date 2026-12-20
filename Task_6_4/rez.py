# Разбираем DIMACS без комментариев
def parse_dimacs(source):
    with open(source, encoding="utf-8") as f:
        text = f.read()

    num_vars = None
    clauses = []
    current = []

    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if line.startswith("p"):
            parts = line.split()
            num_vars = int(parts[2])
            continue
        for token in line.split():
            lit = int(token)
            if lit == 0:
                clauses.append(current)
                current = []
            else:
                current.append(lit)

    return num_vars, clauses

# Добавляем резолюцию в список клауз
def resolve_on(clauses, i, j, lit):

    s1, s2 = set(clauses[i - 1]), set(clauses[j - 1])

    if lit in s1 and -lit in s2:
        pass
    elif lit in s2 and -lit in s1:
        s1, s2 = s2, s1
    else:
        raise ValueError(
            f"Нельзя разрешить по {lit}"
        )

    res = (s1 - {lit}) | (s2 - {-lit})
    res = sorted(res, key=abs)
    clauses.append(res)
    return len(clauses), res


# проверяем, что резольвента пуста
def is_contradiction(clauses, i, j):
    s1, s2 = set(clauses[i - 1]), set(clauses[j - 1])
    pivots = [l for l in s1 if -l in s2]
    if len(pivots) != 1:
        return False

    p = pivots[0]
    res = (s1 - {p}) | (s2 - {-p})
    return not res


print ('''
Сначала введите название файла DIMACS.cnf (он должен быть без комментариев)
После вводите своё доказательство в формате <i j l>, где
i, j - номера клауз
l - литерал, по которому создать резольвенту
если l = 0 -- будет проверка на пустую резольвенту''')
source = input()
n, cnf = parse_dimacs(source)
for i in range(len(cnf)):
    print(i+1, ":  ", *cnf[i])

flag = True
while flag:
    i, j, lit = map(int, input().split())
    if lit == 0:
        try:
            if is_contradiction(cnf, i, j):
                print("Резольвента 0. Всё верно")
                flag = False
            else:
                print("Резольвента не 0. Продолжайте поиск")
        except ValueError as err:
            print(f"Ошибка: {err}")
            continue
    else:
        try:
            numb, rez = resolve_on(cnf, i, j, lit)
            print(numb, ": ", *rez)
        except ValueError as err:
            print(f"Ошибка: {err}")
            continue
