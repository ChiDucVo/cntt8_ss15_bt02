
atm_vault_balance = 50000000 #(Tiền mặt có sẵn trong ATM ban đầu: 50 triệu) 
user_account_balance = 100000000 #(Số dư tài khoản người dùng ban đầu: 10 triệu).

def display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VNĐ")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VNĐ")

def deposit_money(amount):
    global user_account_balance, atm_vault_balance
    if amount <= 0:
        print("Số tiền nạp phải lớn hơn 0!")
        return
    else:
        user_account_balance += amount
        atm_vault_balance += amount
        print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")

def check_withdrawal_rules(amount):
    local_fee = 1100
    total_deduction = amount + local_fee
    
    if amount <= 0:
        return "INVALID_AMOUNT"
    
    if amount % 50000 != 0:
        return "INVALID_MULTIPLE"

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"

    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"

    return "OK"

def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance, atm_vault_balance
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense

    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")

while True:
    print("""
============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================""")
    user_choice = input("Vui lòng chọn giao dịch (1-4): ")
    match user_choice:
        case "1":
            display_balances()
        case "2":
            print("--- NẠP TIỀN ---")
            amount = int(input("Nhập số tiền muốn nạp:"))
            deposit_money(amount)
            display_balances()
            continue
        case "3":
            print("--- RÚT TIỀN ---")
            #Nhập số tiền cần rút
            amount = int(input("Nhập số tiền muốn rút:"))
            status = check_withdrawal_rules(amount)

            match status:
                case "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Tài khoản không đủ số dư.")
                case "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                case "OK":
                    local_fee = 1100
                    total_deduction = amount + local_fee
                    print("Giao dịch đang xử lý...")
                    print(f"Phí giao dịch: {local_fee:,} VND")
                    execute_withdrawal(total_deduction,amount)
            
        case "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
        case _:
            print("Nhập lựa chọn không hợp lệ!")
            continue