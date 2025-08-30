def main():
    print("Hello, world!")
    name = "Brandylyn"
    print(name)
    print(name * 5)

    user_name = input("Enter your name: ")
    print(f"Hello, {user_name}!")

    first = input("First name: ")
    last = input("Last name: ")
    print(f"Hi, {first} {last}! Your initials are {first[0]}{last[0]}.")

if __name__ == "__main__":
    main()
