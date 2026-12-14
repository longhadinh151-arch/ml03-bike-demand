"""Chỉ số đánh giá dùng từ mốc 3."""
import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error


def regression_metrics(y_true, y_pred):
    return {
        "MAE": mean_absolute_error(y_true, y_pred),
        "RMSE": root_mean_squared_error(y_true, y_pred),
        "R2": r2_score(y_true, y_pred),
    }


def group_mae(df, y_pred):
    """MAE riêng cho giờ cao điểm, ban đêm (0-5h) và giờ mưa. df đã qua add_features."""
    err = np.abs(df["count"] - y_pred)
    masks = {
        "cao_diem": df["is_peak"] == 1,
        "ban_dem": df["hour"] <= 5,
        "mua": df["is_rain"] == 1,
    }
    return {name: err[m].mean() for name, m in masks.items()}


def mae_ci_by_day(df, y_pred, n_boot=1000, seed=42):
    """Khoảng tin cậy 95% của MAE, lấy mẫu lại theo NGÀY vì các giờ cùng ngày phụ thuộc nhau."""
    err = pd.Series(np.abs(df["count"].to_numpy() - np.asarray(y_pred)))
    daily = err.groupby(df["date"].to_numpy()).agg(["sum", "size"]).to_numpy()
    idx = np.random.default_rng(seed).integers(0, len(daily), (n_boot, len(daily)))
    boot = daily[idx, 0].sum(axis=1) / daily[idx, 1].sum(axis=1)
    return tuple(np.percentile(boot, [2.5, 97.5]))
