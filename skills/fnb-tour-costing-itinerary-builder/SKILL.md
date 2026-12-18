---
name: fnb-tour-costing-itinerary-builder
description: >-
  Kích hoạt khi: Công ty lữ hành thiết kế sản phẩm tour ghép lẻ (SIC) hoặc báo giá tour thiết kế riêng cho khách đoàn doanh nghiệp (GIT / MICE). Xây dựng lịch trình tour du lịch khoa học, hợp lý về cung đường và thời gian, đồng thời lập bảng tính giá thành chi tiết (Tour Costing Sheet) tách bạch chi phí cố định (Fixed Cost) và biến đổi (Variable Cost) theo từng mốc số lượng khách (Pax). Đầu ra: Văn bản Lịch trình Tour chi tiết theo từng ngày (Sáng/Trưa/Tối) kèm thời lượng di chuyển và điểm nhấn trải nghiệm.
---

# Thiết kế lịch trình Tour và bảng tính giá thành đoàn du lịch (Tour Costing)

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Repository:** `vbc-official/fnb-tour-costing-itinerary-builder`

## 1. Khi nào kích hoạt
- Công ty lữ hành thiết kế sản phẩm tour ghép lẻ (SIC) hoặc báo giá tour thiết kế riêng cho khách đoàn doanh nghiệp (GIT / MICE).
- Cần tính giá bán tour theo nhiều mức quy mô đoàn (ví dụ: nhóm 10, 15, 20, 30, 40 khách) và chính sách miễn giảm (FOC - Free of Charge).
- Rà soát lại giá thành tour khi giá vé máy bay, giá phòng khách sạn hoặc giá vé tham quan tăng vào mùa cao điểm.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Phương pháp tính giá thành dịch vụ lữ hành (Tour Costing Methodology): Fixed Cost Allocation & Per-Pax Variable Cost.
- Luật Du lịch 2017 (Điều 39 về Hợp đồng lữ hành bắt buộc phải ghi rõ giá cả, chương trình, tiêu chuẩn dịch vụ và bảo hiểm).
- Quy định về thuế GTGT đối với dịch vụ lữ hành (tính thuế GTGT trên giá bán trừ giá dịch vụ mua vào tại nước ngoài nếu là tour Outbound, hoặc thuế suất quy định với tour Nội địa).

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Tuyến điểm & thời lượng** | Điểm khởi hành, các điểm tham quan, số ngày số đêm (ví dụ 3N2Đ, 4N3Đ) và thời gian di chuyển thực tế. |
| **Tiêu chuẩn dịch vụ** | Hạng khách sạn (3/4/5 sao), loại xe vận chuyển (16/29/45 chỗ), định mức bữa ăn (số tiền/suất) và vé máy bay/tàu. |
| **Bảng giá nhà cung cấp (Land/Air)** | Báo giá Net từ khách sạn, nhà xe, nhà hàng, vé thắng cảnh, hướng dẫn viên (công tác phí + ngủ nghỉ) và bảo hiểm. |
| **Biên lợi nhuận & hoa hồng mục tiêu** | Tỷ lệ lợi nhuận gộp mong muốn (thường 12-20% tùy tour nội địa/quốc tế) và hoa hồng cho đại lý/sales (nếu có). |

## 4. Quy trình thực hiện từng bước
### Bước 1: Thiết kế lịch trình logic theo cung đường và nhịp độ trải nghiệm
  - Sắp xếp tuyến điểm theo vòng tròn hoặc một chiều hợp lý, tính toán chính xác thời gian di chuyển thực tế trên đường, giờ nhận/trả phòng khách sạn và giờ đóng cửa của điểm tham quan.
  - Cân bằng giữa điểm tham quan văn hóa/thiên nhiên, thời gian nghỉ ngơi, trải nghiệm ẩm thực địa phương và điểm dừng chân (không nhồi nhét quá 3-4 điểm nặng trong 1 ngày).

### Bước 2: Bóc tách chi phí cố định toàn đoàn (Shared/Fixed Costs)
  - Liệt kê toàn bộ chi phí không thay đổi theo từng đầu khách trong cùng một cỡ xe: Tiền thuê xe du lịch (gồm xăng dầu, cầu đường, bến bãi), Công tác phí Hướng dẫn viên, Tiền phòng/ăn của HDV & Tài xế (nếu không được FOC), Phí tổ chức/MC/Teambuilding (nếu có).
  - Chia tổng chi phí cố định cho từng mốc số lượng khách dự kiến (ví dụ: 10, 15, 20, 25, 35 khách) để ra Fixed Cost per Pax.

### Bước 3: Bóc tách chi phí biến đổi trên mỗi khách (Per-Pax Variable Costs)
  - Tính chi tiết cho 1 khách: Tiền phòng khách sạn (chia đôi nếu ở ghép 2 người/phòng + tính phụ thu phòng đơn Single Supplement), Các bữa ăn chính/phụ, Vé tham quan thắng cảnh, Nước uống/khăn lạnh/mũ du lịch, Bảo hiểm du lịch và Vé máy bay/tàu.
  - Kiểm tra chính sách miễn phí (FOC) của khách sạn/nhà hàng (ví dụ: đoàn từ 15 khách trở lên được miễn phí 01 phòng/suất cho HDV hoặc trưởng đoàn) để khấu trừ vào chi phí.

### Bước 4: Cộng biên lợi nhuận, thuế và thiết lập bảng giá theo bậc số lượng khách
  - Tính Tổng giá vốn/khách (Total Cost per Pax = Fixed Cost/Pax + Variable Cost/Pax) cho từng mốc đoàn.
  - Áp dụng công thức Markup hoặc Gross Margin để ra Giá bán niêm yết cho từng mốc đoàn, kèm giá trẻ em (theo độ tuổi/chiều cao quy định của hãng bay & điểm tham quan) và phụ thu phòng đơn.

### Bước 5: Kiểm tra điều khoản loại trừ, phụ thu và lập bảng dự phòng rủi ro
  - Ghi rõ danh mục 'Giá tour bao gồm' và 'Giá tour không bao gồm' (VAT, tiền tip HDV/tài xế, chi phí cá nhân, phụ thu lễ Tết) ngay dưới lịch trình.
  - Dự phòng biến động giá vé máy bay (chưa xuất vé ngay thì ghi rõ giá tour có thể thay đổi theo thời điểm xuất vé) và điều kiện hủy/hoãn tour.

## 5. Công thức & Quy tắc kiểm soát
- Giá thành 1 khách (Cost per Pax) = (Tổng chi phí cố định cả đoàn / Số khách trả tiền) + Tổng chi phí biến đổi của 1 khách.
- Giá bán tour (Selling Price) = Giá thành 1 khách / (1 - % Biên lợi nhuận mục tiêu - % Hoa hồng đại lý).
- Phụ thu phòng đơn (Single Supplement) = Giá 1 đêm phòng khách sạn / 2 x Số đêm (tức phần chi phí nửa phòng còn lại mà khách ở 1 mình phải trả thêm).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Quên tính chi phí ăn, ngủ của Hướng dẫn viên và Tài xế hoặc quên tính vé phà/cầu đường/bến bãi vào chi phí cố định.
- [!] Tính sai giá phòng khách sạn khi đoàn có số lượng khách lẻ (ví dụ 15 khách thì có 7 phòng đôi và 1 phòng lẻ hoặc phòng 3), dẫn đến hụt tiền phòng.
- [!] Báo giá tour trọn gói đã bao gồm vé máy bay theo giá ước lượng nhưng không ghi chú thời hạn giữ chỗ, đến khi khách chốt cọc thì giá vé bay đã tăng gấp đôi.

### Checklist đầu ra bắt buộc
- [ ] Văn bản Lịch trình Tour chi tiết theo từng ngày (Sáng/Trưa/Tối) kèm thời lượng di chuyển và điểm nhấn trải nghiệm.
- [ ] Bảng tính Tour Costing tự động theo các mốc Pax (10 - 15 - 20 - 30 - 40 khách) tách rõ Fixed Cost và Variable Cost.
- [ ] Bảng chính sách giá Trẻ em, Phụ thu phòng đơn, Phụ thu khách nước ngoài (nếu có) và Chính sách hoàn/hủy.
- [ ] Danh mục kiểm tra Dịch vụ Bao gồm & Không bao gồm chuẩn pháp lý Hợp đồng lữ hành.
