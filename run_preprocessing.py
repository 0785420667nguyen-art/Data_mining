from src.preprocessing import preprocess_dataset

def main():
    print("\n" + "=" * 60)
    print("CHẠY BƯỚC TIỀN XỬ LÝ DỮ LIỆU")
    print("=" * 60)

    processed_df = preprocess_dataset(
        input_file="data/raw/data.csv",
        output_file="data/processed/reviews_preprocessed.csv"
    )

    print("\n" + "=" * 60)
    print("HOÀN THÀNH")
    print("=" * 60)
    print(f"Số lượng review sau xử lý: {len(processed_df)}")
    print("File đã lưu: data/processed/reviews_preprocessed.csv")


if __name__ == "__main__":
    main()