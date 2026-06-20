import logging


devices = [
    {
        "id": "M01",
        "location": "Mechanical Shop A",
        "old_index": 1200,
        "new_index": 4500,
        "status": "Normal"
    },
    {
        "id": "M02",
        "location": "Assembly Line B",
        "old_index": 2300,
        "new_index": 8500,
        "status": "Overload"
    }
]


def find_device(devices, device_id):
    device_id = device_id.strip().upper()

    for device in devices:
        if device["id"] == device_id:
            return device

    return None


def show_devices(devices):

    if len(devices) == 0:
        print("Hệ thống hiện không có thiết bị nào.")
        return

    print("\n================ DANH SÁCH THIẾT BỊ ================\n")

    print(
        f"{'Mã':<10}"
        f"{'Vị trí':<30}"
        f"{'Chỉ số cũ':<15}"
        f"{'Chỉ số mới':<15}"
        f"{'Trạng thái':<15}"
    )

    for device in devices:

        print(
            f"{device['id']:<10}"
            f"{device['location']:<30}"
            f"{device['old_index']:<15}"
            f"{device['new_index']:<15}"
            f"{device['status']:<15}"
        )


def update_indices(devices):

    device_id = input("Nhập mã thiết bị: ").strip().upper()

    device = find_device(devices, device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị!")
        return

    while True:

        try:
            old_index = int(input("Nhập chỉ số cũ: "))
            new_index = int(input("Nhập chỉ số mới: "))

        except:
            print("Chỉ số phải là số!")
            continue

        if old_index < 0 or new_index < 0:
            print("Chỉ số phải lớn hơn hoặc bằng 0!")
            continue

        if new_index < old_index:
            print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ!")
            continue

        break

    while True:

        location = input("Nhập vị trí xưởng: ").strip()

        if location == "":
            print("Vị trí xưởng không được để trống!")
        else:
            break

    device["location"] = location
    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info(f"Cập nhật thành công thiết bị {device_id}")

    print("Cập nhật chỉ số thành công!")

def activate_warning(devices):

    device_id = input("Nhập mã thiết bị cần kiểm tra: ").strip().upper()
    device = find_device(devices,device_id)

    if device is None:
        print("ERR-E01: Không tìm thấy mã thiết bị!")
        return

    if device["status"] == "Overload":
        print("ERR-E04: Thiết bị đã ở trạng thái quá tải!")
        return

    energy = (device["new_index"] - device["old_index"])

    if energy > 5000:

        device["status"] = "Overload"

        logging.warning(f"Thiết bị {device_id} đã quá tải.")

        print("Đã kích hoạt trạng thái quá tải!")

    else:
        print("Thiết bị chưa đạt ngưỡng quá tải.")


def calculate_energy_financials(devices):

    total_energy = 0

    for device in devices:

        energy = (device["new_index"] - device["old_index"])
        total_energy += energy

    base_cost = total_energy * 3000

    if total_energy >= 50000:
        discount = 3
    else:
        discount = 0

    final_cost = (base_cost - base_cost * discount / 100)

    return (total_energy, discount, final_cost)

def main():

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    while True:

        print("\n========== HỆ THỐNG GIÁM SÁT NĂNG LƯỢNG ==========")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính tổng lượng điện và chi phí")
        print("5. Thoát chương trình")

        try:
            choice = int(input("Mời bạn chọn chức năng: "))
        except:
            print("Lựa chọn không hợp lệ!")
            continue

        match choice:

            case 1:
                show_devices(devices)

            case 2:
                update_indices(devices)

            case 3:
                activate_warning(devices)

            case 4:

                total_energy, discount, final_cost = (calculate_energy_financials(devices))

                print("\n===== BÁO CÁO NĂNG LƯỢNG =====")

                print("Tổng lượng điện:",total_energy, "kWh")

                print("Chiết khấu:",discount, "%")

                print("Tổng tiền sau chiết khấu:", final_cost, "VND")

            case 5:

                print("Cảm ơn bạn đã sử dụng chương trình!")
                break

            case _:

                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
