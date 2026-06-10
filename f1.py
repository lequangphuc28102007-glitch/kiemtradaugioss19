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
display_inventory()