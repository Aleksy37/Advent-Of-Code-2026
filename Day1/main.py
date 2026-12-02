def main():
    with open("input.txt") as f:
        lines = f.read().split()
    nums = {}
    for n in lines:
        nums[n] = nums.get(n, 0) + 1
    top3 = sorted(nums, key=nums.get, reverse=True)[:3]
    answer = 1
    for n in top3:
            answer *= int(n)
    print("============ AOC 2026 Day 1 ============")
    print(answer)
main()
