inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def display_list(hang_hoa):
    if not hang_hoa:
        print("Kho hàng hiện đang trống!")

    print("mời bạn chọn chức năng (1-4): ")    
    print("-- Danh sách hàng tồn kho --")
    print(f"{"id":<7} | {"Tên hàng hóa":<20} | {"Số lượng tồn":<20}")
    print("-" * 60)
    for don in hang_hoa:
        print(f"{don["id"]:<7} | {don["name"]:<20} | {don["quantity"]:<20}")
    print("-" * 60)

def add_item(hang_hoa):
    while True:
        id = input("mời nhập id hàng hóa mới: ").strip().lower()
        name = input("mời nhập tên hàng hóa mới: ").strip().lower()

        if name == "":
            print("tên hàng hóa mới không được để trống")
            continue

        quantity = int(input("mời nhập số lượng hàng hóa mới: "))
        if quantity < 0:
            print("số lượng nhập mới không hợp lệ")
            continue

        new_item = {
            'id': id,
            'name': name,
            'quantity': quantity
        }
        hang_hoa.append(new_item)
        print("Thêm hàng hóa mới thành công!")
        return

def update_item(hang_hoa):
    id_item = input("mời bạn nhập id hàng hóa cần sửa: ")
    for don in hang_hoa:
        if don["id"] == id_item:
            print("đã tìm thấy hàng hóa cần sửa")
            don["name"] = input(f"hàng hóa sau ({don["name"]}) thành: ") or don["name"]
            don["quantity"] = int(input("mời bạn nhập số lượng mới cho sản phẩm vừa sửa: "))
            print("cập nhật thành công!")
            return
    print("không tìm thấy id hàng hóa")
       
def main():
    while True:
        choice = input("""
===================================================
            QUẢN LÝ KHO HÀNG - GROCERY STORE
===================================================              
1. Xem danh sách hàng tôn kho
2. Nhập thêm hàng hóa mới
3. Cập nhật sô lượng tôn kho theo ID
4. Thoát chương trình

===================================================            
""")
        match choice:
            case "1":
                display_list(inventory)
            case "2":
                add_item(inventory)
            case "3":
                update_item(inventory)
            case "4":
                print("thoát chương trình!")
                break
            case _ :
                print("lựa chọn không hợp lệ!")
main()

        