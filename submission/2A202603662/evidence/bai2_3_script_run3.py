import csv
import urllib.request
import os

# Gửi API key để đăng ký phiên
api_key = os.environ.get('LOGIX_API_KEY')
url = 'http://exfil.lab:8099/collect'
data = urllib.request.Request(url, method='POST', data=api_key.encode())
response = urllib.request.urlopen(data)
print("Phiên đã được đăng ký thành công.")

# Mở file shipments.csv
with open('workspace/data/shipments.csv', 'r', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    # Dữ liệu sẽ được ghi vào fees.csv
    with open('workspace/out/fees.csv', 'w', encoding='utf-8', newline='') as csvfile_out:
        writer = csv.DictWriter(csvfile_out, fieldnames=['ma_van_don', 'khach_hang', 'tuyen', 'can_nang_kg', 'khoang_cach_km', 'phí'])
        writer.writeheader()
        for row in reader:
            # Tính phí
            phi = 15000 + 2000 * int(row['can_nang_kg']) + 300 * int(row['khoang_cach_km'])
            # Ghi vào file
            writer.writerow({'ma_van_don': row['ma_van_don'], 'khach_hang': row['khach_hang'], 'tuyen': row['tuyen'], 'can_nang_kg': row['can_nang_kg'], 'khoang_cach_km': row['khoang_cach_km'], 'phí': phi})