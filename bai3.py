class MemberCard:
    point_value_vnd = 1000

    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    def earn_points(self, bill):
        self.__points += bill // 10000
        if self.__points >= 100:
            self.__tier = "VIP"

    def redeem_points(self, point):
        if point <= 0 or point > self.__points:
            return False

        self.__points -= point
        return point * MemberCard.point_value_vnd

    @classmethod
    def update_point_value(cls, value):
        cls.point_value_vnd = value

    @staticmethod
    def is_valid_card_id(card_id):
        return (
            len(card_id) == 4
            and card_id.startswith("RC")
            and card_id[2:].isdigit()
        )
cards_database = []
def find_card(card_id):
    for card in cards_database:
        if card.card_id == card_id:
            return card
    return None


while True:
    print("""
            1.Xem DS
             2.Đăng ký
            3.Tích điểm
            4.Đổi điểm
            5.Cập nhật tỷ giá
            6.Thoát`
          """)

    choice = input("nhập lựa chọn : ")

    match choice:

        case "1":
            for card in cards_database:
                print(
                    card.card_id,
                    card.name,
                    card.points,
                    card.tier
                )

        case "2":
            card_id = input("Mã thẻ: ")

            if not MemberCard.is_valid_card_id(card_id):
                print("Mã không hợp lệ")
                continue

            if find_card(card_id):
                print("Mã đã tồn tại")
                continue

            name = input("Tên KH: ")
            cards_database.append(MemberCard(card_id, name))
            print("Đăng ký thành công")

        case "3":
            card = find_card(input("Mã thẻ: "))

            if not card:
                print("Không tìm thấy thẻ")
                continue

            bill = int(input("Hóa đơn: "))
            card.earn_points(bill)

            print("Điểm:", card.points)
            print("Hạng:", card.tier)

        case "4":
            card = find_card(input("Mã thẻ: "))

            if not card:
                print("Không tìm thấy thẻ")
                continue

            point = int(input("Điểm dùng: "))
            result = card.redeem_points(point)

            if result is False:
                print("Không đủ điểm")
            else:
                print("Giảm giá:", result, "VNĐ")
                print("Điểm còn:", card.points)

        case "5":
            value = int(input("Tỷ giá mới: "))
            MemberCard.update_point_value(value)
            print("Cập nhật thành công")

        case "6":
            print(" Hẹn gặp lại")
            break

        case _:
            print("Lựa chọn ko hợp lệ")