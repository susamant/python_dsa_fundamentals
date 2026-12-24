# 1. Reverse words
# Input: s = "i.like.this.program.very.much"
# Output: "much.very.program.this.like.i"


def reverse_words(s):
    words = s.split(".")
    words = ".".join(words[::-1])
    return words



s = "i.like.this.program.very.much"
result = reverse_words(s)
print(result)


# 2. Roman to Integer
# Input: s = "MCMIV"
# Output: 1904

def roman_to_integer(s):
    pairs = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
    result = 0
    n = len(s) - 1
    for i in range(0,n):
        if pairs[s[i]] < pairs[s[i+1]]:
            result -= pairs[s[i]]
        else:
            result += pairs[s[i]]
    result += pairs[s[-1]]
    return result
s = "MCMIV"
result = roman_to_integer(s)
print(f"Roman to integer result: {result}")

# Another solution:
def romanToInteger(s):
    # code here
    roman = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i in range(0, len(s)):
        if i < len(s) - 1 and roman[s[i]] < roman[s[i + 1]]:
            total = total - roman[s[i]]
        else:
            total = total + roman[s[i]]
    return total

s = "MCMIV"
result = romanToInteger(s)
print(f"Roman to integer result: {result}")


# 3. Panagram Checking
# Input: s = "Bawds jog, flick quartz, vex nymph"
# Output: true

def panagram(s):

    raw = ""
    # pairs = "abcdefghijklmnopqrstuvwxyz"
    for char in s:
        if char.isalpha():
            raw += char.lower()
    print(raw)
    if len(set(raw)) == 26:
        return True
    else:
        return False


s = "Bawds jog, flick quartz, vex nymph"
result = panagram(s)
print("Pangram checking result: ", result)