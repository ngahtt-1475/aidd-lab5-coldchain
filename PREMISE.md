# PREMISE — backlog LAB-5 khác bản LAB-4 đã nộp ở đâu

Bản gốc: bộ `specs/` LAB-4 nộp ngày 2026-12-12. Các thay đổi dưới đây phát hiện trong lúc break task và đối chiếu văn bản 改善基準告示 2024 (#62).

## 1. Spec thêm / bỏ / sửa so với LAB-4
| ID | Spec (mã / file) | Thêm/Bỏ/Sửa | Trước → sau | Vì sao (nguồn) | Issue bị ảnh hưởng |
|---|---|---|---|---|---|
| S-01 | 04_business-rules BR-HOS (ràng buộc 1 ngày); SCR-702_703 | Thêm | Chỉ có 13h/15h → thêm **vượt 14h tối đa 2 lần/tuần** (cảnh báo) | Đối chiếu văn bản ở #62: bảng tham số LAB-4 thiếu mục này | #61, #66 |
| S-02 | BR-HOS (lái liên tục) | Thêm | Nghỉ ≥30' gộp đoạn ≥10' → thêm **ngắt <10 phút không được 3 lần liên tiếp** | Như S-01; thuật toán LAB-4 bỏ qua đoạn <10' | #65 (PL nâng 3→5 SWP) |
| S-03 | BR-HOS (lái trung bình 2 ngày); `hos.ts` | Sửa | Ngày trước + ngày đích → xét **cả cặp (trước, đích) và (đích, sau)**; vi phạm chỉ khi cả hai > 9h | Đọc lại cách tính của văn bản khi tách sub-issue; cách LAB-4/prototype báo vi phạm sai | #68 |
| S-04 | BR-HOS (tháng/năm); G04 | Sửa | 284h/3,300h (310h/3,400h ghi chú) → thêm **≤6 tháng/năm vượt 284h và không quá 3 tháng liên tiếp**; v2 tham số 310h/3,400h từ 4/2027 | Văn bản + khách trả lời có 労使協定 (#89) | #61, #70 |
| S-05 | 03_database `driver_rule_versions` | Sửa | Cột theo bảng LAB-4 → thêm cột cho S-01, S-02, S-04 | Hệ quả của S-01〜S-04 | #61 |
| S-06 | SCR-704 予期し得ない事象 (chưa có sheet detail) | Bỏ (đợt này) | Có trong Screen List → không đưa vào backlog đợt này | LAB-4 chưa có detail design; quy tắc loại trừ giờ cần làm rõ | #90 |
| S-07 | SCR-202 C-6, SCR-602 C-2, SCR-803 B-4 (file) | Sửa | Mỗi màn hình tự lưu tên file → **1 dịch vụ lưu file chung (S3 + bảng files)** | Khi tách task thấy 3 màn hình lặp cùng việc (G08) | #25, #59 |

## 2. Giả định bổ sung
| ID | Giả định | Chỗ spec / RFP để ngỏ | Ảnh hưởng tới issue / estimate |
|---|---|---|---|
| A-01 | Chỉ giao hàng nội vùng, 1 tài xế/xe, không có chuyến dài qua đêm, không 2 người lái, không phà, không chia nhỏ thời gian nghỉ | BR-HOS (LAB-4) không nhắc tới các đặc lệ của 改善基準告示 | Không tạo issue cho đặc lệ (ước khoảng 5 issue / 80h). Nếu sai → thêm sub-issue dưới #63 |
| A-02 | Tuyến không vượt qua nửa đêm (bảng 05:00〜21:00) | SCR-701 trục giờ; SCR-702 sự kiện lỗi 'không dời qua ngày' | #76, #77 giữ 5〜8 SWP; nếu có ca đêm +1 sub-issue |
| A-03 | Khung 2 tuần cho lái trung bình 44h tính từ ngày bắt đầu vận hành | Văn bản cho phép chọn ngày khởi tính; spec chưa chốt | #69 |
| A-04 | Nếu digital tacho không xuất được dữ liệu, giờ làm thực tế nhập tay | QA-L4-04 chưa có trả lời | #74 là phương án dự phòng; #73 có thể bỏ (−26h) |
| A-05 | Ngưỡng 常温 5〜25℃ và 冷凍 −30〜−18℃ (v1) dùng tạm | QA-L4-01 chưa có trả lời | Chỉ đổi dữ liệu (#27); test biên #31 viết theo tham số |
| A-06 | Năng lực 6.5 giờ hiệu quả/người/ngày; sprint 2 tuần = 10 ngày | Không có trong spec | Dùng cho kế hoạch sprint và dự báo ở progress-report.md |
| A-07 | Giờ ước lượng là baseline **không dùng AI** (code + unit test + review) | Đề không quy định | So sánh được với LAB-1 (cũng là baseline không AI) |

## 3. Hướng đã chốt
| ID | Vấn đề | Các phương án ở LAB-4 | Phương án chốt | Vì sao |
|---|---|---|---|---|
| D-01 | Mức tái dùng code prototype LAB-2 | (a) viết lại toàn bộ; (b) dùng lại sau review | **(b)** cho `lib/rules/*` và schema; UI viết lại theo wireframe LAB-4 | Rule engine đã có 13 test pass và khách đã xem demo; giảm effort (estimate.md §5) |
| D-02 | Nguồn giờ làm thực tế cho kiểm tra giờ lái | work_records từ tacho (G03) — chưa nói phương án dự phòng | Tacho là nguồn chính, nhập tay có audit là dự phòng | Không để engine giờ lái phụ thuộc 1 câu hỏi chưa có trả lời |
| D-03 | Màn hình picking / kiểm tra trước xuất | LAB-1: màn HT riêng SCR-502〜504; LAB-4: gộp vào SCR-403 C/D | Giữ như LAB-4 (API dùng chung); màn HT riêng chưa thành issue | Chỉ LAB-4 có detail design; API giống nhau nên làm HT sau không phải sửa backend |
| D-04 | Phạm vi kiểm tra giờ lái | LAB-4: 4 quy tắc có code + 2 quy tắc to-be | Đủ 7 quy tắc cơ bản (gồm S-01〜S-04), không làm đặc lệ (A-01) | Đây là ràng buộc pháp lý, có phạt từ 4/2024 — không được bỏ sót |
| D-05 | Workflow trạng thái trên Project | Không có | Todo → In Progress → In Review → Done, thêm Blocked | Báo cáo tiến độ cần tách việc chờ review và việc bị chặn |
