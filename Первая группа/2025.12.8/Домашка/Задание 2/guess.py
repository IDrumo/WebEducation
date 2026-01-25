# nums = list(map(int, input().split(", ")))
nums = [1, 1, 1, 2, 2, 4, 9, 20, 20, 20, 30]
nums = [1, 1, 30]

nums.sort()
ans = []
for i in range(1, nums[len(nums) - 1] + 1):
    ans.append(i)

print(ans)
