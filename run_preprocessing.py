"""
Script tiền xử lý dữ liệu
Chạy: python run_preprocessing.py
"""
import preprocess_data

def main():
    print("\n" + "="*60)
    print("TIỀN XỬ LÝ DỮ LIỆU")
    print("="*60)
    
    # Tiền xử lý dữ liệu
    processed_df = preprocess_data.preprocess_dataset()
    
    print("\n" + "="*60)
    print("HOÀN THÀNH!")
    print("="*60)
    print("\nKết quả:")
    print(f"  - Dataset đã xử lý: data/processed/reviews_preprocessed.csv")
    print(f"  - Số lượng reviews: {len(processed_df)}")
    print("\nBước tiếp theo:")
    print("  - Phân tích dữ liệu")
    print("  - Gán nhãn sentiment tự động")
    print("  - Huấn luyện mô hình")

if __name__ == '__main__':
    main()
