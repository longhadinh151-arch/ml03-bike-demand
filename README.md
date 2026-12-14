# ML03 - Dự báo nhu cầu thuê xe đạp công cộng theo giờ

Hồi quy số lượt thuê xe mỗi giờ từ thời tiết và lịch (học phần Học máy).

## Cài đặt (Python 3.10+)

    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt

## Tải và kiểm tra dữ liệu

    python src/download_data.py
    python src/check_data.py

Nguồn: Seoul Bike Sharing Demand, UCI ID 560, CC BY 4.0, DOI 10.24432/C5F62R.
Nếu script lỗi, tải file zip tại https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand
và giải nén SeoulBikeData.csv vào thư mục data/.

## Mốc 2: EDA

    jupyter notebook notebooks/01_eda.ipynb

Hàm đọc dữ liệu, đặc trưng và chia tập ở `src/preprocessing.py`, chỉ số ở `src/evaluate.py`.

## Cấu trúc
data/ (không commit CSV), notebooks/, src/, models/, app/, reports/

## Thành viên
- Hà Đình Long - 2451067106
- Trần Quang Sang - 2451067117
