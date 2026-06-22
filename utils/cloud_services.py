class AWSS3StorageService:
    def upload_lesson(self, lesson):
        print(f"[Hệ thống AWS S3] Đang khởi tạo luồng băng thông kết nối tới LMS...")
        print(f"Xác thực dịch vụ bằng Duck Typing thành công!")
        print(f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học {lesson.lesson_code} lên cụm máy chủ an toàn.")


class GoogleCloudStorageService:
    def upload_lesson(self, lesson):
        print(f"[Hệ thống Google Cloud] Đang khởi tạo kết nối Storage Bucket...")
        print(f"Xác thực dịch vụ bằng Duck Typing thành công!")
        print(f"Hệ thống lưu trữ đám mây đã upload toàn bộ tài nguyên của bài học {lesson.lesson_code} lên cụm máy chủ an toàn.")