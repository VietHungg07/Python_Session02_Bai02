# qua code trên toán tử đang được sử dụng sai là or điều này dẫn đến khi thử dữ liệu tuổi = 16 và cân nặng = 55kg thì chỉ 1 bên đủ điều kiện nhưng do dùng
# or nên vẫn được cho là đủ điều kiện hiến máu -> nên sử dụng toán tử and để check điều kiện sao cho ng hiến đạt cả hai yêu cầu mới được hiến máu.

print(" -- BLOOD DONOR SCREENING SYSTEM -- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age > 18 and donor_weight > 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")