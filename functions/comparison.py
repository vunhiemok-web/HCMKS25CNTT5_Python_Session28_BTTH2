def compare_lessons(current_lesson, lessons):
    if not current_lesson or len(lessons) < 2:
        print("Cần ít nhất 2 bài học để so sánh!")
        return

    print("\n--- ĐỒNG BỘ & SO SÁNH THỜI LƯỢNG (OPERATOR OVERLOADING) ---")
    print(f"Bài học hiện tại (A): {current_lesson.title} (Thời lượng: {current_lesson.duration_minutes} phút)")

    print("\nDanh sách bài học khác:")
    for i, les in enumerate(lessons):
        if les.lesson_code != current_lesson.lesson_code:
            print(f"{i}. {les.lesson_code} - {les.title} ({les.duration_minutes} phút)")

    try:
        idx = int(input("Chọn bài học đối ứng (B): "))
        other = lessons[idx]
        if other.lesson_code == current_lesson.lesson_code:
            print("Không thể so sánh với chính mình!")
            return

        print(f"\n[Kết quả So sánh (__lt__)]: ", end="")
        if current_lesson < other:
            print(f"Thời lượng bài học A NGẮN HƠN thời lượng bài học B.")
        else:
            print(f"Thời lượng bài học A DÀI HƠN hoặc BẰNG thời lượng bài học B.")

        total = current_lesson + other
        print(f"[Kết quả Tổng hợp (__add__)]: Tổng thời lượng học tập của cả 2 bài học là: {total} phút.")

    except (ValueError, IndexError, TypeError):
        print("Lựa chọn không hợp lệ!")