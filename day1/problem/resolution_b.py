from py_compile import main


def main():
    num_start = 50
    num = num_start
    password = 0
    with open("input.txt", "r") as f:
        lines = f.read().splitlines()

    for line in lines:
        letter = line[0]
        digits = int(line[1:])
        rem = num%100
        if letter == "L":
            print("L:   ", "num", num, "digits", digits, "rem", rem, "password", password)
            if (digits > rem and rem > 0):
                num = 0
                password += 1
                digits -= rem
            if digits> 100:
                password += digits//100
                digits -= (digits//100)*100
            num -= digits
            print("num after L: ", num)
            if num < 0:
                num = 100 + num
            print("after L:     ", "password", password, "num", num)
        else:
            print("R:   ", "num", num, "digits", digits, "rem", rem, "password", password)
            if (digits > (100-rem) and rem > 0):
                num = 0
                password += 1
                digits -= (100-rem)
            if digits> 100:
                password += digits//100
                digits -= (digits//100)*100
            num += digits
            print("num after R: ", num)
            print("after R: ", "password", password, "num", num)
        if num %100 == 0:
            password += 1

    print(password)

main()