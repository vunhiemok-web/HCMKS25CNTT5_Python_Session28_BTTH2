from functions.creation import create_lesson
from functions.info_mro import show_lesson_info
from functions.update_content import update_lesson_content
from functions.score import calculate_and_show_score
from functions.comparison import compare_lessons
from functions.sync import sync_lesson

lessons = []
current_lesson = None

while True:
    print("""
===== RIKKEI ACADEMY LMS SIMULATOR PRO =====
1. Khởi tạo bài học mới (Chọn loại bài học nội dung)
2. Xem thông tin bài học & Kiểm tra thứ tự kế thừa (MRO)
3. Cập nhật thời lượng & Nội dung bài học (Tính đa hình)
4. Xem chi tiết điểm thưởng hoàn thành bài học
5. Kiểm tra gộp thời lượng & So sánh độ dài bài học (Overloading)
6. Đồng bộ bài giảng lên Nền tảng Đám mây (Duck Typing)
7. Thoát chương trình
============================================
    """)

    choice = input("Chọn chức năng (1-7): ").strip()

    match choice:
        case "1":
            new_lesson = create_lesson()
            if new_lesson:
                lessons.append(new_lesson)
                current_lesson = new_lesson
        case "2":
            show_lesson_info(current_lesson)
        case "3":
            update_lesson_content(current_lesson)
        case "4":
            calculate_and_show_score(current_lesson)
        case "5":
            compare_lessons(current_lesson, lessons)
        case "6":
            sync_lesson(current_lesson)
        case "7":
            print("Cảm ơn bạn đã trải nghiệm hệ thống Quản lý Bài học Rikkei Academy LMS Pro!")
            break
        case _:
            print("Vui lòng chỉ nhập lựa chọn từ 1 - 7")