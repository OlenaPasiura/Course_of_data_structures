import bisect

# def two_sum(filename):

#     with open(filename, "r", encoding="utf-8") as file:
#         numbers = []
#         for line in file:
#             number = int(line.strip())
#             numbers.append(number)

#     numbers.sort()
#     targets = set()
#     left = 0
#     right = len(numbers) - 1
#     while left < right:
#         current_sum = numbers[left] + numbers[right]
#         if current_sum < -10000:
#             left += 1

#         elif current_sum > 10000:
#             right -= 1

#         else:
#             i = left
#             j = right

#             while i < right:
#                 temp_sum = numbers[i] + numbers[right]
#                 if temp_sum > 10000:
#                     break
#                 if temp_sum >= -10000:
#                     targets.add(temp_sum)
#                 i += 1
#             right -= 1
#     return len(targets)

# answer = two_sum("hesh_table_task_data.txt")
# print(answer)


def two_sum(filename):
    with open(filename, "r", encoding="utf-8") as file:
        numbers = sorted(set(int(line.strip()) for line in file))

    targets = set()
    T_MIN = -10000
    T_MAX = 10000

    for x in numbers:
        y_low = T_MIN - x
        y_high = T_MAX - x

        idx_low = bisect.bisect_left(numbers, y_low)
        idx_high = bisect.bisect_right(numbers, y_high)

        for i in range(idx_low, idx_high):
            y = numbers[i]
            if x != y:
                targets.add(x + y)

    return len(targets)

answer = two_sum("hesh_table_task_data.txt")
print(answer)
