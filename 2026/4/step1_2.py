import sys


def check_distance(barcode, distance):
    for i in range(distance):
        val = barcode[i]
        for j in range(i + distance, len(barcode), distance):
            new_val = barcode[j]
            if new_val == "?":
                continue
            if val == "?":
                val = new_val
            if val != new_val:
                return False
    return True


def calc_distance(barcode):
    for distance in range(1, len(barcode)):
        if check_distance(barcode, distance):
            return distance
    return len(barcode)


barcodes = tuple(map(lambda x: x.strip(), sys.stdin.readlines()))
print("Part 1:", sum(map(calc_distance, barcodes)))
big_barcode = "".join(barcodes)
print("Part 2:", calc_distance(big_barcode))
