# You are given a string. Split the string on a " " (space) delimiter and join using a - hyphen.

def result(s):

      split_string = s.split()
      joined_string = "-".join(split_string)

      return joined_string

if __name__ == "__main__":
    print("Please provide your string")
    s = input()
    print(result(s))
