def insert_sorted_desc(lst, val):
    lst.append(val)
    i = len(lst) - 1
    while i > 0 and lst[i] > lst[i - 1]:
        lst[i], lst[i - 1] = lst[i - 1], lst[i]
        i -= 1

def insert_sorted_asc(lst, val):
    lst.append(val)
    i = len(lst) - 1
    while i > 0 and lst[i] < lst[i - 1]:
        lst[i], lst[i - 1] = lst[i - 1], lst[i]
        i -= 1
lo = []
hi = []
total = 0

with open('mediana_task_week3.txt', encoding='utf-8') as f:
    for line in f:
        x = int(line.strip())

        if not lo or x <= lo[0]:
            insert_sorted_desc(lo, x)
        else:
            insert_sorted_asc(hi, x)

        if len(lo) > len(hi) + 1:
            insert_sorted_asc(hi, lo.pop(0))
        elif len(hi) > len(lo):
            insert_sorted_desc(lo, hi.pop(0))

        total += lo[0]

print(total % 10000)
