def main():
    while True:
        print("\n====== MENU ======")
        print("1. Nhập dữ liệu và xem báo cáo thống kê")
        print("2. Xem hướng dẫn sử dụng")
        print("3. Thoát chương trình")
        
        choice = input("Nhập vào lựa chọn của bạn: ")

        match choice:
            case "1":
                qty_branch = int(input("Nhập số lượng chi nhánh: "))
                
                max_students = -1
                best_branch = 1
                
                small_classes_report = ""
                has_small_class = False

                for i in range(qty_branch):
                    print(f"\n--- Chi nhánh {i+1} ---")
                    qty_class_per_branch = int(input(f"Nhập số lượng lớp học của chi nhánh {i+1}: "))
                    
                    total_branch = 0
                    j = 0
                    
                    while j < qty_class_per_branch:
                        qty_students = int(input(f"Nhập số lượng học viên ở lớp {j+1}: "))
                        
                        if qty_students < 0:
                            print("Số lượng học viên không được âm. Vui lòng nhập lại!")
                            continue
                        
                        total_branch += qty_students
                        
                        if qty_students < 10:
                            small_classes_report += f"- Chi nhánh {i+1}, Lớp {j+1} ({qty_students} học viên)\n"
                            has_small_class = True
                        
                        j += 1
                    
                    print(f"==> Tổng số học viên của chi nhánh {i+1} là: {total_branch}")
                    
                    if total_branch > max_students:
                        max_students = total_branch
                        best_branch = i + 1

                print("\n========== BÁO CÁO THỐNG KÊ ==========")
                print(f"1. Chi nhánh có tổng số học viên cao nhất: Chi nhánh {best_branch} ({max_students} học viên)")
                
                print("2. Danh sách các lớp có sĩ số dưới 10 học viên:")
                if has_small_class:
                    print(small_classes_report.strip())
                else:
                    print("Không có lớp nào dưới 10 học viên.")
                print("======================================")

            case "2":
                print("\n*** HƯỚNG DẪN SỬ DỤNG ***")
                print("- Nhấn phím 1 để tiến hành nhập dữ liệu học viên theo từng chi nhánh và lớp học.")
                print("- Hệ thống sẽ tự động tính toán tổng số học viên và tìm ra chi nhánh xuất sắc nhất.")
                print("- Các lớp có dưới 10 học viên sẽ được cảnh báo ở cuối báo cáo.")
                print("-------------------------")

            case "3":
                print("Thoát chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại từ 1 đến 3.")

if __name__ == "__main__":
    main()