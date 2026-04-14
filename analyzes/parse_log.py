import re
import sys

def extract_l2c_total(log_file):
    pattern = r"cpu0->cpu0_L2C TOTAL.*"

    with open(log_file, "r") as f:
        for line in f:
            if re.search(pattern, line):
                print(line.strip())
                return

    print("Строка не найдена")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Использование: python parse.py log.txt")
        sys.exit(1)

    extract_l2c_total(sys.argv[1])
    