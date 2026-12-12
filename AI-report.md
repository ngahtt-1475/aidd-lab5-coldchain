# AI-report — Dùng AI trong LAB-5

## 1. Skill và prompt đã dùng cho từng việc

**Môi trường:** Claude (Opus 5.5) trong môi trường doanh nghiệp được phép dùng; chỉ đưa vào AI tài liệu do học viên tự viết (specs LAB-4, estimate LAB-1). Không có dữ liệu thật hay chi phí.

| Việc | Skill / công cụ | Prompt (tóm tắt, đã dùng thật) |
|---|---|---|
| Break task | Không dùng skill; AI đọc `specs/` LAB-4 (13 sheet Excel, business-rules, prototype-gap, traceability) | "Từ detail design LAB-4, tạo backlog Epic → Issue → Sub-issue. Mỗi issue lá ≤ 8 SWP, có spec tham chiếu (SCR/BR/ADR/G), tiêu chí xong kiểm được. **Mỗi quy tắc giờ lái 2024 là 1 sub-issue riêng**, không gộp. Chỗ nào spec không đủ để tách → tạo issue làm rõ, không đoán." |
| Đối chiếu luật giờ lái | Tìm kiếm web (văn bản của Bộ Y tế–Lao động và Bộ Giao thông Nhật) | "So bảng tham số BR-HOS của LAB-4 với văn bản 改善基準告示 (トラック, 2024). Liệt kê quy tắc thiếu/sai, chỉ dựa trên văn bản chính thức." → phát hiện PREMISE S-01〜S-04 |
| Chấm SWP | **`skills/swp-scorer`** (tự viết). Skill của tổ chức `sun-estimate` đã bật nhưng **không nạp được vào phiên làm bài**, nên phải tự viết skill tương đương theo đề (Scope × Complexity → SWP) | "Chấm Scope (1–3) và Complexity (1–3) cho từng issue lá theo thang trong SKILL.md, kèm lý do 1 dòng; không nhìn giờ khi chấm." → `score.py` tính SWP, chọn mẫu, xuất HTML |
| Quy ra giờ | Bảng đổi trong `score.py` | Không prompt: quy tắc cố định (estimate.md §2) để AI **không** tự ước giờ từng issue |
| Báo cáo tiến độ | Python (burndown), AI viết nhận xét | "Từ trạng thái cuối Sprint 1 và nhật ký ngày hoàn thành, viết báo cáo cho khách: trạng thái, burndown, rủi ro có issue/mốc/hành động/người/ngày. **Không làm đẹp số**: velocity thấp thì nói thẳng và dự báo theo velocity thực." |
| Ghi SWP/giờ lên Project | `tools/setup_github.py` (agent viết script, gh CLI chạy) | Vì phiên AI không có trình duyệt và không có quyền GitHub của học viên, AI viết script **idempotent** (chạy lại không tạo trùng) dùng gh CLI + GraphQL: tạo label, issue, gắn sub-issue, tạo Project public, field `SWP (đã review)`, `Giờ ước lượng`, `Phụ trách (giả định)`, `Iteration`, rồi ghi giá trị cho từng issue. Học viên chạy script trong GitHub Codespaces bằng tài khoản của mình. |

Nguồn dữ liệu duy nhất là `tools/backlog.json` (sinh từ 1 file Python): issue trên GitHub, báo cáo HTML, 6 file Markdown và burndown đều sinh ra từ đó, nên số issue, SWP và giờ ở mọi nơi khớp nhau.

## 2. Review output của AI

**Người review ở những bước:**
1. **Sau khi AI break task:** PL kiểm từng epic so với spec LAB-4 (task-breakdown §2) — có màn hình nào bị bỏ sót mà không ghi lý do không.
2. **Sau khi skill chấm SWP:** PL review **33 issue mẫu** do skill chọn, sửa 4 (estimate.md §1), ghi lý do giữ cho 29 issue còn lại — không chấp nhận "giữ" không có lý do.
3. **Trước khi viết báo cáo tiến độ:** PL đối chiếu số trong báo cáo với bảng trạng thái (tổng SWP từng trạng thái phải cộng ra đúng tổng sprint).
4. **Trước khi nộp:** mở repo, Project, báo cáo HTML bằng cửa sổ ẩn danh.

**Vấn đề phát hiện trong output của AI và cách xử lý:**

| # | Vấn đề | Phát hiện bằng | Xử lý |
|---|---|---|---|
| 1 | Bảng tham số giờ lái mà AI viết ở LAB-4 thiếu/sai 4 điểm; nếu break thẳng từ bảng đó thì backlog sẽ thiếu việc | Đối chiếu văn bản luật trước khi tách task giờ lái | Tách mỗi quy tắc 1 sub-issue; sửa thiết kế (PREMISE S-01〜S-04), trong đó cách tính trung bình 2 ngày của prototype LAB-2 **đang sai** |
| 2 | Kế hoạch Sprint 1 ban đầu dồn 105h cho BE-1 (năng lực 65h) | Cộng giờ theo người phụ trách | Thêm BE-3, chia lại; vẫn còn quá tải nhẹ → ghi thành nguyên nhân lệch ở burndown |
| 3 | Mô tả issue tham chiếu bằng key nội bộ (`#8.3.1`) thay vì số issue thật | Đọc lại body issue | Đổi sang số issue (#73); thêm kiểm tra trong script: số issue thực tế ≠ dự kiến thì cảnh báo |
| 4 | Báo cáo tiến độ bản nháp viết "cắt Sprint 2 xuống 60 SWP" trong khi riêng phần chuyển sang đã 44 SWP + đường găng | PL cộng lại số | Sửa thành ~55 SWP và nêu rõ thành phần |
| 5 | Nhận xét "epic giờ lái có tỷ lệ LAB-5/LAB-1 cao nhất" — sai, E1 cao hơn | Đọc bảng so sánh | Sửa thành "cao nhất trong các epic nghiệp vụ E3〜E9" |
| 6 | So với LAB-1, LAB-5 chỉ bằng 31% giờ → dễ hiểu nhầm là "rẻ hơn" | PL đặt câu hỏi khi review | Ghi rõ 2 nguyên nhân (phạm vi detail design, tái dùng prototype) và **giữ LAB-1 là con số cam kết** (estimate.md §4); thêm rủi ro R-05 về bảng đổi giờ lạc quan |
| 7 | Bảng rủi ro hiện nguyên đoạn mã `{N('8.2.8')}` thay vì số issue (lỗi khi sinh tài liệu) | Đọc lại file đã sinh | Sửa generator; rà toàn bộ file tìm `{` còn sót |
| 8 | Dòng "đã mở bằng cửa sổ ẩn danh" không được tự điền vì AI không mở được | Quy tắc: không ghi việc chưa làm | Để trống ngày, học viên tự kiểm rồi điền |

## 3. Điểm đặc biệt trong cách dùng AI

**Hiệu quả**
- **Một nguồn dữ liệu, nhiều đầu ra** (backlog.json → issue, Project, HTML, Markdown, biểu đồ): sửa 1 điểm SWP thì mọi tài liệu và field trên Project cập nhật theo, không lệch số.
- **AI chấm, người chọn mẫu theo quy tắc:** skill tự chọn mẫu theo rủi ro (SWP lớn, ràng buộc đặc thù, nghi chấm thấp) nên PL review 33 issue có trọng tâm thay vì đọc cả 69.
- **Bắt AI đối chiếu văn bản gốc** trước khi break phần pháp lý: tìm ra lỗi mà cả LAB-4 lẫn prototype đều mắc.

**Chưa tốt — cần cải thiện khi làm thật**
- Không dùng được skill `sun-estimate` của tổ chức (dữ liệu lịch sử theo discipline) → bảng đổi giờ là quy ước tự đặt, chưa có dữ liệu thực tế; dấu hiệu lạc quan (R-05). Khi làm thật: chạy `sun-estimate` song song và so sánh.
- Sprint 1 là **giả lập**: ngày hoàn thành do PL đặt, không phải log thật. Khi làm thật nên lấy burndown từ GitHub Insights.
- Phiên AI không có quyền GitHub → học viên phải tự chạy script; nếu GitHub đổi API (Iteration, sub-issue) script có thể cần làm tay 1 bước (đã có hướng dẫn trong script).
- Chưa có ý tưởng tốt để AI ước lượng phần **chưa có detail design** (46 màn hình) mà không đoán — hiện để ngoài backlog và giữ estimate LAB-1.
