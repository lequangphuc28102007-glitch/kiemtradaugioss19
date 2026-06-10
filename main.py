inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def display_inventory():
    if len(inventory) == 0:
        print("kho trống")
        return
    
    else:
        print("--- danh sách tồn kho ---")
        # print(f{"ID":<20} |{"tên hàng hóa":<20} |{"số lượng tồn":<20})

        for i in inventory:
            print(f"{i['id']:<20} |{i['name']:<20} | {i['quantity']:<20} ")

def add_inventory():
    item_id = input("hãy nhập vào mã đơn hàng:")
    item_name = input("hãy nhập tên hàng hóa:")
    item_amount = int(input("hãy nhập vào số lượng:"))

    if len(item_id) == 0:
        print("không để trống")
        return
    
    if len(item_amount) == 0:
        print("không để trống")
        return
    
    if len(item_name) == 0:
        print("không để trống")
        return
    
    if item_amount <= 0:
        print("phải là số lớn hơn không")


    new_item = {
    'id': item_id, 'name': item_name, 'quantity': item_amount
    }

    inventory.append(new_item)
    print("đã thêm thành công")

def update_inventory():
    item_id = input("hãy nhập id muốn sửa:").strip()

    if len(item_id) == 0:
        print("không để trống")
        return
    
    found = False
    for i in inventory:
        if i['id'].upper() == item_id:
            new_amount = input("hãy nhập số lượng mới")
            i['quantity']  = new_amount
            print("đã cập nhật thành công!")
            found = True
            break

        if not found:
            print("không tìm thấy mã")

while True:

    print("=== QUẢN LÍ KHO HÀNG - GROCERY STORE ===")
    print("1. xem danh sách tồn kho")
    print("2. nhập thêm hàng hóa mới")
    print("3. cập nhật số lượng tồn kho theo id")
    print("4. thoát chương trình")

    choice = input("hãy nhập vào lựa chọn:")

    if len(choice) == 0:
        print("không được để trống")
        continue

    match choice:
        case "1":
            display_inventory()
        case "2":
            add_inventory()
        case "3":
            update_inventory()
        case "4":
            print("đã thoát")
            break
