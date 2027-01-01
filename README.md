# beampred-lab

Kiểm kê (census) chính xác bằng `Fraction` những gì abstract của
arXiv:2612.44505 — *Dynamic Multimodal Sensing-Aided Beam Prediction via
Deep Reinforcement Learning* (Hassam, Zakeri, Ma, Alkhateeb, Nguyen;
nộp 28/12/2026) — khóa được và không khóa được. Repo này **không chạy
hệ gốc** (DQN chọn khi nào cảm biến và dùng phương thức nào: chỉ vị
trí, đa phương thức camera/radar/GPS, hoặc tắt và tái dùng dữ liệu cũ;
hàng đợi ảo Lyapunov ép ngân sách cảm biến trung bình; mục tiêu tối đa
SNR trung bình). Nó chỉ làm số học trên hai headline của abstract:
giảm chi phí cảm biến 50% so với cảm biến đầy đủ liên tục, và Top-1
accuracy cao hơn chiến lược cảm biến ngẫu nhiên 6,7%.

## Abstract không in gì

Top-1 accuracy tuyệt đối của phương pháp, cảm biến đầy đủ liên tục hay
cảm biến ngẫu nhiên; 6,7% là điểm phần trăm hay tỉ lệ tương đối; chi
phí cảm biến tuyệt đối, đơn vị và cách tính chi phí; SNR trung bình
tuyệt đối (dù đó là mục tiêu tối ưu); dataset/mô phỏng; n người
dùng/quỹ đạo/khung thời gian và cách chia train/test; số beam ứng
viên; tần suất chọn từng phương thức; ngân sách cảm biến đặt ra; số
seed/phân tán/CI.

## Phát hiện chính (số minh họa được ghi rõ là minh họa)

- **6,7% hai cách đọc chênh nhau tới 10 lần.** Nếu là tương đối: trên
  base ngẫu nhiên 10/30/50/70% chỉ là +0,67/+2,01/+3,35/+4,69 điểm %.
  Nếu là điểm %: là +67,00/+22,33/+13,40/+9,57% tương đối. Cắt lỗi
  còn lại: đọc điểm % cắt 7,44–22,33% lỗi; đọc tương đối chỉ
  0,74–15,63%.
- **Khoảng cách tới cảm biến đầy đủ không bị chặn.** Headline so chi
  phí với đầy đủ nhưng so accuracy với ngẫu nhiên — hai đối thủ khác
  nhau. Ngẫu nhiên 50% × 1,067 = 53,35% vẫn khớp headline ngay cả khi
  đầy đủ đạt 90%; "giữ accuracy cao" là tính từ, không phải số.
  Accuracy/chi phí so với đầy đủ là 2,00x nếu giữ 100% accuracy,
  1,90x tại 95%, 1,50x tại 75%, và đúng 1,00x tại 50% — điểm hòa vốn
  nằm ngay trong vùng abstract không loại trừ.
- **Chi phí trung bình 50% không nói cách trộn.** Đa phương thức tốn
  1, còn lại tắt: 50% slot đa phương thức. Còn lại là chỉ-vị-trí tốn
  0,10/0,25/0,40 thì tỉ lệ đa phương thức là 44,44/33,33/16,67%.
  Tần suất chọn từng phương thức không được in, và đơn vị chi phí
  (năng lượng? mẫu? thời gian? xử lý?) cũng không.
- **Ngân sách trung bình không chặn đỉnh.** Hàng đợi Lyapunov ép
  trung bình: đỉnh chi phí 1x/2x/5x mức đầy đủ trong 50/25/10% thời
  gian, còn lại tắt, vẫn đạt trung bình 50%. Giới hạn đỉnh, độ trễ
  hàng đợi và vi phạm ngân sách theo cửa sổ ngắn đều trống.
- **Baseline ngẫu nhiên là baseline yếu.** Một baseline cùng ngân
  sách (ví dụ cảm biến định kỳ) chỉ cần hơn ngẫu nhiên 1,067x là hòa
  phương pháp; hơn 1,10x thì phương pháp thua −3,00% tương đối, hơn
  1,20x thua −11,08%. Không baseline cùng ngân sách nào được nêu.
- **n cần để tách khoảng phụ thuộc cách đọc.** McNemar z=1,96,
  discordant 20%: +6,7 điểm % cần n≈171 khung ghép cặp; +2,01 điểm %
  (đọc tương đối trên base 30%) cần n≈1.902 — hơn 11 lần. n, seed và
  CI đều trống, và khung thời gian liên tiếp tương quan nên n hiệu
  dụng còn nhỏ hơn số khung.
- **Số beam ứng viên trống** nên không neo được Top-1 vào mức đoán
  mù: 16/32/64/128 beam cho 6,25/3,12/1,56/0,78%. SNR — mục tiêu tối
  ưu thật — không có một con số nào: Top-1 cao hơn không tự nó khóa
  SNR trung bình, vì beam kề bên có thể gần như tốt hoặc rất tệ.

## Chạy

```bash
python3 -m unittest -v   # 12 test, thư viện chuẩn thuần
python3 benchmark.py     # 8 bảng
```

## English summary

Exact-arithmetic census of the abstract of arXiv:2612.44505 (dynamic
multimodal sensing for mmWave beam prediction via DQN + Lyapunov
virtual queue). The abstract reports sensing cost −50% vs continuous
full sensing and Top-1 accuracy 6.7% above random sensing, but prints
no absolute accuracy, cost unit, SNR, dataset, n, or CI. This lab
shows the 6.7% reading (relative vs percentage points) changes the
gain by up to 10x, the accuracy gap to full sensing is unbounded by
the headline, an average budget does not bound cost peaks, and a
same-budget baseline only 1.067x above random would tie the method.
