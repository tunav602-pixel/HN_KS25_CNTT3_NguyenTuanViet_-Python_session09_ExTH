branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
# (Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False] 
# (True là Đạt chỉ tiêu, False là Không đạt)

while True:
    try:
        choice = int(input("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================
Nhập lựa chọn của bạn (1-4):   """))

        if choice <= 0 or choice > 4:
            print("\nMenu không có lựa chọn này! Vui lòng nhập từ 1 đến 4.")
            continue

        match choice:
            case 1:
                new_active = ["Đạt" if item else "Không đạt" for item in target_achieved]
                print("--- BÁO CÁO DOANH THU TỔNG HỢP ---".center(50))
                print(f"{'Tên cơ sơ':<20} | {'Doanh thu':<15} | {'Trạng thái':<10}")
                print("-" * 45)
                for i, (branch, revenue, status) in enumerate(zip(branch_names, daily_revenues, new_active)):
                    print(f"{branch:<20} | {revenue:<15} | {status:<10}")

                print("-" * 45)
                print(f"TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues)} VND")

            case 2:
                number_max = max(daily_revenues)
                number_min = min(daily_revenues)
                branch_max = branch_names[daily_revenues.index(number_max)]
                branch_min = branch_names[daily_revenues.index(number_min)]

                print(f"Chi nhánh có doanh thu cao nhất: {branch_max} với doanh thu {number_max} VND")
                print(f"Chi nhánh có doanh thu thấp nhất: {branch_min} với doanh thu {number_min} VND")
            case 3:
                failed_branches = []
                for i, (branch, revenue, status) in enumerate(zip(branch_names, daily_revenues, target_achieved)):
                    if status == False:
                        failed_branches.append(branch)
                print("--- DANH SÁCH HỖ TRỢ CẦN TRA CỨU ---")
                print(failed_branches)
            case 4:
                print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt")
                break


    except ValueError:
        print("Vui lòng nhập đúng kiểu dữ liệu!")