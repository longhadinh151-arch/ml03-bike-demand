"""Đọc dữ liệu, tạo đặc trưng và chia tập. Dùng chung cho các notebook từ mốc 2."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

CSV = Path(__file__).resolve().parents[1] / "data" / "SeoulBikeData.csv"
SEED = 42

# Tên ngắn, đặt theo đúng thứ tự cột của file gốc (tránh lỗi font ký tự °C)
COLUMNS = [
    "date", "count", "hour", "temp", "humidity", "wind", "visibility",
    "dew_point", "solar", "rain", "snow", "season", "holiday", "functioning",
]


def load_data(path=CSV):
    df = pd.read_csv(path, encoding="latin1")
    if df.shape[1] != len(COLUMNS):
        raise ValueError(f"File phải có {len(COLUMNS)} cột, đang có {df.shape[1]}")
    df.columns = COLUMNS
    df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y")
    return df.sort_values(["date", "hour"]).reset_index(drop=True)


def add_features(df):
    """Chỉ biến đổi theo từng dòng (không học từ dữ liệu) nên không gây rò rỉ."""
    out = df.copy()
    out["month"] = out["date"].dt.month
    out["dayofweek"] = out["date"].dt.dayofweek
    out["is_weekend"] = (out["dayofweek"] >= 5).astype(int)
    out["is_holiday"] = (out["holiday"] == "Holiday").astype(int)
    out["is_workday"] = ((out["is_weekend"] == 0) & (out["is_holiday"] == 0)).astype(int)
    out["hour_sin"] = np.sin(2 * np.pi * out["hour"] / 24)
    out["hour_cos"] = np.cos(2 * np.pi * out["hour"] / 24)
    out["is_peak"] = (out["is_workday"].eq(1) & out["hour"].isin([7, 8, 9, 17, 18, 19])).astype(int)
    out["is_rain"] = (out["rain"] > 0).astype(int)
    out["is_snow"] = (out["snow"] > 0).astype(int)
    return out


def split_data(df, kind="month_end"):
    """Trả về (train, test) của các giờ hệ thống có hoạt động.

    month_end : test là ngày >= 24 mỗi tháng (kết quả chính)
    last_2m   : train đến hết 9/2018, test 10-11/2018 (kiểm tra độ bền)
    random    : 20% giờ ngẫu nhiên (chỉ để đối chứng)
    """
    df = df[df["functioning"] == "Yes"]
    if kind == "month_end":
        is_test = df["date"].dt.day >= 24
    elif kind == "last_2m":
        is_test = df["date"] >= "2018-10-01"
    elif kind == "random":
        return train_test_split(df, test_size=0.2, random_state=SEED)
    else:
        raise ValueError(f"Không có cách chia: {kind}")
    return df[~is_test], df[is_test]


def linear_preprocessor():
    """Tiền xử lý cho mô hình tuyến tính. Đặt trong Pipeline để chỉ fit trên train."""
    numeric = ["temp", "humidity", "wind", "visibility", "solar", "rain", "snow"]
    binary = ["is_workday", "is_weekend", "is_holiday", "is_peak", "is_rain", "is_snow"]
    return ColumnTransformer([
        ("num", StandardScaler(), numeric),
        ("cat", OneHotEncoder(handle_unknown="ignore"), ["hour", "season"]),
        ("bin", "passthrough", binary),
    ])
