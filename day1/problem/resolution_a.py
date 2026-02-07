from py_compile import main


def main():
    num_start = 50
    num = num_start
    password = 0
    with open("input.txt", "r") as f:
        lines = f.read().splitlines()

    for line in lines:
        letter = line[0]
        digits = line[1:]

        if letter == "L":
            num -= int(digits)
        elif letter == "R":
            num += int(digits)
        if num %100 == 0:
            password += 1

    print(password)

main()