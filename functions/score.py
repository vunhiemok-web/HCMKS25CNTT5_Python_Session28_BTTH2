def calculate_and_show_score(lesson):
    if not lesson:
        print("Chưa có bài học nào được chọn!")
        return

    score = lesson.calculate_completion_score()
    print("\n--- CHI TIẾT ĐIỂM THƯỞNG HOÀN THÀNH ---")
    print(f"Bài học: {lesson.title} (Loại: {type(lesson).__name__})")
    print(f"Điểm cơ sở hệ thống: {lesson.base_completion_points} XP")
    print(f"Thời lượng tích lũy: {lesson.duration_minutes} phút")

    if hasattr(lesson, 'number_of_testcases'):
        print(f"Số lượng testcase cấu hình: {lesson.number_of_testcases} bài")

    print(f"Tổng điểm kinh nghiệm (XP) nhận được khi hoàn thành: {score} XP")