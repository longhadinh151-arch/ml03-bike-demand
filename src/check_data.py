"""Kiểm tra nhanh dữ liệu và đối chiếu với số liệu trong đề cương."""
from pathlib import Path

import pandas as pd

CSV = Path(__file__).resolve().parents[1] / "data" / "SeoulBikeData.csv"


def main():
    df = pd.read_csv(CSV, encoding="latin1")
    date = pd.to_datetime(df["Date"], format="%d/%m/%Y")
    y = df["Rented Bike Count"]
    print("Kích thước (kỳ vọng 8760 x 14):", df.shape)
    print("Khoảng ngày:", date.min().date(), "->", date.max().date())
    print("Giá trị thiếu:", int(df.isna().sum().sum()))
    print("Dòng trùng:", int(df.duplicated().sum()))
    print("Giờ không hoạt động (kỳ vọng 295):", int((df["Functioning Day"] == "No").sum()))
    print(f"Mục tiêu: trung bình {y.mean():.1f}, lớn nhất {y.max()}")
    print("Số giờ test (ngày >= 24):", int((date.dt.day >= 24).sum()))
    print(df.dtypes)


if __name__ == "__main__":
    main()
