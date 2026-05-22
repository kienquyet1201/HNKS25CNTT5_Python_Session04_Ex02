all_day = 0 
all_revenue = 0
for day in range(1, 8) :
    revenue = int(input(f"Nhập doanh thu ngày {day}:"))
    all_revenue +=  revenue 
    avg = all_revenue / 7
    if revenue >= 5000000:
        all_day += 1
print("--- Báo cáo doanh thu tuần RIKKEI STORE ---")

print("Tổng doanh thu tuần:", all_revenue, "VNĐ")
print("Doanh thu trung bình mỗi ngày:", avg, "VNĐ")
print("Số ngày đạt doanh thu mục tiêu (>=5000000VNĐ): ", all_day, "ngày")  