def validate_gender(gender_input):
    clean_gender = gender_input.strip().lower()
    if clean_gender == "nam" or clean_gender == "nu":
        return True
    return False

def find_patient_index(patient_list, patient_id):
    clean_id = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == clean_id:
            return i
    return -1

def display_patients(patient_list):
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    for idx, patient in enumerate(patient_list, start=1):
        p_id, p_name, p_gender, p_diag = patient
        print(f"{idx}. Mã: {p_id:<5} | Tên: {p_name:<15} | Giới tính: {p_gender:<4} | Bệnh: {p_diag}")

def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    p_id = input("Nhập mã bệnh nhân: ").strip()
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return
    
    p_id_upper = p_id.upper()
    if find_patient_index(patient_list, p_id_upper) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    p_name = input("Nhập tên bệnh nhân: ").strip()
    if not p_name:
        print("Tên bệnh nhân không được để trống!")
        return
    p_name_title = p_name.title()

    while True:
        p_gender_input = input("Nhập giới tính Nam/Nu: ")
        if validate_gender(p_gender_input):
            p_gender_final = p_gender_input.strip().lower().capitalize()
            break
        else:
            print("\nGiới tính không hợp lệ, vui lòng nhập lại!")

    p_diag = input("Nhập chẩn đoán bệnh: ").strip()
    if not p_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return
    p_diag_cap = p_diag.capitalize()

    new_patient = [p_id_upper, p_name_title, p_gender_final, p_diag_cap]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    p_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return

    idx = find_patient_index(patient_list, p_id)
    if idx == -1:
        print(f"Không tìm thấy hồ sơ mang mã {p_id.upper()}!")
        return

    target_patient = patient_list[idx]
    print(f"Tìm thấy bệnh nhân: {target_patient[1]}")
    print(f"Chẩn đoán hiện tại: {target_patient[3]}")
    
    new_diag = input("Nhập chẩn đoán mới: ").strip()
    if not new_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return
        
    target_patient[3] = new_diag.capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    
    if not keyword:
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0
    keyword_lower = keyword.lower()
    results = []

    for patient in patient_list:
        current_diag_lower = patient[3].lower()
        if keyword_lower in current_diag_lower:
            results.append(patient)
            count += 1

    if results:
        print("Kết quả tìm kiếm:")
        for idx, patient in enumerate(results, start=1):
            p_id, p_name, p_gender, p_diag = patient
            print(f"{idx}. Mã: {p_id:<5} | Tên: {p_name:<15} | Giới tính: {p_gender:<4} | Bệnh: {p_diag}")
    else:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

def main():
    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("=============================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == "1":
            display_patients(patients)
        elif choice == "2":
            add_patient(patients)
        elif choice == "3":
            update_diagnosis(patients)
        elif choice == "4":
            search_by_disease(patients)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")
main()