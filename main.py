import os
import pandas as pd
from sklearn.model_selection import train_test_split

from src.data_loader import DataLoader
from src.labeling import SentimentLabeler
from src.model import SentimentModel
from src.evaluate import Evaluator


def main():
    os.makedirs("outputs/models", exist_ok=True)
    os.makedirs("outputs/results", exist_ok=True)

    print("=" * 60)
    print("SENTIMENT ANALYSIS PROJECT")
    print("=" * 60)

    input_file = "data/processed/reviews_preprocessed.csv"

    print("\n[1] Đọc dữ liệu đã tiền xử lý...")
    loader = DataLoader(input_file)
    df = loader.load_data()
    print(f"Số lượng dòng: {len(df)}")

    if "text_no_punct" not in df.columns:
        raise ValueError("Không tìm thấy cột 'text_no_punct' trong file đã tiền xử lý.")

    # Dùng version không dấu câu để train model
    print("\n[2] Gán nhãn dữ liệu...")
    labeler = SentimentLabeler()
    df["label"] = df["text_no_punct"].fillna("").apply(labeler.label)

    before_filter = len(df)
    df = df[df["label"] != -1].copy()
    removed_rows = before_filter - len(df)

    print(f"Đã loại {removed_rows} dòng không gán được nhãn")
    print(f"Còn lại {len(df)} dòng để huấn luyện")

    if len(df) < 10:
        print("Dữ liệu còn quá ít, chưa đủ để train/test ổn định.")
        return

    # Lưu lại file có nhãn
    df.to_csv("data/processed/labeled_data.csv", index=False, encoding="utf-8-sig")
    print("Đã lưu file có nhãn: data/processed/labeled_data.csv")

    print("\n[3] Chia train/test...")
    X_train, X_test, y_train, y_test = train_test_split(
        df["text_no_punct"],
        df["label"],
        test_size=0.2,
        random_state=42,
        stratify=df["label"]
    )

    print(f"Train size: {len(X_train)}")
    print(f"Test size : {len(X_test)}")

    print("\n[4] Huấn luyện mô hình...")
    model = SentimentModel()
    model.train(X_train, y_train)

    print("\n[5] Dự đoán trên tập test...")
    y_pred = model.predict(X_test)

    print("\n[6] Đánh giá mô hình...")
    evaluator = Evaluator()
    accuracy, report, matrix = evaluator.evaluate(y_test, y_pred)

    print(f"Accuracy: {accuracy:.4f}")
    print("\nClassification Report:")
    print(report)
    print("Confusion Matrix:")
    print(matrix)

    model.save_model(
        "outputs/models/sentiment_model.pkl",
        "outputs/models/tfidf_vectorizer.pkl"
    )

    evaluator.save_results(
        accuracy,
        report,
        matrix,
        "outputs/results/evaluation.txt"
    )

    print("\nĐã lưu model và kết quả đánh giá.")
    print("Hoàn thành project.")


if __name__ == "__main__":
    main()