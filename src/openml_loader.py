import os
import shutil
import tarfile
from pathlib import Path

import pandas as pd
import requests
from sklearn.datasets import fetch_openml


class MovieReviewLoader:
    def __init__(self, save_path="data/raw/data.csv"):
        self.save_path = save_path
        self.raw_dir = Path("data/raw")
        self.raw_dir.mkdir(parents=True, exist_ok=True)

    def save_dataframe(self, df: pd.DataFrame):
        df.to_csv(self.save_path, index=False, encoding="utf-8-sig")
        print(f"Đã lưu dữ liệu vào: {self.save_path}")
        print(f"Số lượng dòng: {len(df)}")
        print(f"Các cột: {list(df.columns)}")

    def load_from_stanford_imdb(
        self,
        url="https://ai.stanford.edu/~amaas/data/sentiment/aclImdb_v1.tar.gz",
        keep_label=True,
    ):
        """
        Tải IMDb Large Movie Review Dataset từ Stanford.
        Kết quả lưu thành data/raw/data.csv
        """
        archive_path = self.raw_dir / "aclImdb_v1.tar.gz"
        extract_dir = self.raw_dir / "aclImdb"

        print("Đang tải dataset IMDb từ Stanford...")

        with requests.get(url, stream=True, timeout=60) as response:
            response.raise_for_status()
            with open(archive_path, "wb") as file:
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        file.write(chunk)

        print("Tải xong file nén.")

        if extract_dir.exists():
            shutil.rmtree(extract_dir)

        print("Đang giải nén dataset...")
        with tarfile.open(archive_path, "r:gz") as tar:
            tar.extractall(path=self.raw_dir)

        rows = []

        for split in ["train", "test"]:
            for sentiment in ["pos", "neg"]:
                folder = extract_dir / split / sentiment
                if not folder.exists():
                    continue

                for txt_file in folder.glob("*.txt"):
                    try:
                        text = txt_file.read_text(encoding="utf-8", errors="ignore").strip()
                        row = {
                            "review": text,
                            "source": "stanford_imdb",
                            "split": split,
                        }
                        if keep_label:
                            row["sentiment"] = 1 if sentiment == "pos" else 0
                        rows.append(row)
                    except Exception:
                        continue

        df = pd.DataFrame(rows)
        self.save_dataframe(df)
        return df


    def load_from_openml_imdb_drama(self, data_id=273):
        """
        Tải dataset IMDB.drama từ OpenML để làm phương án dự phòng.
        Sau khi tải sẽ in tên cột để bro tự kiểm tra.
        """
        print(f"Đang tải dataset từ OpenML với data_id={data_id}...")
        dataset = fetch_openml(data_id=data_id, as_frame=True)
        df = dataset.frame

        print("Tải thành công từ OpenML.")
        print(f"Số dòng: {len(df)}")
        print("Danh sách cột:")
        for col in df.columns:
            print("-", col)

        temp_path = self.raw_dir / "openml_imdb_drama_raw.csv"
        df.to_csv(temp_path, index=False, encoding="utf-8-sig")
        print(f"Đã lưu bản gốc để kiểm tra tại: {temp_path}")

        return df


if __name__ == "__main__":
    loader = MovieReviewLoader()

    # 1) Stanford IMDb
    loader.load_from_stanford_imdb()

    # 2) OpenML backup (option)
    # loader.load_from_openml_imdb_drama(data_id=273)