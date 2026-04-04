# 🎬 Sentiment Analysis - Movie Reviews (Multilingual)

Đồ án Data Mining: Phân tích cảm xúc review phim đa ngôn ngữ

**Sinh viên thực hiện:** [Tên của bạn]  
**MSSV:** [MSSV của bạn]  
**Lớp:** [Lớp của bạn]

---

## 📋 CHECKLIST CÔNG VIỆC

### ✅ Đã hoàn thành

- [x] **Thu thập dữ liệu (Data Collection)**
  - [x] Tạo dataset review phim đa ngôn ngữ (240 reviews)
  - [x] 4 ngôn ngữ: English, Vietnamese, French, Spanish
  - [x] Gán nhãn sentiment: positive, negative, neutral
  - [x] Cân bằng dữ liệu: 60 reviews/ngôn ngữ

- [x] **Tiền xử lý dữ liệu (Data Preprocessing)**
  - [x] Xóa URL, HTML tags, emoji
  - [x] Chuẩn hóa ký tự lặp (coooool → cool)
  - [x] Xóa ký tự đặc biệt
  - [x] Phát hiện ngôn ngữ tự động
  - [x] Tính toán thống kê (độ dài, số từ)
  - [x] Tạo 2 version: có/không dấu câu

### 🔄 Đang làm

- [ ] **Phân tích dữ liệu (Data Analysis)**
  - [ ] Thống kê mô tả
  - [ ] Visualize (biểu đồ, word cloud)
  - [ ] Phân tích theo ngôn ngữ và sentiment
  - [ ] Phân tích độ dài text

- [ ] **Gán nhãn tự động (Auto Labeling)**
  - [ ] Sử dụng VADER (Lexicon-based)
  - [ ] Sử dụng TextBlob
  - [ ] Sử dụng PyABSA (Aspect-based)
  - [ ] So sánh các phương pháp

### ⏳ Chưa làm

- [ ] **Xây dựng mô hình (Model Building)**
  - [ ] Chia train/test set (80/20)
  - [ ] Feature extraction (TF-IDF, Word2Vec)
  - [ ] Train mô hình Naive Bayes
  - [ ] Train mô hình SVM
  - [ ] Train mô hình BERT (nếu có thời gian)
  - [ ] Đánh giá mô hình (accuracy, precision, recall, F1)

- [ ] **So sánh và đánh giá**
  - [ ] So sánh các mô hình
  - [ ] Confusion matrix
  - [ ] ROC curve
  - [ ] Phân tích lỗi

- [ ] **Báo cáo (Report)**
  - [ ] Viết báo cáo đầy đủ
  - [ ] Tạo slide thuyết trình
  - [ ] Chuẩn bị demo

---

## 📊 Thống kê dữ liệu

| Metric | Value |
|--------|-------|
| Tổng số reviews | 240 |
| Số ngôn ngữ | 4 (en, vi, fr, es) |
| Positive | 96 (40%) |
| Negative | 96 (40%) |
| Neutral | 48 (20%) |
| Độ dài trung bình | 41.5 ký tự |
| Số từ trung bình | 7.2 từ |

---

## 🚀 Cài đặt và Sử dụng

### 1. Clone repository

```bash
git clone https://github.com/0785420667nguyen-art/Data_mining.git
cd Data_mining
```

### 2. Cài đặt thư viện

```bash
pip install -r requirements.txt
```

### 3. Chạy tiền xử lý dữ liệu

```bash
python run_preprocessing.py
```

---

## 📁 Cấu trúc thư mục

```
.
├── data/
│   ├── raw/
│   │   └── all_reviews_merged.csv          # Dataset gốc (240 reviews)
│   └── processed/
│       └── reviews_preprocessed.csv        # Dataset đã xử lý
│
├── preprocess_data.py                      # Script tiền xử lý
├── run_preprocessing.py                    # Script chạy pipeline
├── simple_scraper.py                       # Web scraper (backup)
├── requirements.txt                        # Thư viện cần thiết
└── README.md                               # File này
```

---

## 📖 Hướng dẫn chi tiết

# HƯỚNG DẪN ĐƠN GIẢN - KHÔNG CẦN API KEY

## 3 Cách lấy dữ liệu review phim (từ dễ đến khó)

### ⭐ CÁCH 1: Tạo dataset mẫu (NHANH NHẤT - 10 giây)

```bash
python download_dataset.py
```

Chọn option 1, sẽ tạo ngay file CSV với 20 reviews mẫu đa ngôn ngữ (Anh, Việt, Pháp, Tây Ban Nha).

**Ưu điểm:**
- Không cần API key
- Không cần internet
- Chạy ngay lập tức
- Đủ để test và làm bài tập

**Nhược điểm:**
- Dữ liệu ít (20 reviews)
- Dữ liệu mẫu, không phải thật

---

### ⭐⭐ CÁCH 2: Download từ Hugging Face (30 giây)

```bash
# Cài thêm thư viện
pip install datasets

# Chạy script
python download_dataset.py
```

Chọn option 2, sẽ tự động download 1000 reviews từ IMDB.

**Ưu điểm:**
- Không cần API key
- Dữ liệu thật từ IMDB
- Đã gán nhãn sẵn (positive/negative)
- Nhiều dữ liệu (có thể lấy đến 50,000 reviews)

**Nhược điểm:**
- Cần internet
- Chỉ có tiếng Anh
- Cần cài thêm thư viện

---

### ⭐⭐⭐ CÁCH 3: Web Scraping (2-3 phút)

```bash
# Cài thêm thư viện
pip install beautifulsoup4 requests

# Chạy script
python simple_scraper.py
```

Sẽ tự động scrape reviews từ IMDB (không cần API key).

**Ưu điểm:**
- Không cần API key
- Dữ liệu thật, mới nhất
- Có thể tùy chỉnh phim muốn scrape

**Nhược điểm:**
- Chậm hơn (có delay để tránh bị block)
- Có thể bị chặn nếu scrape quá nhiều
- Chỉ nên dùng cho học tập

---

### ⭐⭐⭐⭐ CÁCH 4: Download từ Kaggle (5 phút)

1. Tạo tài khoản Kaggle (miễn phí): https://www.kaggle.com/
2. Vào dataset: https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews
3. Click "Download" (file .zip)
4. Giải nén vào thư mục `data/raw/`

**Ưu điểm:**
- Dataset lớn (50,000 reviews)
- Chất lượng cao, đã được làm sạch
- Đã gán nhãn sẵn
- Nhiều dataset khác để chọn

**Nhược điểm:**
- Cần tạo tài khoản Kaggle
- Phải download thủ công
- File lớn (vài MB)

---

## So sánh nhanh

| Cách | Thời gian | Số reviews | Đa ngôn ngữ | Độ khó |
|------|-----------|------------|-------------|---------|
| 1. Dataset mẫu | 10s | 20 | ✓ | ⭐ |
| 2. Hugging Face | 30s | 1,000+ | ✗ | ⭐⭐ |
| 3. Web Scraping | 2-3 phút | 100+ | ✗ | ⭐⭐⭐ |
| 4. Kaggle | 5 phút | 50,000+ | ✗ | ⭐⭐⭐⭐ |
| 5. YouTube API | 10 phút | Không giới hạn | ✓ | ⭐⭐⭐⭐⭐ |

---

## Khuyến nghị cho bài tập giữa kỳ

**Nếu bạn muốn nhanh:**
→ Dùng CÁCH 1 (dataset mẫu) để test code
→ Sau đó dùng CÁCH 2 (Hugging Face) để có dữ liệu thật

**Nếu bạn muốn điểm cao:**
→ Dùng CÁCH 4 (Kaggle) để có dataset lớn
→ Hoặc kết hợp nhiều nguồn

**Nếu bạn muốn làm đa ngôn ngữ thật sự:**
→ Phải dùng YouTube API (cần API key)
→ Hoặc tự tạo dataset bằng cách dịch dữ liệu tiếng Anh

---

## Bước tiếp theo

Sau khi có dữ liệu:

1. Kiểm tra dữ liệu:
```bash
python -c "import pandas as pd; df = pd.read_csv('data/raw/multilingual_sample.csv'); print(df.head())"
```

2. Tiền xử lý dữ liệu (bước tiếp theo)
3. Gán nhãn sentiment
4. Huấn luyện mô hình

---

## Câu hỏi thường gặp

**Q: Tôi nên chọn cách nào?**
A: Bắt đầu với CÁCH 1 để test, sau đó dùng CÁCH 2 hoặc 4 cho dữ liệu thật.

**Q: Làm sao để có dữ liệu đa ngôn ngữ?**
A: Dùng CÁCH 1 (có sẵn 4 ngôn ngữ) hoặc dùng YouTube API.

**Q: Dataset mẫu có đủ để làm bài tập không?**
A: Đủ để demo và test code, nhưng nên có thêm dữ liệu thật để phân tích.

**Q: Tôi có thể tự tạo dữ liệu không?**
A: Có! Bạn có thể thêm reviews vào file `download_dataset.py` phần `sample_data`.

---

Chúc bạn thành công! 🎉
