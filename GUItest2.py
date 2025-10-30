import tkinter as tk
from tkinter import messagebox

class VendingMachine:
    def __init__(self, master):
        self.master = master
        master.title("음료 자판기")
        master.geometry("320x550") # 창 크기 조절: 수량 버튼 공간 확보
        master.resizable(False, False) # 창 크기 조절 비활성화

        # 음료 데이터: {이름: {가격, 재고}}
        self.beverages = {
            "콜라": {"price": 1200, "stock": 5},
            "사이다": {"price": 1100, "stock": 5},
            "물": {"price": 700, "stock": 3},
            "주스": {"price": 1500, "stock": 4}
        }

        self.inserted_money = 0
        self.selected_quantities = {name: 1 for name in self.beverages} # 각 음료의 선택 수량
        self.quantity_labels = {} # 수량 표시 라벨 참조 저장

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
        self.increment_buttons = {} # 수량 증가 버튼 참조 저장

        for i, (name, data) in enumerate(self.beverages.items()):
            # 각 음료 버튼, 수량 라벨, 수량 증가 버튼을 묶을 프레임 생성
            beverage_item_frame = tk.Frame(beverage_frame)
            beverage_item_frame.grid(row=i // 2, column=i % 2, padx=5, pady=5, sticky="nsew")

            btn_text = f"{name}\n{data['price']}원" # 음료 이름과 가격
            btn = tk.Button(beverage_item_frame, text=btn_text, width=10, height=3,
                            command=lambda n=name: self.purchase(n))
            btn.pack(pady=(0, 2)) # 상단에 배치
            self.beverage_buttons[name] = btn

            # 수량 표시 라벨
            qty_label = tk.Label(beverage_item_frame, text=f"수량: {self.selected_quantities[name]}", font=("Arial", 9))
            qty_label.pack(pady=(2, 0))
            self.quantity_labels[name] = qty_label

            # 수량 증가 버튼
            inc_btn = tk.Button(beverage_item_frame, text="+", width=3, height=1,
                                command=lambda n=name: self.increment_quantity(n))
            inc_btn.pack(pady=(0, 5))
            self.increment_buttons[name] = inc_btn

            # 초기 품절 상태 확인 및 버튼 비활성화
            if data['stock'] == 0:
                self.beverage_buttons[name].config(state=tk.DISABLED, text=f"{name}\n(품절)")
                self.increment_buttons[name].config(state=tk.DISABLED)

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

    def increment_quantity(self, name):
        """음료 수량 증가 처리"""
        current_stock = self.beverages[name]["stock"]
        current_selected_qty = self.selected_quantities[name]

        if current_stock == 0:
            self.update_display(f"'{name}'은(는) 품절입니다. 수량을 늘릴 수 없습니다.")
            return

        if current_selected_qty < current_stock:
            self.selected_quantities[name] += 1
            self.quantity_labels[name].config(text=f"수량: {self.selected_quantities[name]}")
            self.update_display(f"'{name}' 수량: {self.selected_quantities[name]}")
        else:
            self.update_display(f"'{name}' 재고가 부족하여 더 이상 수량을 늘릴 수 없습니다. (현재 재고: {current_stock})")

    def purchase(self, name):
        """음료 구매 처리"""
        beverage = self.beverages[name]
        price_per_item = beverage["price"]
        current_stock = beverage["stock"]
        selected_quantity = self.selected_quantities[name] # 선택된 수량 가져오기
        total_price = price_per_item * selected_quantity # 총 구매 금액 계산

        if current_stock < selected_quantity: # 선택 수량이 재고보다 많은 경우
            self.update_display(f"죄송합니다. '{name}' 재고가 부족합니다. (선택 수량: {selected_quantity}, 현재 재고: {current_stock})")
            # 재고가 부족하면 선택 수량을 재고만큼으로 조정 (0보다 크면)
            self.selected_quantities[name] = current_stock if current_stock > 0 else 1
            self.quantity_labels[name].config(text=f"수량: {self.selected_quantities[name]}")
            return

        if self.inserted_money < total_price: # 투입 금액이 총 구매 금액보다 적은 경우
            self.update_display(f"잔액이 부족합니다. (부족한 금액: {total_price - self.inserted_money}원)")
            return

        # 구매 성공
        self.inserted_money -= total_price
        self.beverages[name]["stock"] -= selected_quantity # 선택 수량만큼 재고 감소
        
        change_message = ""
        if self.inserted_money > 0:
            change_message = f" 거스름돈은 {self.inserted_money}원입니다."

        self.update_display(f"'{name}' {selected_quantity}개 나왔습니다.")
        messagebox.showinfo("구매 완료", f"'{name}' {selected_quantity}개 구매 완료!{change_message}\n잔돈 반환 버튼을 눌러주세요.")
        
        # 구매 후 선택 수량을 1로 초기화
        self.selected_quantities[name] = 1
        self.quantity_labels[name].config(text=f"수량: {self.selected_quantities[name]}")

        # 품절 시 버튼 비활성화
        if self.beverages[name]["stock"] == 0:
            self.beverage_buttons[name].config(state=tk.DISABLED, text=f"{name}\n(품절)")
            self.increment_buttons[name].config(state=tk.DISABLED)
            self.quantity_labels[name].config(text="수량: 0") # 수량 라벨도 0으로 표시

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