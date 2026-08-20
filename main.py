def tech_no(num: int):
    if len(str(num)) % 2 != 0:
        print("its length not a even no so it is not a tech number!")
        return
    half: int = len(str(num)) // 2
    first_half : int = num // (10**half)
    second_half  : int = num % (10**half)
    first_half += second_half
    first_half = first_half**2
    return first_half


def main():
    num: int = int(input("Enter a Number:").strip())
    if num == tech_no(num):
        print(f"{num} is a tech Number")
    else:
        print(f"{num} is not a tech number")


if __name__ == "__main__":
    main()
