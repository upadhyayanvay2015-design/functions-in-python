def greet(name):
    print("Hello, " + name + ".Good evening!")

greet("Anvay")


def abs_value(num):
    if num >= 0:
        return num
    else:
        return -num

print("Absolute value of", -5, "is", abs_value(-5))
print("Absolute value of -189:", abs_value(-189))


def ispal(string):
    left_pos = 0
    right_pos = len(string) - 1
    while left_pos < right_pos:
        if string[left_pos] != string[right_pos]:
            return False
        left_pos += 1
        right_pos -= 1
    return True
print("Is 'radar' a palindrome?", ispal("radar"))
print("Is 'malayalam' a palindrome?", ispal("malayalam"))