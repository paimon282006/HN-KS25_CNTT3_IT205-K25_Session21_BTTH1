import logging
import os

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

balance = 0.0

def deposit(amount):
    global balance
    if amount <= 0:
        logging.error(f"InvalidAmountError: Attempted to process {int(amount)} VND.")
        raise Exception("InvalidAmountError")
    balance += amount
    logging.info(f"Deposit successful: +{int(amount)} VND. Current Balance: {int(balance)}")
    return balance

def transfer(phone, amount):
    global balance
    if amount <= 0:
        logging.error(f"InvalidAmountError: Attempted to process {int(amount)} VND.")
        raise Exception("InvalidAmountError")
    if amount > balance:
        logging.error(f"InsufficientBalanceError: Attempted to transfer {int(amount)} VND with balance {int(balance)} VND.")
        raise Exception("InsufficientBalanceError")
    if amount >= 10000000:
        logging.warning(f"High value transaction detected: {int(amount)} VND to {phone}")
    balance -= amount
    logging.info(f"Transfer successful: -{int(amount)} VND to {phone}. Current Balance: {int(balance)}")
    return balance

def read_recent_logs(file_path="momo_transactions.log", limit=5):
    if not os.path.exists(file_path):
        return []
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return [line.strip() for line in lines[-limit:]]

def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("=====================================")

def handle_deposit():
    print("\n--- NẠP TIỀN VÀO VÍ ---")
    while True:
        try:
            amount_input = input("Nhập số tiền cần nạp: ").strip()
            amount = float(amount_input)
            new_balance = deposit(amount)
            print(f"\nNạp tiền thành công: +{amount_input} VND")
            print(f"Số dư hiện tại: {int(new_balance):,} VND")
            break
        except ValueError:
            print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error("ValueError: Invalid numeric input for deposit.")
        except Exception as e:
            if str(e) == "InvalidAmountError":
                print("\nLỗi: Số tiền giao dịch phải lớn hơn 0.")
                break

def handle_transfer():
    print("\n--- CHUYỂN TIỀN ---")
    phone = input("Nhập số điện thoại người nhận: ").strip()
    try:
        amount_input = input("Nhập số tiền cần chuyển: ").strip()
        amount = float(amount_input)
        new_balance = transfer(phone, amount)
        print(f"\nChuyển tiền thành công tới số điện thoại {phone}.")
        print(f"Số tiền đã chuyển: {int(amount):,} VND")
        print(f"Số dư còn lại: {int(new_balance):,} VND")
    except ValueError:
        print("\nLỗi: Vui lòng nhập số tiền hợp lệ.")
    except Exception as e:
        if str(e) == "InvalidAmountError":
            print("\nLỗi: Số tiền giao dịch phải lớn hơn 0.")
        elif str(e) == "InsufficientBalanceError":
            print("\nGiao dịch thất bại: Số dư của bạn không đủ.")
            print(f"Số dư hiện tại: {int(balance):,} VND")

def handle_view_logs():
    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")
    logs = read_recent_logs()
    if not logs:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return
    for i, log in enumerate(logs, 1):
        print(f"{i}. {log}")

def handle_view_balance():
    print("\n--- SỐ DƯ VÍ MOMO ---")
    print(f"Số dư hiện tại: {int(balance):,} VND")
    logging.info(f"Balance checked. Current Balance: {int(balance)}")

def main():
    while True:
        display_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                handle_deposit()
            case "2":
                handle_transfer()
            case "3":
                handle_view_logs()
            case "4":
                handle_view_balance()
            case "5":
                print("Cảm ơn bạn đã sử dụng dịch vụ")
                logging.info("System shutdown")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1-5.")

if __name__ == "__main__":
    main()