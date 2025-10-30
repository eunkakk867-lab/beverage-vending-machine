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

        self.beverage_labels = {}
        self.increment_buttons = {} # 수량 증가 버튼 참조 저장
        self.decrement_buttons = {} # 수량 감소 버튼 참조 저장
        self.purchase_buttons = {} # 구매 버튼 참조 저장

        for i, (name, data) in enumerate(self.beverages.items()):
            # 각 음료 아이템을 묶을 프레임 생성
            item_frame = tk.Frame(beverage_frame, bd=1, relief=tk.SOLID)
            item_frame.grid(row=i, column=0, padx=5, pady=5, sticky="ew")

            # 음료 정보 라벨 (버튼에서 라벨로 변경)
            info_text = f"{name} ({data['stock']}개)\n{data['price']}원" # 재고 수량 표시 추가
            info_label = tk.Label(item_frame, text=info_text, width=15, height=3) # 너비 조절
            info_label.grid(row=0, column=0, rowspan=2, padx=5, pady=5)
            self.beverage_labels[name] = info_label

            # 수량 조절 프레임
            qty_frame = tk.Frame(item_frame)
            qty_frame.grid(row=0, column=1, padx=5)

            dec_btn = tk.Button(qty_frame, text="-", width=2, command=lambda n=name: self.decrement_quantity(n))
            dec_btn.pack(side=tk.LEFT)
            self.decrement_buttons[name] = dec_btn

            qty_label = tk.Label(qty_frame, text=f"{self.selected_quantities[name]}", width=3, font=("Arial", 10))
            qty_label.pack(side=tk.LEFT)
            self.quantity_labels[name] = qty_label

            inc_btn = tk.Button(qty_frame, text="+", width=2, command=lambda n=name: self.increment_quantity(n))
            inc_btn.pack(side=tk.LEFT)
            self.increment_buttons[name] = inc_btn

            # 구매 버튼
            purchase_btn = tk.Button(item_frame, text="구매", width=8, command=lambda n=name: self.purchase(n))
            purchase_btn.grid(row=1, column=1, padx=5, pady=(0, 5))
            self.purchase_buttons[name] = purchase_btn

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
        if self.selected_quantities[name] < current_stock:
            self.selected_quantities[name] += 1
            self.quantity_labels[name].config(text=f"{self.selected_quantities[name]}")
        else:
            self.update_display(f"'{name}' 재고가 부족합니다. (재고: {current_stock})")

    def decrement_quantity(self, name):
        """음료 수량 감소 처리"""
        if self.selected_quantities[name] > 1:
            self.selected_quantities[name] -= 1
            self.quantity_labels[name].config(text=f"{self.selected_quantities[name]}")

    def purchase(self, name):
        """음료 구매 처리"""
        beverage = self.beverages[name]
        price_per_item = beverage["price"]
        current_stock = beverage["stock"]
        selected_quantity = self.selected_quantities[name]
        total_price = price_per_item * selected_quantity

        if current_stock == 0:
            self.update_display(f"죄송합니다. '{name}'은(는) 품절입니다.")
            return

        if current_stock < selected_quantity:
            self.update_display(f"'{name}' 재고가 부족합니다. (선택: {selected_quantity}, 재고: {current_stock})")
            self.selected_quantities[name] = current_stock
            self.quantity_labels[name].config(text=f"{self.selected_quantities[name]}")
            return

        if self.inserted_money < total_price:
            self.update_display(f"잔액이 부족합니다. (부족: {total_price - self.inserted_money}원)")
            return

        # 구매 성공
        self.inserted_money -= total_price
        self.beverages[name]["stock"] -= selected_quantity
        
        # 구매 후 음료 정보 라벨 업데이트 (재고 반영)
        new_stock = self.beverages[name]["stock"]
        self.beverage_labels[name].config(text=f"{name} ({new_stock}개)\n{price_per_item}원")

        change_message = ""
        if self.inserted_money > 0:
            change_message = f" 거스름돈은 {self.inserted_money}원입니다."

        self.update_display(f"'{name}' {selected_quantity}개 나왔습니다.")
        messagebox.showinfo("구매 완료", f"'{name}' {selected_quantity}개 구매 완료!{change_message}\n잔돈 반환 버튼을 눌러주세요.")
        
        # 구매 후 선택 수량 1로 초기화
        self.selected_quantities[name] = 1
        self.quantity_labels[name].config(text=f"{self.selected_quantities[name]}")
        
        # 품절 시 버튼 비활성화
        if self.beverages[name]["stock"] == 0:
            self.beverage_labels[name].config(text=f"{name} (품절)\n{price_per_item}원")
            self.increment_buttons[name].config(state=tk.DISABLED)
            self.decrement_buttons[name].config(state=tk.DISABLED)
            self.purchase_buttons[name].config(state=tk.DISABLED)
            self.quantity_labels[name].config(text="0")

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