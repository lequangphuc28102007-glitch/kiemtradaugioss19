inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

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
add_inventory()

    
