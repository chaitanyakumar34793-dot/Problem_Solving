# Reverse the alphabet case of a given string. Uppercase letters become lowercase and vice versa.

def swapcase(s):
    result = ""

    for i in range(len(s)):
        if s[i].islower():
            result += s[i].upper()
        else:
            result += s[i].lower()

        return result

if __name__ == "__main__":
    print("Please provide your string")
    s = input()
    result = s.swapcase()
    print(result)