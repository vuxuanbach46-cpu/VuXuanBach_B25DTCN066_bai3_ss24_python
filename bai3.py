from tabulate import tabulate
import re
from validates import index_id


class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name, point):
        self.card_id = card_id
        self.name = name
        self.__point = point
        self.__tier = "Standard"

    # Decorator proprety
    @property
    def points(self):
        return self.__point

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        # fullmatch kiểm tra chuỗi phải giống cả chuỗi
        return bool(re.fullmatch(r"RC\d{2}", card_id))

    def earn_points(self, bill_amount):
        if bill_amount <= 0:
            print("Tổng tiền phải lớn hơn 0.")
            return

        score_old = self.points
        
        points_earned = bill_amount // 10000
        self.__point += points_earned

        if self.__point >= 100:
            self.__tier = "VIP"
            

        return score_old , points_earned, self.__tier
    
    
    def redeem_points(self , points_to_use ) :
        if points_to_use > self.__point :
            return False , self.__point
        
        self.__point -= points_to_use
        
        discount = points_to_use * self.point_value_vnd

        if self.points >= 100 :
            self.__tier = "VIP"
        else :
            self.__tier = "Standard"
        
        return True , discount
    
    
    # Cập nhật tỉ giá
    @classmethod
    def update_ponts_value(cls , score) :
        cls.point_value_vnd = score
    
        

# Tạo dữ liệu mẫu .
client1 = MemberCard("RC01", "Vu Xuan Bach", 20)
client2 = MemberCard("RC02", "Tran Ngoc Phuong Anh", 10)

data_bases = [client1, client2]
print(data_bases)


# Hiển thị
def view_data(data_bases):
    table_data = []
    for member in data_bases:
        table_data.append([member.card_id, member.name, member.points, member.tier])

    print(
        tabulate(
            table_data, headers=["Card ID", "Name", "Points", "Tier"], tablefmt="grid"
        )
    )


# add client
def add_client(date_bases):
    print("\n--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")

    card_id = input("Nhập mã thẻ: ").strip()
    if not MemberCard.is_valid_card_id(card_id):
        print("Định dạng mã thẻ k hợp lệ")
        return

    index = index_id(card_id, date_bases)
    if index != -1:
        print("Mã thẻ đã tồn tại")
        return

    name = input("Nhập thên khách hàng").strip().title()

    new_client = MemberCard(card_id, name, 0)
    data_bases.append(new_client)

    print("Đăng kí thẻ thành công !")
    print(f"""Mã thẻ: {card_id}
Tên Khách hàng: {name}
Điểm ban đầu: 0
Hạng thẻ: Standard""")


# Khách mua hàng
def client_by(data_bases):
    print("\n--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")

    card_id = input("Nhập mã thẻ: ").strip()
    if not MemberCard.is_valid_card_id(card_id):
        print("Định dạng mã thẻ k hợp lệ")
        return

    index = index_id(card_id, data_bases)
    if index == -1:
        print("Mã thẻ không tồn tại")
        return

    bill_amount = input("Nhập tổng tiền hóa đơn: ")
    if not bill_amount.isdigit():
        print("Tổng tiền phải là số nguyên dương.")
        return

    member = data_bases[index]
    score_old , points_earned, rank = member.earn_points(int(bill_amount))
    
    
    
    print(f"""Khách hàng: {member.name}
Hóa đơn: {int(bill_amount):,} VNĐ
Số điểm được tích: {score_old}
Tổng điểm hiện tại: {member.points}
Mức hạng hiện tại : {rank}""")
    
    
# Khách dùng điểm (Đổi ưu đãi)
def client_redeem(data_bases) :
    print("\n--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")

    card_id = input("Nhập mã thẻ: ").strip()
    if not MemberCard.is_valid_card_id(card_id):
        print("Định dạng mã thẻ k hợp lệ")
        return

    index = index_id(card_id, data_bases)
    if index == -1:
        print("Mã thẻ không tồn tại")
        return

    points_to_use  = input("Nhập số điểm muốn sử dụng: ")
    if not points_to_use .isdigit():
        print("Tổng tiền phải là số nguyên dương.")
        return
    
    member = data_bases[index]
    
    boolen , score_discount = member.redeem_points(int(points_to_use))
    
    if boolen:   
        print(f"""Đã trừ {points_to_use} điểm.
Khách hàng được giảm giá {score_discount:,} VNĐ vào hóa đơn!
Số điểm còn lại: {member.points}
Hạng thẻ hiện tại: {member.tier}
""")
    else :
        print(f"""Không thể đổi điểm!
Số điểm muốn sử dụng vượt quá số điểm hiện có.
Điểm hiện tại của khách: {score_discount}
Điểm cũ được giữ nguyên:    
Số điểm sau giao dịch: {member.points}""")
        

# Cập nhật tỷ giá quy đổi điểm 
def update_exchange_rate():
    print("--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
    print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
    score =  int(input("Nhập tỷ giá mới cho 1 điểm: "))
    
    MemberCard.update_ponts_value(score)
    
    print("Cập nhật tỷ giá thành công!")
    print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
    
    


def main():
    while True:
        choice = input("""\n===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====
1. Xem danh sách thẻ thành viên
2. Đăng ký thẻ mới
3. Khách mua hàng (Tích điểm)
4. Khách dùng điểm (Đổi ưu đãi)
5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)
6. Thoát chương trình
====================================================== 
Chọn chức năng (1-6):  """)
        match choice:
            case "1":
                view_data(data_bases)
            case "2":
                add_client(data_bases)
            case "3":
                client_by(data_bases)
            case "4":
                client_redeem(data_bases)
            case "5":
                update_exchange_rate()
            case "6":
                print("Thoát")
                break
            case _:
                print("""Cảm ơn bạn đã sử dụng phân mêm 
[Chương trình ket thúc]""")
                continue


if __name__ == "__main__":
    main()
