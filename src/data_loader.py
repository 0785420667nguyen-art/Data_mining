import pandas as pd


class DataLoader:
    def __init__(self, file_path):
        self.file_path = file_path

    def load_data(self):
        return pd.read_csv(self.file_path)

    def find_review_column(self, df):
        possible_columns = ["review", "text", "content", "comment"]

        for column in possible_columns:
            if column in df.columns:
                return column

        raise ValueError(
            f"Không tìm thấy cột review phù hợp. Các cột hiện có: {list(df.columns)}"
        )