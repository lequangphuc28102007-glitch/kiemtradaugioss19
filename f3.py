inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]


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