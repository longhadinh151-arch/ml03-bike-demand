"""Tải SeoulBikeData.csv từ UCI vào thư mục data/."""
import io
import urllib.request
import zipfile
from pathlib import Path

URL = "https://archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip"
DATA = Path(__file__).resolve().parents[1] / "data"


def main():
    DATA.mkdir(exist_ok=True)
    with urllib.request.urlopen(URL, timeout=60) as r:
        archive = zipfile.ZipFile(io.BytesIO(r.read()))
    (DATA / "SeoulBikeData.csv").write_bytes(archive.read("SeoulBikeData.csv"))
    print("Đã tải:", DATA / "SeoulBikeData.csv")


if __name__ == "__main__":
    main()
