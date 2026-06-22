def show_lesson_info(lesson):
    if not lesson:
        print("Chưa có bài học nào được chọn!")
        return

    print("\n--- THÔNG TIN BÀI HỌC HIỆN TẠI ---")
    print(f"Loại bài học: {type(lesson).__name__}")
    print(f"Nền tảng: {lesson.platform_name}")
    print(f"Mã bài học: {lesson.lesson_code}")
    print(f"Tiêu đề bài học: {lesson.title}")
    print(f"Thời lượng bài học: {lesson.duration_minutes} phút")

    if hasattr(lesson, 'video_quality'):
        print(f"Chất lượng video: {lesson.video_quality}")
    if hasattr(lesson, 'number_of_testcases'):
        print(f"Số lượng testcase lập trình: {lesson.number_of_testcases} bài")

    print(f"\nMRO (Method Resolution Order): {type(lesson).__mro__}")