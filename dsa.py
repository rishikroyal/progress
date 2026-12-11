'''
class Solution:
    def twoSum(nums, target):
        for i in nums:
            if target - i in nums:
                if target - i == i:
                    if nums.count(i) > 1:
                        first_idx = nums.index(i)
                        second_idx = nums.index(i, first_idx + 1)
                        return [first_idx, second_idx]
                else:
                    return [nums.index(i), nums.index(target - i)]
    nums = [2,7,11,15]
    target = 9
    print(twoSum(nums,target))

def groupAnagrams(strs):
    dic={}
    for words in strs:
        key ="".join(sorted(words))
        if key in dic:
            dic[key].append(words)
        else:
            dic[key] =[words]

    return list(dic.values())
strs = ["eat","tea","tan","ate","nat","bat"]
print(groupAnagrams(strs))


def topKFrequent(nums, k):
    dic = {}
    for i in nums:
        if i not in dic.keys():
            dic[i] = nums.count(i)
    dic = dict(sorted(dic.items(), key=lambda x: x[1], reverse=True))
    l = list(dic.keys())
    return l[:k]
print(topKFrequent([3,0,1,0],1))


def palindrome(s):
    c = ""
    for i in s:
        if i.isalnum():
            c+=(i.lower())
    l = 0
    r = len(c)-1
    p = True
    while l < r:
        if c[l] != c[r]:
            p = False
            break
        l += 1
        r -= 1
    return p
s = "A man, a plan, a canal: Panama"
print(palindrome(s))

'''
def area(nums):
    hi = 0
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            wid = j-i
            hei = min(nums[i],nums[j])
            are = wid * hei
            if are > hi:
                hi = are
    return hi
nums = [1,1]
print(area(nums))