# ================================================================
# CS 101 — Functions Assignment
# Instructions:
#   1. Read each problem's docstring carefully.
#   2. Write your solution inside the function body.
#   3. Uncomment the code block to check your work.
#   4. Do NOT change the function signatures.
# ================================================================


# ----------------------------------------------------------------
# PROBLEM 1 — grade_classifier (if/elif/else)
# ----------------------------------------------------------------
def grade_classifier(score):
    """
    Given an integer score 0-100, return a letter grade:
      90-100 -> 'A'
      80-89  -> 'B'
      70-79  -> 'C'
      60-69  -> 'D'
      below 60 -> 'F'
    If score is outside 0-100, return 'Invalid'.
    """
    pass
    # if score < 0 or score > 100:
    #     return 'Invalid'
    # elif score >= 90:
    #     return 'A'
    # elif score >= 80:
    #     return 'B'
    # elif score >= 70:
    #     return 'C'
    # elif score >= 60:
    #     return 'D'
    # else:
    #     return 'F'

# print(grade_classifier(95))   # A
# print(grade_classifier(72))   # C
# print(grade_classifier(101))  # Invalid


# ----------------------------------------------------------------
# PROBLEM 2 — running_average (lists + loops)
# ----------------------------------------------------------------
def running_average(nums):
    """
    Given a list of numbers, return a NEW list where element i is
    the average of nums[0..i]. Return [] for an empty list.
    Example: running_average([2, 4, 6]) -> [2.0, 3.0, 4.0]
    """
    pass
    # averages = []
    # total = 0
    # for i in range(len(nums)):
    #     total += nums[i]
    #     averages.append(total / (i + 1))
    # return averages

# print(running_average([2, 4, 6]))   # [2.0, 3.0, 4.0]
# print(running_average([]))          # []


# ----------------------------------------------------------------
# PROBLEM 3 — is_anagram (strings, sorting/counting)
# ----------------------------------------------------------------
def is_anagram(a, b):
    """
    Return True if strings a and b are anagrams (same letters, same
    counts), ignoring case and spaces. Otherwise False.
    Example: is_anagram("Listen", "Silent") -> True
    Example: is_anagram("hello", "world")   -> False
    """
    pass
    # a_letters = [c.lower() for c in a if c.isalpha()]
    # b_letters = [c.lower() for c in b if c.isalpha()]
    # a_letters.sort()
    # b_letters.sort()
    # return a_letters == b_letters

# print(is_anagram("Listen", "Silent"))  # True
# print(is_anagram("hello", "world"))    # False


# ----------------------------------------------------------------
# PROBLEM 4 — second_largest (lists + edge cases)
# ----------------------------------------------------------------
def second_largest(nums):
    """
    Return the second largest DISTINCT number in nums.
    Return None if it does not exist (fewer than 2 distinct values).
    Do NOT use sorted() or max().
    Example: second_largest([4, 1, 7, 7, 3]) -> 4
    Example: second_largest([5, 5, 5])       -> None
    """
    pass
    # biggest = None
    # second = None
    # for n in nums:
    #     if biggest is None or n > biggest:
    #         if biggest is not None and n != biggest:
    #             second = biggest
    #         biggest = n
    #     elif n != biggest and (second is None or n > second):
    #         second = n
    # return second

# print(second_largest([4, 1, 7, 7, 3]))  # 4
# print(second_largest([5, 5, 5]))        # None


# ----------------------------------------------------------------
# PROBLEM 5 — caesar_cipher (strings, modular arithmetic)
# ----------------------------------------------------------------
def caesar_cipher(text, shift):
    """
    Return text with each alphabetic character shifted forward by
    `shift` positions in the alphabet, preserving case. Non-letters
    (spaces, digits, punctuation) are unchanged. shift may be negative
    or larger than 26.
    Example: caesar_cipher("Abc Xyz!", 3) -> "Def Abc!"
    """
    pass
    # shift = shift % 26
    # out = ''
    # for ch in text:
    #     if ch.islower():
    #         out += chr((ord(ch) - 97 + shift) % 26 + 97)
    #     elif ch.isupper():
    #         out += chr((ord(ch) - 65 + shift) % 26 + 65)
    #     else:
    #         out += ch
    # return out

# print(caesar_cipher("Abc Xyz!", 3))   # Def Abc!
# print(caesar_cipher("Abc Xyz!", -3))  # Xyz Uvw!


# ----------------------------------------------------------------
# PROBLEM 6 — flatten (nested lists, recursion)
# ----------------------------------------------------------------
def flatten(nested):
    """
    Given an arbitrarily nested list, return a flat list containing
    all elements in order. Must handle any depth of nesting.
    Example: flatten([1, [2, [3, 4]], 5]) -> [1, 2, 3, 4, 5]
    """
    pass
    # flat = []
    # for item in nested:
    #     if isinstance(item, list):
    #         flat += flatten(item)
    #     else:
    #         flat.append(item)
    # return flat

# print(flatten([1, [2, [3, 4]], 5]))  # [1, 2, 3, 4, 5]


# ----------------------------------------------------------------
# PROBLEM 7 — merge_dicts (dictionaries)
# ----------------------------------------------------------------
def merge_dicts(d1, d2):
    """
    Merge two dictionaries and return a NEW dictionary. For keys in
    both, ADD their values (assuming numeric values). Do not modify
    the input dictionaries.
    Example: merge_dicts({'a': 1, 'b': 2}, {'b': 3, 'c': 4})
             -> {'a': 1, 'b': 5, 'c': 4}
    """
    pass
    # merged = {}
    # for k in d1:
    #     merged[k] = d1[k]
    # for k in d2:
    #     if k in merged:
    #         merged[k] += d2[k]
    #     else:
    #         merged[k] = d2[k]
    # return merged

# print(merge_dicts({'a': 1, 'b': 2}, {'b': 3, 'c': 4}))  # {'a': 1, 'b': 5, 'c': 4}


# ----------------------------------------------------------------
# PROBLEM 8 — prime_factors (math, loops)
# ----------------------------------------------------------------
def prime_factors(n):
    """
    Return a list of the prime factors of integer n >= 2, in
    non-decreasing order (with repetition).
    Return [] for n < 2.
    Example: prime_factors(60) -> [2, 2, 3, 5]
    Example: prime_factors(13) -> [13]
    """
    pass
    # if n < 2:
    #     return []
    # factors = []
    # divisor = 2
    # while divisor * divisor <= n:
    #     while n % divisor == 0:
    #         factors.append(divisor)
    #         n = n // divisor
    #     divisor += 1
    # if n > 1:
    #     factors.append(n)
    # return factors

# print(prime_factors(60))  # [2, 2, 3, 5]
# print(prime_factors(13))  # [13]


# ----------------------------------------------------------------
# PROBLEM 9 — group_by_length (dictionaries + lists)
# ----------------------------------------------------------------
def group_by_length(words):
    """
    Given a list of words, return a dict mapping each length to the
    list of words of that length (preserving original order).
    Example: group_by_length(["a", "bb", "cc", "ddd"])
             -> {1: ["a"], 2: ["bb", "cc"], 3: ["ddd"]}
    """
    pass
    # result = {}
    # for word in words:
    #     length = len(word)
    #     if length not in result:
    #         result[length] = []
    #     result[length].append(word)
    # return result

# print(group_by_length(["a", "bb", "cc", "ddd"]))
# # {1: ['a'], 2: ['bb', 'cc'], 3: ['ddd']}


# ----------------------------------------------------------------
# PROBLEM 10 — validate_brackets (stacks)
# ----------------------------------------------------------------
def validate_brackets(s):
    """
    Return True if the brackets in s are balanced, where brackets are
    (), [], {}. Ignore all other characters. Return False otherwise.
    Example: validate_brackets("a(b[c]{d})") -> True
    Example: validate_brackets("(]")        -> False
    Example: validate_brackets("(()")       -> False
    """
    pass
    # match = {')': '(', ']': '[', '}': '{'}
    # stack = []
    # for ch in s:
    #     if ch in '([{':
    #         stack.append(ch)
    #     elif ch in ')]}':
    #         if len(stack) == 0 or stack[-1] != match[ch]:
    #             return False
    #         stack.pop()
    # return len(stack) == 0

# print(validate_brackets("a(b[c]{d})"))  # True
# print(validate_brackets("(]"))          # False
# print(validate_brackets("(()"))         # False