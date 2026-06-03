grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def display_grades(book):
    print('--- BẢNG ĐIỂM HỌC SINH ---')
    print(f'{'Mã SV':<8}| {'Tên Học Sinh':<20}| {'Điểm Toán':<15}| {'Điểm Anh':<15}| {'ĐTB':<8}')
    print('-'*70)
    for student in book:
        math, eng = student['info']
        avg = (math + eng) / 2
        print(f'{student['id']:<8}| {student['name']:<20}| {math:<15}| {eng:<15}| {avg:<8}')
    print('-'*70)    

def add_student(book):
    while True:
        check = False
        input_id = input('Nhập mã sinh viên mới: ')
        for student in book:
            if student['id'] == input_id:
                check = True
                print('id đã tồn tại')
                break
        if not check:
            break
    input_name = input('Nhập tên sinh viên mới: ')
    input_math = float(input('Nhập điểm Toán: '))
    input_eng = float(input('Nhập điểm Anh: '))

    new_student = {
        # 'stt': 1 if len(book) == 0 else book[len(book)-1]['stt'] + 1,
        'id' : input_id,
        'name' : input_name,
        'info' : (input_math, input_eng)
    }
    book.append(new_student)
    print(f'Đã thêm học sinh có Mã SV {input_id}')

def update_scores(book):
    print("\n--- CẬP NHẬT ĐIỂM SỐ ---")
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip()
    
    for student in book:
        if student["id"] == student_id:
            try:
                new_math = float(input("Nhập điểm Toán mới: "))
                new_english = float(input("Nhập điểm Anh mới: "))
            except ValueError:
                print("Lỗi: Điểm số phải là số thực hợp lệ.")
                return
                
            student["info"] = (new_math, new_english)
            print(f"Đã cập nhật điểm cho học sinh {student['id']}")
            return
            
    print(f"Lỗi: Không tìm thấy mã học sinh {student_id} trong hệ thống.")

def delete_student(book):
    print("\n--- XÓA HỒ SƠ HỌC SINH ---")
    student_id = input("Nhập mã học sinh cần xóa: ").strip()
    
    for i in range(len(book)):
        if book[i]["id"] == student_id:
            del_student = book.pop(i)
            print(f"Đã xóa học sinh {student_id} khỏi hệ thống!")
            return
            
    print(f"Lỗi: Không tìm thấy mã học sinh {student_id} để xóa")

def main():
    while True:
        choice = input('''
    === HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5): ''')
        match choice:
            case '1':
                display_grades(grade_book)
            case '2':
                add_student(grade_book)
            case '3':
                update_scores(grade_book)
            case '4':
                delete_student(grade_book)
            case '5': 
                print('Thoát chương trình')
                break
            case _: 
                print('Lựa chọn không hợp lệ vui lòng nhập lại từ (1-5): ')
main()