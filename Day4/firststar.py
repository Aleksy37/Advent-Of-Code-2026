def isValid(barcode, k):
    slots = [None] * k
    for i in range(len(barcode)):
        c = barcode[i]
        s = i % k
        if c == "?":
            continue
        if slots[s] is None:
            slots[s] = c
        elif slots[s] != c:
            return False
    return True

def main():
    with open("input.txt", "r") as f:
        barcodes = f.read().splitlines()
        count = 0
    for barcode in barcodes:
        for i in range(1, len(barcode) + 1 ):
            valid = isValid(barcode, i)
            if valid is True:
                count += i
                break
    print(count)

main()