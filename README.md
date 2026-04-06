````markdown
# 🎬 Sentiment Analysis - Movie Reviews

Đồ án Data Mining: Phân tích cảm xúc review phim

**Sinh viên thực hiện:** [Tên của bạn]  
**MSSV:** [MSSV của bạn]  
**Lớp:** [Lớp của bạn]

---

## 📋 CHECKLIST CÔNG VIỆC

### ✅ Giai đoạn giữa kỳ

- [x] **Khởi tạo dữ liệu**
  - [x] Xây dựng hướng thu thập dữ liệu review phim
  - [x] Hỗ trợ lấy dữ liệu từ web scraping
  - [x] Hỗ trợ lấy dữ liệu từ OpenML
  - [x] Lưu dữ liệu gốc vào thư mục `data/raw/`

- [x] **Chuẩn hoá dữ liệu**
  - [x] Xóa URL
  - [x] Xóa HTML tags
  - [x] Xóa emoji
  - [x] Chuẩn hóa ký tự lặp
  - [x] Xóa ký tự đặc biệt
  - [x] Chuẩn hóa khoảng trắng
  - [x] Tạo 2 phiên bản văn bản: có dấu câu / không dấu câu
  - [x] Phát hiện ngôn ngữ tự động
  - [x] Tính độ dài văn bản và số lượng từ

- [x] **Gán nhãn dữ liệu**
  - [x] Gán nhãn sentiment tự động bằng từ khóa
  - [x] Loại bỏ dữ liệu không gán được nhãn
  - [x] Lưu dữ liệu đã gán nhãn để tiếp tục thực nghiệm

### 🔄 Giai đoạn cuối kỳ

- [ ] **Thực nghiệm mô hình**
  - [ ] Chia train/test set
  - [ ] Vector hóa dữ liệu bằng TF-IDF
  - [ ] Huấn luyện mô hình phân loại
  - [ ] Đánh giá bằng Accuracy, Precision, Recall, F1-score

- [ ] **Phân tích sâu kết quả thực nghiệm**
  - [ ] So sánh kết quả giữa các cách tiền xử lý
  - [ ] Phân tích confusion matrix
  - [ ] Nhận xét ưu điểm và hạn chế của mô hình
  - [ ] Phân tích ảnh hưởng của dữ liệu và cách gán nhãn

- [ ] **Xây dựng ứng dụng**
  - [ ] Xây dựng giao diện demo đơn giản
  - [ ] Cho phép nhập review và dự đoán sentiment
  - [ ] Kết nối mô hình đã huấn luyện vào ứng dụng

---

## 📌 Mục tiêu của project

Dự án tập trung vào bài toán **phân tích cảm xúc (sentiment analysis)** trên dữ liệu review phim.

Theo yêu cầu của môn học, project được chia thành 2 giai đoạn:

- **Giữa kỳ:** khởi tạo dữ liệu, chuẩn hoá dữ liệu, gán nhãn dữ liệu
- **Cuối kỳ:** thực nghiệm mô hình, xây dựng ứng dụng, phân tích sâu kết quả thực nghiệm

---

## 🚀 Cài đặt và sử dụng

### 1. Cài đặt thư viện

```bash
pip install -r requirements.txt
```

### 2. Khởi tạo dữ liệu

Có thể lấy dữ liệu theo một trong hai cách:

#### Cách 1: Web scraping

```bash
python src/simple_scraper.py
```

#### Cách 2: OpenML

```bash
python src/openml_loader.py
```

#### Cách 3: Download raw data sẵn về máy

* Ví dụ: imdb dataset từ Kaggle
1. Tạo tài khoản Kaggle (miễn phí): https://www.kaggle.com/
2. Vào dataset: https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews
3. Click "Download" (file .zip)
4. Giải nén vào thư mục `data/raw/`

Sau bước này, dữ liệu sẽ được lưu tại:

```text
data/raw/data.csv
```

### 3. Chạy tiền xử lý dữ liệu

```bash
python run_preprocessing.py
```

Kết quả được lưu tại:

```text
data/processed/reviews_preprocessed.csv
```

### 4. Gán nhãn, huấn luyện và đánh giá

```bash
python main.py
```

Kết quả được lưu tại:

```text
data/processed/labeled_data.csv
outputs/models/
outputs/results/evaluation.txt
```

---

## 📁 Cấu trúc thư mục

```text
sentiment-analysis/
│
├── data/
│   ├── raw/                  # dữ liệu gốc
│   └── processed/            # dữ liệu sau tiền xử lý và gán nhãn
│
├── notebooks/                # notebook để thử nghiệm, phân tích
│
├── outputs/
│   ├── models/               # lưu mô hình đã train
│   └── results/              # lưu kết quả đánh giá
│
├── src/
│   ├── __init__.py
│   ├── data_loader.py        # đọc dữ liệu
│   ├── preprocessing.py      # tiền xử lý dữ liệu
│   ├── labeling.py           # gán nhãn dữ liệu
│   ├── model.py              # huấn luyện mô hình
│   ├── evaluate.py           # đánh giá mô hình
│   ├── simple_scraper.py     # lấy dữ liệu từ web
│   └── openml_loader.py      # lấy dữ liệu từ OpenML
│
├── main.py                   # pipeline chính
├── run_preprocessing.py      # chạy bước tiền xử lý
├── README.md
└── requirements.txt
```

---

## 🧹 Nội dung của bước tiền xử lý

Bước tiền xử lý dữ liệu bao gồm:

* xử lý giá trị rỗng
* làm sạch văn bản
* tạo cột `text_cleaned`
* tạo cột `text_no_punct`
* phát hiện ngôn ngữ tự động
* tính `text_length`
* tính `word_count`
* loại bỏ các review rỗng sau xử lý

Ngoài ra, chương trình còn hiển thị:

* thống kê số lượng review sau tiền xử lý
* phân bố ngôn ngữ phát hiện được
* thống kê độ dài văn bản
* ví dụ trước và sau khi làm sạch dữ liệu

---

## 🏷️ Nội dung của bước gán nhãn

Bước gán nhãn hiện tại sử dụng phương pháp **rule-based đơn giản** dựa trên tập từ khóa tích cực và tiêu cực.

Kết quả gán nhãn gồm:

* `1`: positive
* `0`: negative
* `-1`: không xác định

Các review không gán được nhãn sẽ được loại bỏ trước khi đưa vào bước huấn luyện mô hình.

---

## 📊 Kết quả đầu ra

Sau khi chạy toàn bộ pipeline, project tạo ra các file chính sau:

* `data/raw/data.csv`: dữ liệu gốc
* `data/processed/reviews_preprocessed.csv`: dữ liệu sau tiền xử lý
* `data/processed/labeled_data.csv`: dữ liệu sau gán nhãn
* `outputs/models/`: mô hình đã huấn luyện
* `outputs/results/evaluation.txt`: kết quả đánh giá mô hình

---

## 📝 Ghi chú

* `simple_scraper.py` phù hợp khi muốn tự khởi tạo dữ liệu từ web
* `openml_loader.py` phù hợp khi muốn sử dụng dataset công khai để mở rộng thực nghiệm
* `run_preprocessing.py` dùng cho bước chuẩn hoá dữ liệu
* `main.py` dùng cho bước gán nhãn, huấn luyện và đánh giá
* có thể mở rộng project ở giai đoạn cuối kỳ bằng cách thử nhiều mô hình khác nhau hoặc xây dựng ứng dụng demo
