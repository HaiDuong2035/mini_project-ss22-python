import logging

devices_list = [
    {
        'id': 'M01', 
        'location': 'Mechanical Shop A', 
        'old_index': 1200, 
        'new_index': 4500, 
        'status': 'Normal'
    },
    {
        'id': 'M02', 
        'location': 'Assembly Line B', 
        'old_index': 2300, 
        'new_index': 8500, 
        'status': 'Overload'
    }
]

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)

def show_devices(devices_list):
    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return
    print('--- DANH SÁCH THIẾT BỊ GIÁM SÁT ---')
    print('MÃ TB | VỊ TRÍ PHÂN XƯỞNG     | CHỈ SỐ CŨ | CHỈ SỐ MỚI | TRẠNG THÁI')
    print('----------------------------------------------------------------------')
    for device in devices_list:
        print('{id:<5} | {location:<21} | {old_index:>9} | {new_index:>10} | {status:<10}'.format_map(device))
    print('----------------------------------------------------------------------')

def update_indices(devices_list):
    logger.debug("Starting update_indices")
    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return
    device_id = input("Nhập mã thiết bị cần cập nhật chỉ số: ").strip()
    device = None
    for item in devices_list:
        if item["id"] == device_id:
            device = item
            break
    if device is None:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return
    while True:
        try:
            old_index = float(input("Nhập chỉ số cũ: "))
            if old_index < 0:
                raise ValueError
            break
        except ValueError:
            logger.error("Invalid old index")
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
    while True:
        try:
            new_index = float(input("Nhập chỉ số mới: "))
            if new_index < 0:
                raise ValueError
            if new_index < old_index:
                print("[Lỗi] (ERR-E02): Số liệu lỗi! Chỉ số mới không được nhỏ hơn chỉ số cũ!")
                continue
            break
        except ValueError:
            logger.error("Invalid new index")
            print("[Lỗi] (ERR-E03): Định dạng không hợp lệ! Chỉ số điện phải là số lớn hơn hoặc bằng 0!")
    device["old_index"] = old_index
    device["new_index"] = new_index
    logger.info(f"Đã check-in số liệu cho thiết bị {device_id}")
    print(f"[Thành công]: Đã cập nhật chỉ số cho thiết bị {device_id}")

def trigger_overload_alert(devices_list):
    logger.debug("Checking overload status")
    if not devices_list:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return
    device_id = input("Nhập mã thiết bị cần kích hoạt cảnh báo: ").strip()
    device = None
    for item in devices_list:
        if item["id"] == device_id:
            device = item
            break
    if device is None:
        print("[Lỗi] (ERR-E01): Mã thiết bị này không tồn tại trong danh sách hệ thống!")
        return
    if device["status"] == "Overload":
        print("[Lỗi] (ERR-E04): Thao tác bị hủy! Thiết bị này đã được kích hoạt trạng thái OVERLOAD từ trước!")
        return
    consumption = device["new_index"] - device["old_index"]
    if consumption > 5000:
        device["status"] = "Overload"
        logger.warning(f"Thiết bị {device_id} đã vượt ngưỡng tiêu thụ an toàn, chuyển sang OVERLOAD!")
        print(f"[Thành công]: Thiết bị {device_id} đã được chuyển sang trạng thái OVERLOAD")
    else:
        print("Thiết bị chưa vượt ngưỡng 5000 kWh.")

def calculate_energy_financials(devices_list):
    logger.debug(f"Đang tính toán chi phí năng lượng cho {len(devices_list)} thiết bị")
    if not devices_list:
        return (0, 0, 0)
    total_kwh = 0
    for device in devices_list:
        total_kwh += (device["new_index"] - device["old_index"])
    base_price = 3000
    total_cost = total_kwh * base_price
    discount_percent = 3 if total_kwh >= 50000 else 0
    final_cost = total_cost * (1 - discount_percent / 100)
    return (total_kwh, discount_percent, final_cost)

def main():
    while True:
        choice = input('''\n============================================================
            SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN
============================================================
1. Xem danh sách thiết bị giám sát
2. Cập nhật chỉ số điện tiêu thụ (Check-in)
3. Kích hoạt trạng thái cảnh báo quá tải
4. Tính tổng lượng điện & Chi phí năng lượng
5. Thoát chương trình
============================================================
Mời chọn chức năng (1-5): ''')
        print()
        if choice == '1':
            show_devices(devices_list)
        elif choice == '2':
            update_indices(devices_list)
        elif choice == '3':
            trigger_overload_alert(devices_list)
        elif choice == '4':
            total_kwh, discount, total_cost = (calculate_energy_financials(devices_list))
            print("\n===== BÁO CÁO NĂNG LƯỢNG =====")
            print(f"Tổng điện năng tiêu thụ: {total_kwh:,.0f} kWh")
            print(f"Chiết khấu: {discount}%")
            print(f"Tổng tiền sau chiết khấu: {total_cost:,.0f} VND")
        elif choice == '5':
            print("Đóng hệ thống...")
            break
        else:
            print("[Lỗi] (ERR-E05): Lựa chọn sai! Vui lòng nhập đúng số thứ tự chức năng từ 1 đến 5!")

main()