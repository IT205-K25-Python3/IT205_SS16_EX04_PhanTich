"""

phan tich va thiet ke giai phap: loi chuan hoa du lieu benh an dien tu


MO TAI BAI TOAN:
He thong hien tai bi loi khi nguoi dung nhap dau '' trong ten hoac chuan doan.
Ngoai ra, du lieu nhap vao khong nhat quan ve hoa thuong (vi du: 'nam', 'NAM', 'Nam').
Muc tieu: Sua loi bang cach chuan hoa toan bo dau vao truoc khi luu vao he thong.

1. NGUYEN NEN CAC LOI (ROOT CAUSES)

 Loi 1: Ky tu '' trong ten/chuan doan.
   He thong dung ky tu '' de phan tach cac truong du lieu.
   Neu nguoi dung nhap 'nguyenvana', he thong se doc sai ma benh nhan hoac ten.
 Loi 2: Khong nhat quan hoa thuong.
   'nam', 'NAM', 'Nam' > He thong co the xem la khac nhau.
   'viem phoi' vs 'Viem Phoi' > Khong dep va khong chuan.
 Loi 3: Thieu kiem tra dau vao (Empty input).
   Nhap trong, he thong co the bi crash hoac luu gia tri rong.

2. CHIEN LUOC CHUA LOI (SOLUTION STRATEGY)

 Xu ly dau '':
   Sur dung ham .replace('', ' ') de thay the dau '' bang khoang trang.
   Sau do, sur dung .split() va .join() de tach va gop lai de tao cau truc ten dep.
 Chuan hoa hoa thuong:
   Ten: .title() (Viet hoa dau tu).
   Gioi tinh: .lower() de so sanh, sau do .capitalize() de hien thi.
   Chuan doan: .capitalize() (Viet hoa dau cau).
 Kiem tra rong:
   Luon .strip() truoc khi kiem tra do dai.

3. PHAN TICH INPUT/OUTPUT (FUNCTION SPECIFICATION)


A. HAM HELPER: clean_input_string(text: str) > str
    Input: Chuoi dau vao tu nguoi dung.
    Logic:
     1. Khoi tao bien ket qua  text.
     2. Thay the tat ca dau '' bang khoang trang: .replace('', ' ').
     3. Loai bo khoang trang thua hai ben: .strip().
     4. Tra ve chuoi da lam sach.
    Output: Chuoi da duoc lam sach (chua chua dau '').

B. HAM HELPER: normalize_name(name: str) > str
    Input: Chuoi ten benh nhan.
    Logic:
     1. Goi clean_input_string(name) de xoa dau ''.
     2. Sur dung .title() de viet hoa dau tu.
     3. Tra ve ten da chuan hoa.
    Output: Chuoi ten chuan (vi du: 'Nguyen Van A').

C. HAM HELPER: normalize_diagnosis(diag: str) > str
    Input: Chuoi chuan doan.
    Logic:
     1. Goi clean_input_string(diag) de xoa dau ''.
     2. Sur dung .capitalize() de viet hoa chu cai dau.
     3. Tra ve chuan doan da chuan hoa.
    Output: Chuoi chuan doan chuan.

D. CHUC NANG: fix_and_save_patient(patient_list) > None
    Input: Danh sach benh nhan (List).
    Logic:
     1. Lap qua tung benh nhan.
     2. Rut ra ten va chuan doan cu.
     3. Goi normalize_name va normalize_diagnosis.
     4. Cap nhat lai vao danh sach.
     5. In ra ke qua truoc va sau khi sua.
    Output: None (Cap nhat truc tiep).

E. CHUC NANG: main()
    Logic:
     1. Khoi tao du lieu co loi (co dau '').
     2. Goi ham sua loi.
     3. Hien thi ket qua.

4. EDGE CASES (TRUONG HOP BIEN)

 Ten co nhieu dau '': 'nguyenvana' > 'Nguyen Van A'.
 Ten co khoang trang thua: ' Nguyen Van A ' > 'Nguyen Van A'.
 Ten chi co dau '': '' > 'A' (sau khi title) hoac trong neu khong co chu.
 Chuoi rong: '' > '' (khong loi).

"""

patients = []

def clean_string(text):
    """Làm sạch ký tự '-' và khoảng trắng thừa"""
    return str(text).replace('-', ' ').strip()

def add_patient():
    print("\n--- 1. Thêm bệnh nhân ---")
    ma = input("Nhập mã BN: ").strip()
    ten = clean_string(input("Nhập tên: "))
    tuoi = int(input("Nhập tuổi: "))
    gioi_tinh = clean_string(input("Nhập giới tính: "))
    chuan_doan = clean_string(input("Nhập chẩn đoán: "))
    
    # Lưu dưới dạng dictionary
    patients.append({
        "ma": ma,
        "ten": ten.title(),
        "tuoi": tuoi,
        "gt": gioi_tinh.capitalize(),
        "cd": chuan_doan.capitalize()
    })
    print("Đã thêm bệnh nhân thành công!")

def list_patients():
    print("\n--- 2. Danh sách bệnh nhân ---")
    if not patients:
        print("Danh sách trống.")
        return
    for p in patients:
        print(f"ID: {p['ma']} | Tên: {p['ten']} | Tuổi: {p['tuoi']} | GT: {p['gt']} | CĐ: {p['cd']}")

def search_patient():
    print("\n--- 3. Tìm kiếm bệnh nhân ---")
    key = input("Nhập tên hoặc mã để tìm: ").lower()
    found = False
    for p in patients:
        if key in p['ma'].lower() or key in p['ten'].lower():
            print(f"Tìm thấy: {p['ten']} - CĐ: {p['cd']}")
            found = True
    if not found: print("Không tìm thấy kết quả.")

def classify_age():
    print("\n--- 4. Phân loại nhóm tuổi ---")
    for p in patients:
        age = p['tuoi']
        if age < 18: group = "Trẻ em"
        elif age <= 60: group = "Người lớn"
        else: group = "Người cao tuổi"
        print(f"- {p['ten']} ({age} tuổi): {group}")

def normalize_all():
    print("\n--- 5. Chuẩn hóa toàn bộ dữ liệu ---")
    for p in patients:
        p['ten'] = p['ten'].title()
        p['cd'] = p['cd'].capitalize()
    print("Dữ liệu đã được chuẩn hóa lại toàn bộ.")

def main():
    while True:
        print("\n--- HỆ THỐNG QUẢN LÝ BỆNH ÁN ---")
        print("1. Thêm bệnh nhân")
        print("2. Hiển thị danh sách")
        print("3. Tìm kiếm bệnh nhân")
        print("4. Phân loại nhóm tuổi")
        print("5. Chuẩn hóa dữ liệu")
        print("0. Thoát")
        
        choice = input("Chọn chức năng (0-5): ")
        
        if choice == '1': add_patient()
        elif choice == '2': list_patients()
        elif choice == '3': search_patient()
        elif choice == '4': classify_age()
        elif choice == '5': normalize_all()
        elif choice == '0': 
            print("Thoát chương trình.")
            break
        else: print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()