# Task breakdown — từ detail design LAB-4 sang backlog

GitHub Project: https://github.com/users/ngahtt-1475/projects/1 · dữ liệu đầy đủ: [tools/backlog.json](tools/backlog.json)

## 1. Nguyên tắc chia task
**Độ hạt — chia tới đâu thì dừng**
- Issue lá (đơn vị được ước lượng và giao việc) phải **≤ 8 SWP (≤ 26 giờ ≈ 4 ngày, 1 người, 1 pull request)**. 13 SWP → bắt buộc tách.
- Dừng tách khi issue lá có **tiêu chí xong kiểm được** (test, màn hình chạy trên staging) và không còn phần nào làm song song được bởi người khác.

**Khi nào tách sub-issue**
1. Issue > 8 SWP; 2. có phần làm song song bởi người khác vai trò (BE/FE/QA); 3. **mỗi quy tắc nghiệp vụ có biến số riêng và bộ test riêng** (ví dụ 6 bước phân bổ, 7 quy tắc giờ lái) — không gộp thành 1 task "làm engine".

**Định nghĩa xong (DoD)** — ghi ở cuối mỗi issue: code + unit test pass trong CI · review bởi 1 người · cập nhật spec LAB-4 nếu đổi hành vi · chạy được trên staging. Issue làm rõ (#11 — Làm rõ yêu cầu (câu hỏi cho khách)) xong khi có câu trả lời bằng văn bản và đã cập nhật PREMISE.

**Cách dùng Epic → Issue → Sub-issue trên Project**
- **Epic** = 1 nhóm chức năng/màn hình trong LAB-4 (label `epic`). **Issue** = 1 story hoặc 1 việc trọn vẹn (label `story`). **Sub-issue** = task kỹ thuật (label `task`), gắn bằng tính năng sub-issue của GitHub.
- Ước lượng chỉ chấm ở **issue lá**; issue cha và epic có SWP/giờ = **tổng con** (để không đếm hai lần). Status của cha suy ra từ con.
- Field: `SWP (đã review)`, `Giờ ước lượng`, `Phụ trách (giả định)`, `Iteration`, `Loại`, `Epic`, `Ràng buộc đặc thù`. Label `★ giờ-lái-2024` để lọc riêng.

## 2. Spec → issue
| Spec (LAB-4) | Epic | Issue / sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| 01_architecture, ADR-001/002 | #1 | #13, #14, #15, #16 | Giám sát/log/BCP (NFR-OPS) — LAB-4 chỉ có ở mức kiến trúc, chưa có detail design vận hành |
| SCR-001, ADR-006, Role_Matrix | #1 | #18, #19, #20 | — |
| ADR-007, ADR-010, Common_Spec CS-15〜21, G08/G12/G13/G15/G16 | #1 | #22, #23, #24, #25, #26 | — |
| ADR-003, BR-TEMP-01, G09 | #2 | #27, #28 | Màn hình quản lý master SCR-101〜110 — chưa có sheet detail |
| SCR-202, BR-INB | #3 | #29, #30, #31, #32, #33 | SCR-201/203/204 (lịch nhập, kết quả kiểm, xin dải nhiệt tạm) — chưa có sheet detail |
| SCR-302, SCR-307_308, BR-LOT, G01 | #4 | #35, #36, #37, #38 | Kiểm kê SCR-303〜305 (P1) — chưa có sheet detail |
| SCR-003, BR-APPR, G06 | #4 | #40, #41, #42 | — |
| SCR-403 A/B, BR-ALLOC, ADR-005 | #5 | #44, #45, #46, #47, #48, #49, #50 | SCR-401/402 (danh sách, nhập CSV đơn) — chưa có sheet detail |
| SCR-404 | #5 | #51 | — |
| SCR-403 C/D, BR-SHIP | #6 | #52, #53 | Màn HT riêng SCR-502〜504 (PREMISE D-03) |
| SCR-602_603, BR-POD, ADR-008 | #7 | #54, #55, #57, #58, #59 | SCR-604/605 (tra cứu POD, khiếu nại) — chưa có sheet detail |
| SCR-701, SCR-702_703, BR-HOS, G03/G04 | #8 | #61, #62, #64, #65, #66, #67, #68, #69, #70, #71, #73, #74, #76, #77, #78 | SCR-704 予期し得ない事象 → issue làm rõ #90 |
| SCR-801〜803, BR-TEMP, G05 | #9 | #79, #80, #81, #82, #83 | SCR-804〜807 (biểu đồ, HACCP review) — chưa có sheet detail |
| NFR-PERF-01, G22, Role_Matrix | #10 | #84, #85, #86 | UAT và migration dữ liệu (FN13) — ngoài phạm vi detail design LAB-4 |
| Báo cáo / KPI / truy xuất / ERP (FN09, FN10, FN12) | — | — | LAB-4 chưa chi tiết hóa; sẽ break khi có detail design (không đoán task) |

## 3. Hạng mục chịu ràng buộc đặc thù của đề — giới hạn giờ lái xe tải 2024
Lý do chung: từ 4/2024, vi phạm 改善基準告示 có thể bị phạt; mỗi quy tắc dùng **khung thời gian khác nhau** (phút → ngày → 2 ngày → 2 tuần → tháng → năm) và **nguồn dữ liệu khác nhau** (tuyến kế hoạch vs giờ làm thực tế). Gộp vào 1 task "kiểm tra giờ lái" thì không ước lượng, không test và không theo dõi tiến độ được. Tổng epic: **82 SWP / 264 giờ = 24% toàn backlog**.

| Ràng buộc | Issue | SWP / giờ | Vì sao tách riêng |
|---|---|---|---|
| Tham số có version + đối chiếu văn bản luật | #61, #62 | 4 / 12 | Luật có thể đổi; tuyến đã publish phải giữ kết quả theo version cũ (US-15 AC2). Việc đối chiếu là việc của BrSE, không phải dev |
| 荷役・荷待ち không phải nghỉ | #64 | 2 / 6 | Phân loại đoạn là đầu vào của mọi quy tắc khác |
| Lái liên tục ≤4h, nghỉ ≥30' (đoạn ≥10'), ngắt <10' ≤2 lần liên tiếp | #65 | 5 / 16 | Khung phút; có quy tắc mới (S-02) |
| Ràng buộc ngày 13h / tối đa 15h / >14h ≤2 lần/tuần | #66 | 8 / 26 | Cần dữ liệu 7 ngày (S-01) |
| Nghỉ giữa ca 11h, không dưới 9h | #67 | 3 / 10 | Cần giờ kết thúc ca trước (work_records) |
| Lái trung bình 2 ngày ≤9h | #68 | 8 / 26 | Cách tính 2 cặp ngày (S-03) — dễ sai nhất |
| Lái trung bình 2 tuần ≤44h | #69 | 8 / 26 | Khung 2 tuần (A-03) |
| Tháng 284h / năm 3,300h (+ 310h/3,400h) | #70 | 8 / 26 | Đếm số tháng vượt, tháng liên tiếp (S-04) |
| Bộ test biên cho toàn bộ quy tắc | #71 | 5 / 16 | QA làm song song; mỗi quy tắc có ca đúng biên / vượt 1 phút |
| Giờ làm thực tế (tacho / nhập tay) | #73, #74 | 13 / 42 | Phụ thuộc trả lời của khách (#88) |
| Màn hình bảng tuyến, vi phạm, publish | #76, #77, #78 | 18 / 58 | Khóa publish khi vi phạm; version |
| 予期し得ない事象 (loại trừ khỏi giờ ràng buộc) | #90 | 2 / 6 | Chưa có detail design → issue làm rõ |

**Ảnh hưởng tới ước lượng:** so với LAB-1 (chức năng FN07 + F01-08), phần giờ lái tăng tỷ trọng vì thêm S-01〜S-04 và bộ test biên riêng; trong 4 issue PL sửa điểm có 2 issue thuộc epic này (estimate.md §2).

## 4. Chỗ hở / mâu thuẫn của spec LAB-4 phát hiện khi break
| Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|
| BR-HOS ràng buộc 1 ngày | Thiếu điều kiện vượt 14h tối đa 2 lần/tuần | Đã sửa thiết kế — PREMISE S-01 |
| BR-HOS lái liên tục | Thuật toán bỏ qua đoạn ngắt <10 phút | Đã sửa thiết kế — PREMISE S-02 |
| BR-HOS trung bình 2 ngày | Chỉ xét ngày trước → báo vi phạm sai | Đã sửa thiết kế — PREMISE S-03 |
| BR-HOS tháng/năm | Không có điều kiện số tháng vượt 284h | Đã sửa thiết kế — PREMISE S-04 |
| BR-HOS (toàn bộ) | Không nói các đặc lệ (chuyến dài, 2 người lái, phà, chia nghỉ) | Giả định — PREMISE A-01 |
| SCR-702 C-5 dời giờ | 'Không dời qua ngày' nhưng không nói có ca đêm hay không | Giả định — PREMISE A-02 |
| SCR-704 | Có trong Screen List nhưng không có detail design | Tạo issue làm rõ #90 |
| SCR-603 hàng đợi 8 giờ | Quá 8 giờ thì tài xế làm gì? | Tạo issue làm rõ #91 |
| BR-TEMP-01 ngưỡng | 常温/冷凍 là giả định từ LAB-4 | Tạo issue làm rõ #87; giả định PREMISE A-05 |
| IF-TACHO-01 | Không có định dạng dữ liệu | Tạo issue làm rõ #88; giả định PREMISE A-04 |
| SCR-202 / 602 / 803 | 3 màn hình lặp việc lưu file | Đã sửa thiết kế — PREMISE S-07 |
| Screen List LAB-1 (SCR-502〜504 HT) vs SCR-403 C/D | Hai nơi mô tả cùng chức năng khác thiết bị | Đã chốt — PREMISE D-03 |
| Role_Matrix (7 vai trò) vs RFP (8 vai trò) | Thiếu 2 vai trò | Để mở: đã có issue #19 nhưng tên/phạm vi 2 vai trò mới cần khách xác nhận ở Sprint 2 |
