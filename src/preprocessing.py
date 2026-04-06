import os
import re
import pandas as pd
from langdetect import detect, LangDetectException

from src.data_loader import DataLoader


class TextPreprocessor:
    """
    Lớp dùng để làm sạch và chuẩn hóa dữ liệu văn bản.
    """

    def __init__(self):
        self.url_pattern = re.compile(r"https?://\S+|www\.\S+")
        self.html_pattern = re.compile(r"<.*?>")
        # Từ điển emoji phổ biến
        self.emoji_pattern = re.compile(
            "["
            "\U0001F600-\U0001F64F"  # emoticons
            "\U0001F300-\U0001F5FF"  # symbols & pictographs
            "\U0001F680-\U0001F6FF"  # transport & map symbols
            "\U0001F1E0-\U0001F1FF"  # flags
            "\U00002702-\U000027B0"
            "\U000024C2-\U0001F251"
            "]+",
            flags=re.UNICODE
        )

    def remove_urls(self, text):
        return self.url_pattern.sub("", text)

    def remove_html_tags(self, text):
        return self.html_pattern.sub("", text)

    def remove_emojis(self, text):
        return self.emoji_pattern.sub("", text)

    def normalize_repeated_chars(self, text):
        """
        Ví dụ: coooool -> cool
        Giữ tối đa 2 ký tự lặp liên tiếp
        """
        return re.sub(r"(.)\1{2,}", r"\1\1", text)

    def remove_special_chars(self, text, keep_punctuation=True):
        """
        Xóa ký tự đặc biệt.
        Nếu keep_punctuation=True thì giữ lại dấu câu cơ bản.
        """
        if keep_punctuation:
            # Chỉ giữ chữ cái, số, khoảng trắng và dấu câu cơ bản
            pattern = r'[^a-zA-Z0-9\s\.,!?\-àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđÀÁẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÈÉẺẼẸÊẾỀỂỄỆÌÍỈĨỊÒÓỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢÙÚỦŨỤƯỨỪỬỮỰỲÝỶỸỴĐéèêëàâäôöùûüçñíóúÉÈÊËÀÂÄÔÖÙÛÜÇÑÍÓÚáéíóúñÁÉÍÓÚÑ]'
        else:
            # Chỉ giữ chữ cái, số và khoảng trắng
            pattern = r'[^a-zA-Z0-9\s àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđÀÁẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÈÉẺẼẸÊẾỀỂỄỆÌÍỈĨỊÒÓỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢÙÚỦŨỤƯỨỪỬỮỰỲÝỶỸỴĐéèêëàâäôöùûüçñíóúÉÈÊËÀÂÄÔÖÙÛÜÇÑÍÓÚáéíóúñÁÉÍÓÚÑ]'

        return re.sub(pattern, " ", text)

    def normalize_whitespace(self, text):
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    def detect_language(self, text):
        """
        Phát hiện ngôn ngữ của câu review.
        """
        try:
            if not text or not text.strip():
                return "unknown"
            return detect(text)
        except LangDetectException:
            return "unknown"

    def clean_text(self, text, remove_emoji=True, keep_punctuation=True):
        """
        Pipeline làm sạch văn bản.
        """
        if pd.isna(text) or text == "":
            return ""

        text = str(text)
        
        # 1. Xóa URL
        text = self.remove_urls(text)
        
        # 2. Xóa HTML tags
        text = self.remove_html_tags(text)
        
        # 3. Xóa emoji (tùy chọn)
        if remove_emoji:
            text = self.remove_emojis(text)
        
        # 4. Chuẩn hóa ký tự lặp
        text = self.normalize_repeated_chars(text)
        
        # 5. Xóa ký tự đặc biệt
        text = self.remove_special_chars(text, keep_punctuation)
        
        # 6. Chuẩn hóa khoảng trắng
        text = self.normalize_whitespace(text)

        return text


def preprocess_dataset(
    input_file="data/raw/data.csv",
    output_file="data/processed/reviews_preprocessed.csv"
):
    """
    Đọc dữ liệu thô, tiền xử lý và lưu dữ liệu đã chuẩn hóa.
    """
    print("\n" + "=" * 60)
    print("TIỀN XỬ LÝ VÀ CHUẨN HÓA DỮ LIỆU")
    print("=" * 60)

    print(f"\nĐọc dữ liệu từ: {input_file}")
    loader = DataLoader(input_file)
    df = loader.load_data()
    print(f"✓ Đã đọc {len(df)} dòng dữ liệu")

    review_column = loader.find_review_column(df)

    df = df.copy()
    if review_column != "review":
        df.rename(columns={review_column: "review"}, inplace=True)

    # Đổi tên cột về review cho thống nhất
    df = df.copy()
    if review_column != "review":
        df.rename(columns={review_column: "review"}, inplace=True)

    preprocessor = TextPreprocessor()

    # 1. Xử lý giá trị rỗng
    print("\n[1/6] Xử lý giá trị rỗng...")
    df["review"] = df["review"].fillna("")
    print("✓ Đã xử lý giá trị rỗng")

    # 2. Tạo text_cleaned
    print("\n[2/6] Làm sạch văn bản...")
    df["text_cleaned"] = df["review"].apply(
        lambda x: preprocessor.clean_text(
            text=x,
            remove_emoji=True,
            keep_punctuation=True
        )
    )
    print("✓ Đã tạo cột text_cleaned")

    # 3. Tạo text_no_punct
    print("\n[3/6] Tạo phiên bản không dấu câu...")
    df["text_no_punct"] = df["review"].apply(
        lambda x: preprocessor.clean_text(
            text=x,
            remove_emoji=True,
            keep_punctuation=False
        )
    )
    print("✓ Đã tạo cột text_no_punct")

    # 4. Phát hiện ngôn ngữ
    print("\n[4/6] Phát hiện ngôn ngữ...")
    df["detected_language"] = df["text_cleaned"].apply(preprocessor.detect_language)
    print("✓ Đã phát hiện ngôn ngữ")

    # 5. Tính thống kê văn bản
    print("\n[5/6] Tính độ dài văn bản...")
    df["text_length"] = df["text_cleaned"].str.len()
    df["word_count"] = df["text_cleaned"].str.split().str.len()
    print("✓ Đã tính text_length và word_count")

    # 6. Xóa dòng rỗng sau xử lý
    print("\n[6/6] Xóa review rỗng sau tiền xử lý...")
    before_count = len(df)
    df = df[df["text_cleaned"].str.len() > 0].copy()
    removed_count = before_count - len(df)
    print(f"✓ Đã xóa {removed_count} dòng rỗng")

    # Tạo thư mục output nếu chưa có
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # Lưu file
    df.to_csv(output_file, index=False, encoding="utf-8-sig")
    print(f"\n✓ Đã lưu dữ liệu đã xử lý vào: {output_file}")

    # In thống kê
    print("\n" + "=" * 60)
    print("THỐNG KÊ SAU TIỀN XỬ LÝ")
    print("=" * 60)
    print(f"Tổng số review: {len(df)}")

    print("\nPhân bố ngôn ngữ phát hiện được:")
    print(df["detected_language"].value_counts())

    print("\nThống kê độ dài text:")
    print(f"- Trung bình: {df['text_length'].mean():.1f} ký tự")
    print(f"- Ngắn nhất: {df['text_length'].min()} ký tự")
    print(f"- Dài nhất: {df['text_length'].max()} ký tự")

    print("\nThống kê số từ:")
    print(f"- Trung bình: {df['word_count'].mean():.1f} từ")
    print(f"- Ngắn nhất: {df['word_count'].min()} từ")
    print(f"- Dài nhất: {df['word_count'].max()} từ")

    # In ví dụ trước/sau xử lý
    print("\n" + "=" * 60)
    print("VÍ DỤ TRƯỚC VÀ SAU XỬ LÝ")
    print("=" * 60)

    sample_df = df.sample(min(3, len(df)), random_state=42)

    for index, row in sample_df.iterrows():
        print(f"\n[Review {index}]")
        print(f"Ngôn ngữ phát hiện: {row['detected_language']}")
        print(f"Trước: {row['review'][:100]}...")
        print(f"Sau  : {row['text_cleaned'][:100]}...")

    return df