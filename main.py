import csv

INPUT_FILE = "data.csv"
OUTPUT_FILE = "output_masked.csv"

def mask_phone(number: str) -> str:
    number = number.replace("\ufeff", "").strip()
    number = "0" + number
    return number[:3] + "******" + number[-3:]


with open(INPUT_FILE, newline="", encoding="utf-8-sig") as infile, \
     open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as outfile:

    reader = csv.reader(infile)
    writer = csv.writer(outfile)

    for row in reader:
        if not row:
            continue
        masked = mask_phone(row[0])
        writer.writerow([masked])

print("✅ Hoàn tất! File đã ẩn số được lưu tại:", OUTPUT_FILE)
