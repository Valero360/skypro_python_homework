from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 13", "+79161112233"),
    Smartphone("Samsung", "Galaxy S21", "+79262223344"),
    Smartphone("Xiaomi", "Redmi Note 10", "+79373334455"),
    Smartphone("Google", "Pixel 6", "+79484445566"),
    Smartphone("Huawei", "P50", "+79595556677"),
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
