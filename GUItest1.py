import tkinter as tk
from tkinter import messagebox

class VendingMachine:
    def __init__(self, master):
        self.master = master
        master.title("음료 자판기")
        master.geometry("320x480")
        master.resizable(False, False) # 창 크기 조절 비활성화

        # 음료 데이터: {이름: {가격, 재고}}
        self.beverages = {
            "콜라": {"price": 1200, "stock": 5},
            "사이다": {"price": 1100, "stock": 5},
            "물": {"price": 700, "stock": 3},
            "주스": {"price": 1500, "stock": 4}
        }

        self.inserted_money = 0

        # --- GUI 위젯 생성 ---

        # 1. 디스플레이 프레임
        display_frame = tk.Frame(master, bd=2, relief=tk.SUNKEN, bg="lightgray")
        display_frame.pack(pady=10, padx=10, fill=tk.X)

        self.money_label = tk.Label(display_frame, text=f"넣은 금액: {self.inserted_money}원", font=("Arial", 12), bg="lightgray")
        self.money_label.pack(pady=5)

        self.message_label = tk.Label(display_frame, text="음료를 선택하세요", font=("Arial", 10), fg="blue", bg="lightgray")
        self.message_label.pack(pady=5)

        # 2. 음료 버튼 프레임
        beverage_frame = tk.LabelFrame(master, text="음료 선택", padx=10, pady=10)
        beverage_frame.pack(pady=10, padx=10, fill=tk.X)

        self.beverage_buttons = {}
        for i, (name, data) in enumerate(self.beverages.items()):
            btn_text = f"{name}\n{data['price']}원"
            btn = tk.Button(beverage_frame, text=btn_text, width=10, height=3,
                            command=lambda n=name: self.purchase(n))
            btn.grid(row=i // 2, column=i % 2, padx=5, pady=5)
            self.beverage_buttons[name] = btn

        # 3. 동전 투입 프레임
        coin_frame = tk.LabelFrame(master, text="동전 투입", padx=10, pady=10)
        coin_frame.pack(pady=10, padx=10, fill=tk.X)

        coins = [100, 500, 1000]
        for i, coin in enumerate(coins):
            btn = tk.Button(coin_frame, text=f"{coin}원", width=8,
                            command=lambda c=coin: self.insert_coin(c))
            btn.grid(row=0, column=i, padx=5, pady=5)

        # 4. 반환 버튼
        self.return_button = tk.Button(master, text="잔돈 반환", command=self.return_change)
        self.return_button.pack(pady=10, padx=10, fill=tk.X)

    def update_display(self, message=""):
        """디스플레이 라벨 업데이트"""
        self.money_label.config(text=f"넣은 금액: {self.inserted_money}원")
        if message:
            self.message_label.config(text=message)

    def insert_coin(self, amount):
        """동전 투입 처리"""
        self.inserted_money += amount
        self.update_display(f"{amount}원이 투입되었습니다.")

    def purchase(self, name):
        """음료 구매 처리"""
        beverage = self.beverages[name]
        price = beverage["price"]
        stock = beverage["stock"]

        if stock <= 0:
            self.update_display(f"죄송합니다. '{name}'은(는) 품절입니다.")
            return

        if self.inserted_money < price:
            self.update_display(f"잔액이 부족합니다. (부족한 금액: {price - self.inserted_money}원)")
            return

        # 구매 성공
        self.inserted_money -= price
        self.beverages[name]["stock"] -= 1
        
        change_message = ""
        if self.inserted_money > 0:
            change_message = f" 거스름돈은 {self.inserted_money}원입니다."

        self.update_display(f"'{name}'이(가) 나왔습니다.")
        messagebox.showinfo("구매 완료", f"'{name}' 구매 완료!{change_message}\n잔돈 반환 버튼을 눌러주세요.")
        
        # 품절 시 버튼 비활성화
        if self.beverages[name]["stock"] == 0:
            self.beverage_buttons[name].config(state=tk.DISABLED, text=f"{name}\n(품절)")

    def return_change(self):
        """잔돈 반환 처리"""
        if self.inserted_money > 0:
            messagebox.showinfo("잔돈 반환", f"{self.inserted_money}원이 반환되었습니다.")
            self.inserted_money = 0
            self.update_display("잔돈이 반환되었습니다.")
        else:
            self.update_display("반환할 잔돈이 없습니다.")

if __name__ == "__main__":
    root = tk.Tk()
    app = VendingMachine(root)
    root.mainloop()