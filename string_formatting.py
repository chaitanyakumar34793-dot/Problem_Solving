#You are given the firstname and lastname of a person on two different lines. Your task is to read them and print the following:

#Hello firstname lastname! You just delved into python.


def string_format(first_name, last_name):
    print(f"Hello {first_name} {last_name}! You just delved into python.")

if __name__ == "__main__":
    print("please provide your first name")
    first_name = input()
    print("please provide your last name")
    last_name = input()
    string_format(first_name, last_name)
