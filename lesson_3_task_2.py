from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 16", "+79161534567"),
    Smartphone("Samsung", "Galaxy S21", "+79163034568"),
    Smartphone("Xiaomi", "Mi 11", "+79164564569"),
    Smartphone("Huawei", "P40", "+79441234570"),
    Smartphone("OnePlus", "9 Pro", "+79146234571")
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.number}")
