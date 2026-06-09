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

def clean_input_string(text):
    """
    Lam sach chuoi dau vao.
    - Loai bo dau '-' va thay bang khoang trang.
    - Xoa khoang trang thua hai ben.
    """
    if not text:
        return ""
    # Thay the dau '-' bang khoang trang
    cleaned = text.replace('-', ' ')
    # Xoa khoang trang thua
    cleaned = cleaned.strip()
    return cleaned

def normalize_name(name_input):
    """
    Chuan hoa ten benh nhan.
    - Xoa dau '-'.
    - Viet hoa dau tu (Title Case).
    """
    cleaned = clean_input_string(name_input)
    if not cleaned:
        return ""
    return cleaned.title()

def normalize_diagnosis(diag_input):
    """
    Chuan hoa chuan doan.
    - Xoa dau '-'.
    - Viet hoa dau cau (Capitalize).
    """
    cleaned = clean_input_string(diag_input)
    if not cleaned:
        return ""
    return cleaned.capitalize()

def fix_and_save_patient(patient_list):
    """
    Xu ly danh sach benh nhan de sua loi chuan hoa.
    Input: Danh sach benh nhan (List of Lists).
    Output: None (Cap nhat truc tiep vao danh sach).
    """
    print("\n----- BAT DAU SUA LOI CHUAN HOA DU LIEU -----")
    if not patient_list:
        print("Du lieu troi rong.")
        return

    for index, patient in enumerate(patient_list):
        # patient: [Ma, Ten, Gioi Tinh, Chuan Doan]
        old_name = patient
        old_diag = patient

        # Chuan hoa
        new_name = normalize_name(old_name)
        new_diag = normalize_diagnosis(old_diag)

        # Cap nhat neu co thay doi
        if old_name != new_name or old_diag != new_diag:
            print(f"Da sua loi cho benh nhan {patient}:")
            print(f"  Ten: '{old_name}' -> '{new_name}'")
            print(f"  Chan doan: '{old_diag}' -> '{new_diag}'")
            patient = new_name
            patient = new_diag
        else:
            print(f"Benh nhan {patient} da dung chuan.")

    print("Ket thuc qua trinh sua loi.")

def display_patients(patient_list):
    """
    Hien thi danh sach benh nhan.
    """
    print("\n----- DANH SACH BENH Nhan (SAU KHI SUA) -----")
    if not patient_list:
        print("Khong co du lieu.")
        return

    for i, p in enumerate(patient_list, 1):
        print(f"{i}. Ma: {p} | Ten: {p} | GT: {p} | Benh: {p}")

def main():
    """
    Ham chinh chuong trinh.
    """
    # Du lieu mau co loi (co dau '-', hoa thuong khong dung)
    patients = [
        ["BN001", "nguyen-van-a", "nam", "viem-phoi"],
        ["BN002", "tran--thi-b", "NU", "sot-xuat-huyet"], # Co 2 dau '-'
        ["BN003", "le van c", "Nam", "dau-da-day"],
        ["BN004", " pham van d ", "nu", "viem gan b"] # Co khoang trang thua
    ]

    print("--- DU LIEU CU (CO LOI) ---")
    display_patients(patients)

    # Chay ham sua loi
    fix_and_save_patient(patients)

    print("\n--- DU LIEU MOI (DA CHUAN HOA) ---")
    display_patients(patients)

if __name__ == "__main__":
    main()