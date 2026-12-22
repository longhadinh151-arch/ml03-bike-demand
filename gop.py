"""Nối phần của Sang (mục 8-10) vào cuối notebook của Long. Chạy một lần."""
import nbformat

target = "notebooks/01_eda.ipynb"
nb = nbformat.read(target, as_version=4)
if any("## 8. Cách chia" in c.source for c in nb.cells):
    raise SystemExit("Notebook đã có mục 8, không nối thêm.")
nb.cells += nbformat.read("phan_sang.ipynb", as_version=4).cells
nbformat.validate(nb)
nbformat.write(nb, target)
print("Đã nối mục 8-10 vào", target)
