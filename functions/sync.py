from utils.cloud_services import AWSS3StorageService, GoogleCloudStorageService


def sync_to_cloud(cloud_service, lesson):
    """Duck Typing: chỉ cần có phương thức upload_lesson"""
    try:
        cloud_service.upload_lesson(lesson)
    except AttributeError:
        print("Dịch vụ lưu trữ đám mây không hợp lệ hoặc chưa ký kết chứng chỉ API liên thông.")


def sync_lesson(lesson):
    if not lesson:
        print("Chưa có bài học nào được chọn!")
        return

    print("\n--- ĐỒNG BỘ BÀI GIẢNG LÊN NỀN TẢNG ĐÁM MÂY ---")
    print("1. Đồng bộ lên máy chủ AWS S3 Storage")
    print("2. Đồng bộ lên máy chủ Google Cloud Storage")

    choice = input("Chọn dịch vụ lưu trữ (1-2): ").strip()

    if choice == "1":
        service = AWSS3StorageService()
    elif choice == "2":
        service = GoogleCloudStorageService()
    else:
        print("Lựa chọn không hợp lệ!")
        return

    sync_to_cloud(service, lesson)