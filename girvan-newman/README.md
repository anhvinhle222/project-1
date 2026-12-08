# Girvan-Newman Algorithm

Phát hiện cộng đồng bằng thuật toán Girvan-Newman, chọn phân hoạch tốt nhất theo **modularity Q**, và đánh giá với nhãn thật bằng **NMI** và **ARI**. Kết quả được đối chiếu với `networkx`.

- **Dữ liệu:** `polbooks.gml` (105 đỉnh, 441 cạnh). Nhãn thật gồm 3 lớp: liberal (`l`), neutral (`n`), conservative (`c`).
## Cấu trúc

```
├── data/polbooks.gml   # dữ liệu
├── gn.py               # Girvan-Newman
├── metrics.py          # modularity, NMI, ARI
├── main.py             # chạy thuật toán, so sánh, in bảng kết quả
└── demo.ipynb          # Demo đồ thị, những đỉnh bị phân loại sai
```

## Cài đặt và chạy

```bash
python -m venv .venv
source .venv/bin/activate
pip install networkx matplotlib numpy pandas scikit-learn

python main.py
```

## Demo

Xem [`demo.ipynb`](demo.ipynb)

##  Girvan-Newman trên nhiều loại đồ thị đầu vào.

Xem [`experiemnts.ipynb`](experiments.ipynb)
