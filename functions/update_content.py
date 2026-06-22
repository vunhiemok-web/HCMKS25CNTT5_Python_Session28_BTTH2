def update_lesson_content(lesson):
    if not lesson:
        print("Chưa có bài học nào được chọn!")
        return

    print("\n--- CẬP NHẬT NỘI DUNG & THỜI LƯỢNG ---")
    print("1. Giả lập học viên tăng lượt xem video (Chỉ dành cho Video/Hybrid)")
    print("2. Cập nhật thông số bài học (Thời lượng, testcase...)")

    task = input("Chọn tác vụ (1-2): ").strip()

    try:
        if task == "1":
            if hasattr(lesson, 'play_video'):
                count = lesson.play_video()
                print(f"Ghi nhận thành công! Học viên đã xem video bài học.")
                print(f"Tổng số lượt xem hiện tại: {count} lượt.")
            else:
                print("Chức năng này chỉ áp dụng cho Video Lesson và Hybrid Assessment.")
        elif task == "2":
            if hasattr(lesson, 'number_of_testcases'):
                testcases = int(input("Nhập số lượng testcase kiểm thử mới bổ sung: "))
                lesson.update_content({'testcases': testcases})
                print(f"Cập nhật thông số thành công!")
                print(f"Số lượng testcase hiện tại trên hệ thống: {lesson.number_of_testcases} testcases.")
            else:
                duration = int(input("Nhập thời lượng bài học (phút): "))
                lesson.update_content({'duration': duration})
                print(f"Cập nhật thời lượng thành công! Thời lượng hiện tại: {lesson.duration_minutes} phút.")
        else:
            print("Lựa chọn không hợp lệ!")
    except ValueError as e:
        print(e)