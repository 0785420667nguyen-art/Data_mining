"""
Bước 2: Tiền xử lý và chuẩn hóa dữ liệu đa ngôn ngữ
"""
import pandas as pd
import re
import string
import os
from langdetect import detect, LangDetectException

class TextPreprocessor:
    """
    Class xử lý và chuẩn hóa text đa ngôn ngữ
    """
    
    def __init__(self):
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
        """Xóa URL"""
        url_pattern = re.compile(r'https?://\S+|www\.\S+')
        return url_pattern.sub('', text)
    
    def remove_html_tags(self, text):
        """Xóa HTML tags"""
        html_pattern = re.compile(r'<.*?>')
        return html_pattern.sub('', text)
    
    def remove_emojis(self, text):
        """Xóa emoji"""
        return self.emoji_pattern.sub('', text)
    
    def normalize_whitespace(self, text):
        """Chuẩn hóa khoảng trắng"""
        # Xóa khoảng trắng thừa
        text = re.sub(r'\s+', ' ', text)
        return text.strip()
    
    def normalize_repeated_chars(self, text):
        """Chuẩn hóa ký tự lặp lại (coooool -> cool)"""
        # Giữ tối đa 2 ký tự giống nhau liên tiếp
        return re.sub(r'(.)\1{2,}', r'\1\1', text)
    
    def remove_special_chars(self, text, keep_punctuation=True):
        """Xóa ký tự đặc biệt"""
        if keep_punctuation:
            # Chỉ giữ chữ cái, số, khoảng trắng và dấu câu cơ bản
            pattern = r'[^a-zA-Z0-9\s\.,!?\-àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđÀÁẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÈÉẺẼẸÊẾỀỂỄỆÌÍỈĨỊÒÓỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢÙÚỦŨỤƯỨỪỬỮỰỲÝỶỸỴĐéèêëàâäôöùûüçñíóúÉÈÊËÀÂÄÔÖÙÛÜÇÑÍÓÚáéíóúñÁÉÍÓÚÑ]'
        else:
            # Chỉ giữ chữ cái, số và khoảng trắng
            pattern = r'[^a-zA-Z0-9\s àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđÀÁẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÈÉẺẼẸÊẾỀỂỄỆÌÍỈĨỊÒÓỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢÙÚỦŨỤƯỨỪỬỮỰỲÝỶỸỴĐéèêëàâäôöùûüçñíóúÉÈÊËÀÂÄÔÖÙÛÜÇÑÍÓÚáéíóúñÁÉÍÓÚÑ]'
        return re.sub(pattern, ' ', text)
    
    def detect_language(self, text):
        """Phát hiện ngôn ngữ"""
        try:
            return detect(text)
        except LangDetectException:
            return 'unknown'
    
    def clean_text(self, text, remove_emoji=True, keep_punctuation=True):
        """
        Pipeline xử lý text đầy đủ
        """
        if pd.isna(text) or text == '':
            return ''
        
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

def preprocess_dataset(input_file='data/raw/all_reviews_merged.csv'):
    """
    Tiền xử lý dataset đầy đủ
    """
    print("\n" + "="*60)
    print("BƯỚC 2: TIỀN XỬ LÝ VÀ CHUẨN HÓA DỮ LIỆU")
    print("="*60 + "\n")
    
    # Đọc dữ liệu
    print(f"Đọc dữ liệu từ: {input_file}")
    df = pd.read_csv(input_file)
    print(f"✓ Đã đọc {len(df)} reviews\n")
    
    # Khởi tạo preprocessor
    preprocessor = TextPreprocessor()
    
    # 1. Xử lý giá trị null
    print("[1/7] Xử lý giá trị null...")
    df['text'] = df['text'].fillna('')
    df['sentiment'] = df['sentiment'].fillna('neutral')
    df['language'] = df['language'].fillna('unknown')
    print(f"✓ Đã xử lý null values")
    
    # 2. Làm sạch text
    print("\n[2/7] Làm sạch text (xóa URL, HTML, emoji, ký tự đặc biệt)...")
    df['text_cleaned'] = df['text'].apply(
        lambda x: preprocessor.clean_text(x, remove_emoji=True, keep_punctuation=True)
    )
    print(f"✓ Đã làm sạch text")
    
    # 3. Tạo version không dấu câu (cho một số mô hình)
    print("\n[3/7] Tạo version không dấu câu...")
    df['text_no_punct'] = df['text'].apply(
        lambda x: preprocessor.clean_text(x, remove_emoji=True, keep_punctuation=False)
    )
    print(f"✓ Đã tạo text không dấu câu")
    
    # 4. Phát hiện ngôn ngữ thực tế
    print("\n[4/7] Phát hiện ngôn ngữ tự động...")
    df['detected_language'] = df['text_cleaned'].apply(preprocessor.detect_language)
    print(f"✓ Đã phát hiện ngôn ngữ")
    
    # 5. Tính độ dài text
    print("\n[5/7] Tính toán thống kê text...")
    df['text_length'] = df['text_cleaned'].str.len()
    df['word_count'] = df['text_cleaned'].str.split().str.len()
    print(f"✓ Đã tính độ dài và số từ")
    
    # 6. Xóa các dòng text rỗng
    print("\n[6/7] Xóa các review rỗng...")
    before_count = len(df)
    df = df[df['text_cleaned'].str.len() > 0]
    removed_count = before_count - len(df)
    print(f"✓ Đã xóa {removed_count} reviews rỗng")
    
    # 7. Chuẩn hóa sentiment labels
    print("\n[7/7] Chuẩn hóa sentiment labels...")
    df['sentiment'] = df['sentiment'].str.lower().str.strip()
    print(f"✓ Đã chuẩn hóa labels")
    
    # Lưu dữ liệu đã xử lý
    output_file = 'data/processed/reviews_preprocessed.csv'
    os.makedirs('data/processed', exist_ok=True)
    df.to_csv(output_file, index=False, encoding='utf-8-sig')
    
    # Hiển thị thống kê
    print("\n" + "="*60)
    print("THỐNG KÊ SAU TIỀN XỬ LÝ")
    print("="*60)
    print(f"Tổng số reviews: {len(df)}")
    print(f"\nPhân bố ngôn ngữ (gán nhãn):")
    print(df['language'].value_counts())
    print(f"\nPhân bố ngôn ngữ (tự động phát hiện):")
    print(df['detected_language'].value_counts())
    print(f"\nPhân bố sentiment:")
    print(df['sentiment'].value_counts())
    print(f"\nThống kê độ dài text:")
    print(f"  - Trung bình: {df['text_length'].mean():.1f} ký tự")
    print(f"  - Ngắn nhất: {df['text_length'].min()} ký tự")
    print(f"  - Dài nhất: {df['text_length'].max()} ký tự")
    print(f"\nThống kê số từ:")
    print(f"  - Trung bình: {df['word_count'].mean():.1f} từ")
    print(f"  - Ngắn nhất: {df['word_count'].min()} từ")
    print(f"  - Dài nhất: {df['word_count'].max()} từ")
    
    print(f"\n✓ Đã lưu dữ liệu đã xử lý vào: {output_file}")
    
    # Hiển thị ví dụ
    print("\n" + "="*60)
    print("VÍ DỤ SO SÁNH TRƯỚC VÀ SAU XỬ LÝ")
    print("="*60)
    sample = df.sample(min(3, len(df)))
    for idx, row in sample.iterrows():
        print(f"\n[Review {row.get('review_id', idx)}]")
        print(f"Ngôn ngữ: {row['language']} (phát hiện: {row['detected_language']})")
        print(f"Sentiment: {row['sentiment']}")
        print(f"Trước: {row['text'][:100]}...")
        print(f"Sau:  {row['text_cleaned'][:100]}...")
    
    return df

if __name__ == '__main__':
    import os
    df = preprocess_dataset()
    print("\n✓ Hoàn thành bước 2!")
