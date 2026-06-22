from utils.lesson import VideoLesson, CodingChallenge, HybridAssessment


def create_lesson():
    print("\n--- CHỌN LOẠI BÀI HỌC KHỞI TẠO ---")
    print("1. Video Lesson (Bài học Video Lý Thuyết)")
    print("2. Coding Challenge (Bài tập Thực Hành Code)")
    print("3. Hybrid Assessment (Bài Kiểm Tra Tổng Hợp)")

    choice = input("Chọn loại bài học (1-3): ").strip()

    lesson_code = input("Nhập mã bài học 10 ký tự: ").strip().upper()
    title = input("Nhập tiêu đề bài học: ").strip()

    try:
        if choice == "1":
            lesson = VideoLesson(lesson_code=lesson_code, title=title)
            print(f"Khởi tạo bài học Video thành công!")
        elif choice == "2":
            lesson = CodingChallenge(lesson_code=lesson_code, title=title)
            print(f"Khởi tạo bài học Coding Challenge thành công!")
        elif choice == "3":
            lesson = HybridAssessment(lesson_code=lesson_code, title=title)
            print(f"Khởi tạo bài học Hybrid Assessment thành công!")
        else:
            print("Loại bài học không hợp lệ!")
            return None

        print(f"Tiêu đề bài học: {lesson.title}")
        return lesson
    except ValueError as e:
        print(e)
        return None