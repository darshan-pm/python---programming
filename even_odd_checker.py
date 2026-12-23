def main():
    x = int(input("Enter an intiger : "))
    if is_positive(x):
        print("Positive Number")
    else:
        print("Zero or Negative Number")

def is_positive(n):
    return True if n > 0 else False

main()
