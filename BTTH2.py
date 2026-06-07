""" 
Tham số`key dùng để xác định tiêu chí sắp xếp cho từng phần tử. Trong bài toán này, hàm key trả về Tuple (-rating, price). 
Python sẽ so sánh Tuple từ trái sang phải. Giá trị -rating giúp rating được sắp xếp theo thứ tự giảm dần, 
còn price giúp các sản phẩm có cùng Rating được sắp xếp theo giá tăng dần. 

Hàm reduce() thực hiện việc gộp toàn bộ phần tử trong danh sách thành một giá trị duy nhất. 
Biến accumulator đóng vai trò lưu kết quả tạm thời sau mỗi lần xử lý và tiếp tục được dùng ở bước kế tiếp. 
Quá trình này lặp lại cho đến khi duyệt hết danh sách và trả về kết quả cuối cùng.

"""

from functools import reduce

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuot Khong Day-250000-4.8",
    "P03-Ban Phim Co-850000-4.5",
    "P04-Sac Du Phong-300000",
    "P05-Cap Sac Nhanh-120000VND-4.2"
]


def get_product_info(product):
    """
    Tách thông tin sản phẩm.

    Input: product (str)
    Output: list hoặc None

    Nhiệm vụ:
        Tách chuỗi sản phẩm.
        Kiểm tra dữ liệu hợp lệ.
    """
    try:
        parts = product.split("-")

        product_id = parts[0]
        name = parts[1]
        price = parts[2]
        rating = parts[3]

        if not price.isdigit():
            print(f"Bỏ qua sản phẩm [{product_id}] do lỗi định dạng giá tiền.")
            return None

        return [product_id, name, int(price), float(rating)]

    except IndexError:
        print(f"Bỏ qua sản phẩm [{product.split('-')[0]}] do sai cấu trúc dữ liệu.")
        return None

    except ValueError:
        print(f"Bỏ qua sản phẩm [{product.split('-')[0]}] do lỗi ép kiểu dữ liệu.")
        return None

def display_labels():
    """Hiển thị tem nhãn sản phẩm."""
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = (
        "Mã: {id} | "
        "Tên: {name} | "
        "Giá: {price} VND | "
        "Rating: {rating}*"
    )

    for product in product_list:
        info = get_product_info(product)

        if info is None:
            continue

        data = {
            "id": f"{info[0]:<10}",
            "name": f"{info[1]:<20}",
            "price": f"{info[2]:,}",
            "rating": info[3]
        }

        print(template.format_map(data))

def sort_products():
    """Sắp xếp sản phẩm."""
    valid_products = []

    for product in product_list:
        if get_product_info(product) is not None:
            valid_products.append(product)

    valid_products.sort(key=lambda item: (-float(item.split("-")[3]), int(item.split("-")[2])))

    print("\n--- SẮP XẾP SẢN PHẨM ---")

    for index, product in enumerate(valid_products, start=1):
        print(f"{index}. {product}")

def calculate_total_value():
    """Tính tổng giá trị kho."""
    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    prices = []

    for product in product_list:
        info = get_product_info(product)

        if info is not None:
            prices.append(info[2])

    if len(prices) == 0:
        print("Không có dữ liệu hợp lệ.")
        return

    total = reduce(lambda acc, value: acc + value, prices)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")

def show_menu():
    print(
"""
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm
2. Sắp xếp sản phẩm thông minh
3. Tính tổng giá trị kho hàng
4. Đóng hệ thống
================================================
""")

def main():
    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                display_labels()

            case "2":
                sort_products()

            case "3":
                calculate_total_value()

            case "4":
                print("Đã đóng hệ thống. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")
main()