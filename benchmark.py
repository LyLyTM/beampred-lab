from fractions import Fraction as F
import beampred_lab as b
print("Bang 1: 6,7% la tuong doi hay diem %? (base = Top-1 cam bien ngau nhien, minh hoa)")
for base in [F(1,10),F(3,10),F(1,2),F(7,10)]:
    print(f"  base {float(base)*100:.0f}%: tuong doi -> +{float(b.pp_gain_if_relative(base)):.2f} diem %"
          f" | diem % -> +{float(b.relative_gain_if_pp(base))*100:.2f}% tuong doi")
print("Bang 2: cat loi con lai")
for base in [F(1,10),F(3,10),F(1,2),F(7,10)]:
    print(f"  base {float(base)*100:.0f}%: doc diem % cat {float(b.error_cut_pp_reading(base))*100:.2f}% loi"
          f" | doc tuong doi cat {float(b.error_cut_relative_reading(base))*100:.2f}%")
print("Bang 3: tron phuong thuc dat chi phi trung binh 50% (da phuong thuc=1)")
print(f"  con lai tat (0): {float(b.multimodal_share(F(1,2),F(0),False))*100:.1f}% slot da phuong thuc")
for pc in [F(1,10),F(1,4),F(2,5)]:
    print(f"  con lai chi vi tri (chi phi {float(pc)}): {float(b.multimodal_share(F(1,2),pc))*100:.2f}%")
print("Bang 4: so baseline cung ngan sach manh hon ngau nhien")
for f in [F(21,20),F(1067,1000),F(11,10),F(6,5)]:
    print(f"  baseline = {float(f)}x ngau nhien: phuong phap {float(b.vs_stronger_baseline(f))*100:+.2f}% tuong doi")
print("Bang 5: n ghep cap tach khoang (McNemar z=1,96)")
for d in [F(1,10),F(1,5),F(3,10)]:
    print(f"  discordant {float(d)*100:.0f}%: +6,7 diem % can n~{b.mcnemar_n(F(67,1000),d):.0f}"
          f" | +2,01 diem % (tuong doi tren base 30%) can n~{b.mcnemar_n(F(201,10000),d):.0f}")
print("Bang 6: accuracy/chi phi vs cam bien day du lien tuc (chi phi con 1/2)")
for r in [F(1),F(19,20),F(9,10),F(3,4),F(1,2)]:
    print(f"  giu {float(r)*100:.0f}% accuracy cua day du: hieu qua {float(b.acc_per_cost(r)):.2f}x")
print("Bang 7: ngan sach trung binh khong chan dinh")
for burst in [F(1),F(2),F(5)]:
    print(f"  dinh chi phi {burst}x day du, con lai 0: chi {float(b.burst_share(F(1,2),burst))*100:.0f}% thoi gian o dinh van dat trung binh 50%")
print("Bang 8: Top-1 ngau nhien theo so beam ung vien (abstract khong in so beam)")
for k in [16,32,64,128]:
    print(f"  {k} beam: doan mu {float(b.chance_top1(k))*100:.2f}%")
