import logging
import os
import re

logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


class InvalidAmountError(Exception):
    pass


class InsufficientBalanceError(Exception):
    pass


class Wallet:
    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        if amount <= 0:
            raise InvalidAmountError(amount)

        self.balance += amount

        logging.info(
            f"Deposit successful: +{amount} VND. "
            f"Current Balance: {self.balance}"
        )

    def transfer(self, phone, amount):
        if amount <= 0:
            raise InvalidAmountError(amount)

        if amount > self.balance:
            raise InsufficientBalanceError(amount)

        if amount >= 10000000:
            logging.warning(
                f"High value transaction detected: "
                f"{amount} VND to {phone}"
            )

        self.balance -= amount

        logging.info(
            f"Transfer successful: -{amount} VND to "
            f"{phone}. Current Balance: {self.balance}"
        )

    def check_balance(self):
        logging.info(
            f"Balance checked. Current Balance: "
            f"{self.balance}"
        )

        return self.balance


def validate_phone(phone):
    return re.fullmatch(r"0\d{9}", phone) is not None


def read_logs():
    if not os.path.exists("momo_transactions.log"):
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    with open(
        "momo_transactions.log",
        "r",
        encoding="utf-8"
    ) as file:
        logs = file.readlines()

    if len(logs) == 0:
        print("Chưa có lịch sử giao dịch nào trong hệ thống.")
        return

    print("\n--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")

    for i, log in enumerate(logs[-5:], start=1):
        print(f"{i}. {log.strip()}")


def input_amount(message):
    while True:
        try:
            return int(input(message))
        except ValueError:
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")
            logging.error(
                "ValueError: Invalid numeric input."
            )


def deposit_menu(wallet):
    print("\n--- NẠP TIỀN VÀO VÍ ---")

    try:
        amount = input_amount(
            "Nhập số tiền cần nạp: "
        )

        wallet.deposit(amount)

        print(
            f"\nNạp tiền thành công: "
            f"+{amount:,} VND"
        )

        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,} VND"
        )

    except InvalidAmountError as e:
        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {e} VND."
        )


def transfer_menu(wallet):
    print("\n--- CHUYỂN TIỀN ---")

    phone = input(
        "Nhập số điện thoại người nhận: "
    )

    if not validate_phone(phone):
        print(
            "Lỗi: Số điện thoại phải bắt đầu "
            "bằng 0 và gồm 10 chữ số."
        )
        return

    try:
        amount = input_amount(
            "Nhập số tiền cần chuyển: "
        )

        wallet.transfer(phone, amount)

        print(
            f"\nChuyển tiền thành công tới "
            f"số điện thoại {phone}."
        )

        print(
            f"Số tiền đã chuyển: "
            f"{amount:,} VND"
        )

        print(
            f"Số dư còn lại: "
            f"{wallet.balance:,} VND"
        )

    except InvalidAmountError as e:
        print(
            "Lỗi: Số tiền giao dịch "
            "phải lớn hơn 0."
        )

        logging.error(
            f"InvalidAmountError: "
            f"Attempted to process {e} VND."
        )

    except InsufficientBalanceError as e:
        print(
            "\nGiao dịch thất bại: "
            "Số dư của bạn không đủ."
        )

        print(
            f"Số dư hiện tại: "
            f"{wallet.balance:,} VND"
        )

        logging.error(
            f"InsufficientBalanceError: "
            f"Attempted to transfer {e} VND "
            f"with balance {wallet.balance} VND."
        )


def balance_menu(wallet):
    print("\n--- SỐ DƯ VÍ MOMO ---")

    print(
        f"Số dư hiện tại: "
        f"{wallet.check_balance():,} VND"
    )


def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền vào ví")
    print("2. Chuyển tiền")
    print("3. Xem lịch sử hệ thống")
    print("4. Xem số dư tài khoản")
    print("5. Thoát chương trình")
    print("====================================")


def main():
    wallet = Wallet()

    while True:
        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        )

        if choice == "1":
            deposit_menu(wallet)

        elif choice == "2":
            transfer_menu(wallet)

        elif choice == "3":
            read_logs()

        elif choice == "4":
            balance_menu(wallet)

        elif choice == "5":
            print(
                "\nCảm ơn bạn đã sử dụng dịch vụ."
            )

            logging.info("System shutdown")
            break

        else:
            print("Lựa chọn không hợp lệ.")


if __name__ == "__main__":
    main()