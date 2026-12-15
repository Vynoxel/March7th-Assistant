"""Bảng dịch nhật ký nằm ở utils/vi_logs.py, dùng chung cho bản Android và bản máy tính."""
try:
    from utils.vi_logs import translate
except ImportError:  # gói APK cũ chưa có utils/vi_logs.py
    def translate(message):
        return message
