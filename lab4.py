def activity_selection(activities):
    if not activities:
        return []

    activities.sort(key=lambda x: x[1])
    selected = [activities[0]]
    last_finish = activities[0][1]
    for i in range(1, len(activities)):
        start, finish = activities[i]
        if start >= last_finish:
            selected.append((start, finish))
            last_finish = finish
    return selected

# Test case 1
print("=== Test Activity Selection ===")
activities1 = [
(1, 4), # A1
(3, 5), # A2
(0, 6), # A3
(5, 7), # A4
(3, 9), # A5
(5, 9), # A6
(6, 10), # A7
(8, 11), # A8
(8, 12), # A9
(2, 14), # A10
(12, 16) # A11
]
result1 = activity_selection(activities1)
print(f"Hoạt động được chọn: {result1}")
print(f"Số lượng: {len(result1)}") # Kỳ vọng: 4
# Test case 2
activities2 = [
(1, 3),
(2, 4),
(3, 5),
(4, 6)
]
result2 = activity_selection(activities2)
print(f"\nHoạt động được chọn: {result2}")
print(f"Số lượng: {len(result2)}") # Kỳ vọng: 2

def coin_change_greedy(amount, coins):
    coins.sort(reverse=True)
    count = 0
    result = []

    for coin in coins:
        while amount >= coin:
            result.append(coin)
            amount -= coin
            count += 1
    if amount == 0:
        return count, result
    else:
        return -1, []

# Test case 1: Hệ tiền chuẩn (Greedy ĐÚNG)
print("\n=== Test Coin Change Greedy ===")
print("Test 1: Hệ tiền chuẩn [25, 10, 5, 1]")
amount1 = 63
coins1 = [25, 10, 5, 1]
count1, result1 = coin_change_greedy(amount1, coins1)
print(f"Số tiền: {amount1}")
print(f"Số xu: {count1}")
print(f"Chi tiết: {result1}")
# Kỳ vọng: 6 xu [25, 25, 10, 1, 1, 1]
# Test case 2: Hệ tiền chuẩn khác
print("\nTest 2: Hệ tiền VN [500, 200, 100, 50, 20, 10]")
amount2 = 370
coins2 = [500, 200, 100, 50, 20, 10]
count2, result2 = coin_change_greedy(amount2, coins2)
print(f"Số tiền: {amount2}")
print(f"Số xu: {count2}")
print(f"Chi tiết: {result2}")
# Kỳ vọng: 4 xu [200, 100, 50, 20]
# Test case 3: Hệ mệnh giá lạ (Greedy SAI!)
print("\nTest 3: Hệ mệnh giá lạ [25, 10, 1]")

amount3 = 30
coins3 = [25, 10, 1]
count3, result3 = coin_change_greedy(amount3, coins3)
print(f"Số tiền: {amount3}")
print(f"Số xu: {count3}")
print(f"Chi tiết: {result3}")
print("⚠️ CHÚ Ý: Greedy cho 6 xu [25,1,1,1,1,1]")
print(" Nhưng tối ưu là 3 xu [10,10,10]!")
print(" → Greedy SAI với hệ mệnh giá này!")

def fractional_knapsack(capacity, items):
    items_with_ratio = []
    for weight, value in items:
        ratio = value / weight
        items_with_ratio.append((weight, value, ratio))
    items_with_ratio.sort(key=lambda x: x[2], reverse=True)
    total_value = 0.0
    remaining_capacity = capacity
    result = []
    for weight, value, ratio in items_with_ratio:
        if remaining_capacity == 0:
            break
        if weight <= remaining_capacity:

            total_value += value
            remaining_capacity -= weight
            result.append((weight, value, 1.0))
        else:
            fraction = remaining_capacity / weight
            total_value += value * fraction
            result.append((weight, value, fraction))
            remaining_capacity = 0
    return total_value, result

# Test case 1
print("\n=== Test Fractional Knapsack ===")
capacity1 = 50
items1 = [
(10, 60), # ratio = 6.0
(20, 100), # ratio = 5.0
(30, 120) # ratio = 4.0
]
total1, result1 = fractional_knapsack(capacity1, items1)
print(f"Sức chứa: {capacity1}")
print(f"Giá trị tối đa: {total1}")
print(f"Chi tiết:")
for weight, value, fraction in result1:
    print(f" Vật (w={weight}, v={value}): Lấy {fraction*100:.1f}%")
# Kỳ vọng: 240 (lấy hết vật 1 và 2, lấy 2/3 vật 3)
# Test case 2
capacity2 = 60
items2 = [
(10, 500), # ratio = 50
(20, 300), # ratio = 15
(30, 400) # ratio = 13.33
]
total2, result2 = fractional_knapsack(capacity2, items2)
print(f"\nSức chứa: {capacity2}")

print(f"Giá trị tối đa: {total2}")
print(f"Chi tiết:")
for weight, value, fraction in result2:
    print(f" Vật (w={weight}, v={value}): Lấy {fraction*100:.1f}%")

def min_intervals_remove(intervals):
    if not intervals:
        return 0
    max_keep = activity_selection(intervals)
    num_remove = len(intervals) - len(max_keep)
    return num_remove

# Test case 1
print("\n=== Test Minimum Intervals Remove ===")
intervals1 = [
(1, 2),
(2, 3),
(3, 4),
(1, 3)
]
result1 = min_intervals_remove(intervals1)
print(f"Intervals: {intervals1}")
print(f"Số khoảng cần xóa: {result1}")
print(f"Giải thích: Có thể giữ 3 khoảng [1,2], [2,3], [3,4]")
print(f" → Xóa 1 khoảng [1,3]")
# Kỳ vọng: 1

# Test case 2
intervals2 = [
(1, 2),
(1, 2),
(1, 2)
]
result2 = min_intervals_remove(intervals2)
print(f"\nIntervals: {intervals2}")
print(f"Số khoảng cần xóa: {result2}")
print(f"Giải thích: Chỉ giữ được 1 khoảng → xóa 2")
# Kỳ vọng: 2
# Test case 3
intervals3 = [
(1, 100),
(11, 22),
(1, 11),
(2, 12)
]
result3 = min_intervals_remove(intervals3)
print(f"\nIntervals: {intervals3}")
print(f"Số khoảng cần xóa: {result3}")
# Kỳ vọng: 2

import heapq
from os import times
import time

def min_meeting_rooms(meetings):
    if not meetings:
        return 0

    meetings.sort(key=lambda x: x[0])
    heap = []

    heapq.heappush(heap, meetings[0][1])
    for start, end in meetings[1:]:
        if start >= heap[0]:
            heapq.heappop(heap)
        heapq.heappush(heap, end)

    return len(heap)

# Test case 1
print("\n=== Test Minimum Meeting Rooms ===")
meetings1 = [
(0, 30),
(5, 10),
(15, 20)
]
result1 = min_meeting_rooms(meetings1)
print(f"Meetings: {meetings1}")
print(f"Số phòng cần: {result1}")
# test case 2
meetings2 = [
(7, 10),
(2, 4)
]
result2 = min_meeting_rooms(meetings2)
print(f"\nMeetings: {meetings2}")
print(f"Số phòng cần: {result2}")
# test case 3
meetings3 = [
(1, 5),
(2, 6),
(3, 7),
(4, 8)
]
result3 = min_meeting_rooms(meetings3)
print(f"\nMeetings: {meetings3}")
print(f"Số phòng cần: {result3}")

def coin_change_dp(amount, coins):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if coin <= i:
                dp[i] = min(
                    dp[i],
                    dp[i - coin] + 1
                )
    if dp[amount] == float('inf'):
        return -1

    return dp[amount]

def compare_coin_change(amount, coins):
    print(f"\n{'='*60}")
    print(f"So sánh Coin Change: amount={amount}, coins={coins}")
    print(f"{'='*60}")
    print("\n[^1] GREEDY:")

    start = time.time()
    greedy_result, greedy_detail = coin_change_greedy(amount, coins)
    greedy_time = time.time() - start

    print(f"Kết quả: {greedy_result} xu")
    print(f"Chi tiết: {greedy_detail}")
    print(f"Thời gian: {greedy_time:.6f}s")
    print("\n[^2] DYNAMIC PROGRAMMING:")

    start = time.time()
    dp_result = coin_change_dp(amount, coins)
    dp_time = time.time() - start

    print(f"Kết quả: {dp_result} xu")
    print(f"Thời gian: {dp_time:.6f}s")
    print("\n[^3] SO SÁNH:")
    if greedy_result == dp_result:
        print("✅ Greedy ĐÚNG - cho kết quả tối ưu!")
    else:
        print("❌ Greedy SAI - không cho kết quả tối ưu!")
    if greedy_time > 0:
        print(f"Tốc độ: Greedy nhanh hơn {dp_time/greedy_time:.2f}x")
    else:
        print("Tốc độ: Greedy gần như tức thời (≈ 0s)")

# Test case 1: Hệ tiền chuẩn (Greedy ĐÚNG)
compare_coin_change(67, [25, 10, 5, 1])
# Test với hệ mệnh giá lạ
compare_coin_change(30, [25, 10, 1])

def find_content_children(greed, cookies):
    greed.sort()
    cookies.sort()
    i = 0
    j = 0

    while i < len(greed) and j < len(cookies):
        if cookies[j] >= greed[i]:
            i += 1
        j += 1
    return i

# Test case 1
print("\n=== Test Find Content Children ===")
greed1 = [1, 2, 3]
cookies1 = [1, 1]
result1 = find_content_children(greed1, cookies1)
print(f"Greed: {greed1}")
print(f"Cookies: {cookies1}")
print(f"Số trẻ em được no đủ: {result1}")

import random

def generate_test_data(n):
    activities = []
    for i in range(n):
        start = random.randint(0, 100)
        duration = random.randint(1, 20)
        end = start + duration
        activities.append((start, end))
    return activities

def benchmark_activity_selection(sizes):
    times = []
    for size in sizes:
        activities = generate_test_data(size)
        start = time.time()
        activity_selection(activities)
        elapsed = time.time() - start
        times.append(elapsed)
        print(f"n={size}: {elapsed:.6f}s")
    return times
# Test
sizes = [100, 500, 1000, 5000, 10000]
times = benchmark_activity_selection(sizes)