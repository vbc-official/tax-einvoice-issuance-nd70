---
name: tax-einvoice-issuance-nd70
description: >-
  Kích hoạt khi: Thiết lập quy trình xuất HĐĐT bán hàng hóa, cung cấp dịch vụ, xây dựng, bất động sản hoặc xuất khẩu từ 01/06/2025. Kiểm soát đúng thời điểm lập hóa đơn điện tử (HĐĐT), nội dung bắt buộc trên hóa đơn, hóa đơn khởi tạo từ máy tính tiền và xuất hóa đơn xuất khẩu theo Nghị định 70/2025/NĐ-CP (sửa đổi NĐ 123/2020). Đầu ra: Ma trận quy định thời điểm xuất HĐĐT cho từng luồng doanh thu của doanh nghiệp.
---

# Kiểm soát thời điểm lập Hóa đơn điện tử chuẩn Nghị định 70/2025/NĐ-CP

> **Nhóm chuyên môn:** Thuế & Kế toán Doanh nghiệp 2026 | **Repository:** `vbc-official/tax-einvoice-issuance-nd70`

## 1. Khi nào kích hoạt
- Thiết lập quy trình xuất HĐĐT bán hàng hóa, cung cấp dịch vụ, xây dựng, bất động sản hoặc xuất khẩu từ 01/06/2025.
- Kiểm tra đối tượng bắt buộc sử dụng HĐĐT khởi tạo từ máy tính tiền kết nối chuyển dữ liệu với cơ quan thuế.
- Rà soát rủi ro xuất hóa đơn sai thời điểm (xuất chậm hoặc xuất gộp cuối tháng sai quy định).

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Nghị định 70/2025/NĐ-CP (có hiệu lực từ 01/06/2025) sửa đổi, bổ sung một số điều của Nghị định 123/2020/NĐ-CP về hóa đơn, chứng từ.
- Thông tư 32/2025/TT-BTC hướng dẫn thực hiện một số điều của Luật Quản lý thuế và Nghị định về hóa đơn, chứng từ.
- Nghị định 125/2020/NĐ-CP (và quy định sửa đổi) về xử phạt vi phạm hành chính do lập hóa đơn sai thời điểm.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Loại hình giao dịch** | Bán hàng hóa thông thường, cung cấp dịch vụ, xây dựng lắp đặt, chuyển nhượng BĐS, xuất khẩu hay bán lẻ. |
| **Chứng từ giao nhận / nghiệm thu** | Phiếu xuất kho, biên bản bàn giao, biên bản nghiệm thu hoàn thành khối lượng, tờ khai hải quan. |
| **Lịch thu tiền tạm ứng** | Ngày nhận tiền đặt cọc hoặc thu tiền trước khi cung cấp dịch vụ (đối với dịch vụ phải lập HĐ khi thu tiền). |
| **Hệ thống phần mềm HĐĐT** | Giải pháp HĐĐT đang dùng, có tích hợp máy tính tiền hay ký số theo lô hay không. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Xác định đúng thời điểm lập HĐĐT theo từng loại giao dịch
  - Bán hàng hóa: thời điểm chuyển giao quyền sở hữu hoặc quyền sử dụng hàng hóa, không phân biệt đã thu tiền hay chưa.
  - Cung cấp dịch vụ: thời điểm hoàn thành việc cung cấp dịch vụ hoặc thời điểm lập hóa đơn nếu thu tiền trước/trong khi cung cấp dịch vụ (trừ tiền đặt cọc đảm bảo thực hiện hợp đồng không phải lập HĐ).

### Bước 2: Áp dụng quy định mới cho hàng xuất khẩu và giao dịch đặc thù
  - Hàng hóa xuất khẩu: xác định thời điểm lập HĐĐT thương mại điện tử theo quy định mới tại NĐ 70/2025/NĐ-CP (không chậm hơn ngày làm việc tiếp theo kể từ ngày hàng hóa được thông quan).
  - Xây dựng, lắp đặt: thời điểm nghiệm thu, bàn giao công trình, hạng mục công trình hoặc khối lượng xây dựng hoàn thành.

### Bước 3: Kiểm tra điều kiện áp dụng HĐĐT khởi tạo từ máy tính tiền
  - Xác định doanh nghiệp hoặc hộ kinh doanh có thuộc nhóm bán lẻ, ăn uống, khách sạn, vận tải hành khách, giải trí bắt buộc dùng máy tính tiền kết nối cơ quan thuế hay không.
  - Đảm bảo hóa đơn máy tính tiền có mã của cơ quan thuế theo dải ký tự quy định và chuyển dữ liệu đúng hạn trong ngày.

### Bước 4: Kiểm tra quy tắc ký số và ngày lập hóa đơn
  - Kiểm soát chênh lệch giữa ngày lập và ngày ký số: thời điểm khai thuế là ngày lập hóa đơn (hoặc xử lý theo quy tắc ngày ký nếu phát sinh lệch ngày).
  - Không xuất gộp hóa đơn cuối tháng cho các giao dịch bán lẻ thông thường nếu không thuộc trường hợp đặc thù được phép xuất bảng kê.

### Bước 5: Rà soát thông tin người mua và mã số định danh
  - Cập nhật mã số thuế/số định danh cá nhân (CCCD) của người mua khi người mua yêu cầu hoặc theo quy định mới của NĐ 70/2025/NĐ-CP.
  - Lưu trữ đồng bộ XML, PDF và chứng từ giao nhận đi kèm để chứng minh đúng thời điểm chuyển giao.

## 5. Công thức & Quy tắc kiểm soát
- HĐĐT bán hàng hóa: lập tại thời điểm chuyển giao quyền sở hữu/sử dụng (căn cứ Phiếu xuất kho/Biên bản giao hàng).
- HĐĐT cung cấp dịch vụ: lập tại thời điểm hoàn thành dịch vụ hoặc thời điểm thu tiền (nếu thu tiền trước/trong khi cung cấp).
- HĐĐT xuất khẩu theo NĐ 70/2025/NĐ-CP: lập chậm nhất không quá ngày làm việc tiếp theo kể từ ngày thông quan.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Dồn toàn bộ phiếu giao hàng trong tháng để xuất một hóa đơn tổng vào ngày cuối tháng dẫn đến phạt hành vi lập hóa đơn không đúng thời điểm.
- [!] Thu tiền trước của hợp đồng dịch vụ nhưng đợi nghiệm thu cuối kỳ mới xuất hóa đơn.
- [!] Xuất hóa đơn nhưng quên ký số ngay trong ngày, làm lệch ngày lập và ngày ký số sang kỳ kê khai khác.

### Checklist đầu ra bắt buộc
- [ ] Ma trận quy định thời điểm xuất HĐĐT cho từng luồng doanh thu của doanh nghiệp.
- [ ] Checklist kiểm tra nội dung bắt buộc trên HĐĐT chuẩn Nghị định 70/2025/NĐ-CP.
- [ ] Quy trình xử lý đối với khoản tiền đặt cọc vs tiền trả trước dịch vụ.
- [ ] Báo cáo kiểm soát độ trễ giữa ngày giao hàng/nghiệm thu và ngày lập HĐĐT.
