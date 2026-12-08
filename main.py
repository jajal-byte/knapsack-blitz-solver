import os
import sys
from bisect import bisect_right


def capacity_dp(items, capacity):
    dp = [-1] * (capacity + 1)
    dp[0] = 0
    reachable_weight = 0
    for weight, value in items:
        reachable_weight += weight
        upper = min(capacity, reachable_weight)
        for room in range(upper, weight - 1, -1):
            previous = dp[room - weight]
            if previous >= 0:
                candidate = previous + value
                if candidate > dp[room]:
                    dp[room] = candidate
    best = 0
    for value in dp:
        if value > best:
            best = value
    return best


def half_sums(items, capacity):
    sums = [(0, 0)]
    for weight, value in items:
        old_len = len(sums)
        for i in range(old_len):
            w, v = sums[i]
            nw = w + weight
            if nw <= capacity:
                sums.append((nw, v + value))
    return sums


def meet_in_middle(items, capacity):
    mid = len(items) // 2
    left = half_sums(items[:mid], capacity)
    right = half_sums(items[mid:], capacity)
    right.sort()
    weights = []
    best_values = []
    best = -1
    for weight, value in right:
        if value > best:
            weights.append(weight)
            best_values.append(value)
            best = value
    answer = 0
    for weight, value in left:
        i = bisect_right(weights, capacity - weight) - 1
        if i >= 0:
            total = value + best_values[i]
            if total > answer:
                answer = total
    return answer


def solve_case(items, capacity):
    if not items or capacity == 0:
        return 0
    total_weight = 0
    total_value = 0
    for weight, value in items:
        total_weight += weight
        total_value += value
    if total_weight <= capacity:
        return total_value

    n = len(items)
    cap_cost = n * capacity
    val_cost = n * total_value
    # Prefer a DP when its estimated cell work is below MITM's subset work.
    mitm_cost = (1 << ((n + 1) // 2)) + (1 << (n // 2)) if n <= 30 else 10**30
    if cap_cost <= 2_000_000 and cap_cost <= val_cost and cap_cost <= mitm_cost:
        return capacity_dp(items, capacity)
    if val_cost <= 2_000_000 and val_cost <= mitm_cost:
        return value_dp_with_capacity(items, total_value, capacity)
    if n <= 30:
        return meet_in_middle(items, capacity)
    if cap_cost <= 2_000_000:
        return capacity_dp(items, capacity)
    return value_dp_with_capacity(items, total_value, capacity)


def value_dp_with_capacity(items, total_value, capacity):
    inf = 10**30
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    reachable_value = 0
    for weight, value in items:
        reachable_value += value
        upper = min(total_value, reachable_value)
        for val in range(upper, value - 1, -1):
            candidate = dp[val - value] + weight
            if candidate < dp[val]:
                dp[val] = candidate
    for val in range(total_value, -1, -1):
        if dp[val] <= capacity:
            return val
    return 0


def main():
    input_dir = '/input'
    entries = [entry for entry in os.scandir(input_dir) if entry.is_file()]
    if not entries:
        return
    source = entries[0].path
    with open(source, 'rb') as f:
        data = f.read()
    numbers = iter(map(int, data.split()))
    test_count = next(numbers)
    answers = []
    for _ in range(test_count):
        count = next(numbers)
        capacity = next(numbers)
        items = []
        for _ in range(count):
            weight = next(numbers)
            value = next(numbers)
            if weight <= capacity and value:
                items.append((weight, value))
        answers.append(str(solve_case(items, capacity)))
    output_dir = '/output'
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, os.path.splitext(os.path.basename(source))[0] + '.out')
    with open(output_path, 'w', encoding='ascii', newline='\n') as f:
        f.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
