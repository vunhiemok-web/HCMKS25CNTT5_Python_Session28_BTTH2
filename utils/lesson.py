from abc import ABC, abstractmethod


class BaseLesson(ABC):
    platform_name = "Rikkei Academy LMS"
    base_completion_points = 10

    def __init__(self, lesson_code: str, title: str, **kwargs):
        self.lesson_code = self.validate_lesson_code(lesson_code)
        self.title = self._normalize_title(title)
        self.__duration_minutes = 0
        super().__init__(**kwargs)

    @staticmethod
    def validate_lesson_code(lesson_code: str) -> str:
        """Kiểm tra mã bài học phải bắt đầu bằng LMS và đúng 10 ký tự"""
        if not lesson_code.startswith("LMS") or len(lesson_code) != 10:
            raise ValueError("Mã bài học không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng LMS.")
        return lesson_code

    def _normalize_title(self, title: str) -> str:
        """Chuẩn hóa tiêu đề: in hoa, xóa khoảng trắng thừa"""
        return " ".join(title.strip().upper().split())

    @classmethod
    def update_base_points(cls, new_points: int):
        """Cập nhật điểm cơ sở cho toàn bộ bài học"""
        cls.base_completion_points = new_points

    @property
    def duration_minutes(self):
        """Property chỉ đọc thời lượng bài học"""
        return self.__duration_minutes

    def _set_duration(self, minutes: int):
        """Phương thức nội bộ để cập nhật thời lượng (được gọi từ subclass)"""
        if minutes <= 0:
            raise ValueError("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0")
        self.__duration_minutes = minutes

    @abstractmethod
    def calculate_completion_score(self):
        pass

    @abstractmethod
    def update_content(self, new_data):
        pass

    def __add__(self, other):
        """Nạp chồng toán tử + : cộng thời lượng bài học"""
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes + other.duration_minutes

    def __lt__(self, other):
        """Nạp chồng toán tử < : so sánh thời lượng"""
        if not isinstance(other, BaseLesson):
            return NotImplemented
        return self.duration_minutes < other.duration_minutes

    def __str__(self):
        return f"{self.title} ({self.lesson_code})"


class VideoLesson(BaseLesson):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.video_quality = "1080p"
        self.view_count = 0

    def calculate_completion_score(self):
        """Điểm = base + (thời lượng * 0.5)"""
        return self.base_completion_points + int(self.duration_minutes * 0.5)

    def update_content(self, new_data):
        """Cập nhật thông tin video"""
        if isinstance(new_data, dict):
            if 'quality' in new_data:
                self.video_quality = new_data['quality']
            if 'duration' in new_data:
                self._set_duration(new_data['duration'])

    def play_video(self):
        """Giả lập xem video - tăng lượt xem"""
        self.view_count += 1
        return self.view_count


class CodingChallenge(BaseLesson):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.number_of_testcases = 0
        self.difficulty_multiplier = 1.0

    def calculate_completion_score(self):
        """Điểm = base * testcases * multiplier"""
        return int(self.base_completion_points * self.number_of_testcases * self.difficulty_multiplier)

    def update_content(self, new_data):
        """Cập nhật testcase"""
        if isinstance(new_data, dict):
            if 'testcases' in new_data:
                count = new_data['testcases']
                if count <= 0:
                    raise ValueError("Thời lượng bài học và thông số kiểm thử không được nhỏ hơn hoặc bằng 0")
                self.number_of_testcases = count
            if 'multiplier' in new_data:
                self.difficulty_multiplier = new_data['multiplier']


class HybridAssessment(VideoLesson, CodingChallenge):
    def __init__(self, **kwargs):
        # MRO: HybridAssessment -> VideoLesson -> CodingChallenge -> BaseLesson
        super().__init__(**kwargs)
        self.number_of_testcases = 0  # Khởi tạo từ CodingChallenge

    def calculate_completion_score(self):
        """Kết hợp cả 2 cơ chế tính điểm"""
        video_score = VideoLesson.calculate_completion_score(self)
        coding_score = CodingChallenge.calculate_completion_score(self)
        return video_score + coding_score

    def update_content(self, new_data):
        """Cập nhật cả video và coding"""
        VideoLesson.update_content(self, new_data)
        CodingChallenge.update_content(self, new_data)