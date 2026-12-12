# Estimate — SWP & giờ

**Báo cáo HTML của skill:** [reports/swp-report.html](reports/swp-report.html) (xem trực tiếp: https://htmlpreview.github.io/?https://github.com/ngahtt-1475/aidd-lab5-coldchain/blob/main/reports/swp-report.html) · skill: [skills/swp-scorer](skills/swp-scorer/SKILL.md)

## 1. Issue mẫu skill chọn để kiểm
Skill chọn mẫu theo 3 điều kiện: SWP ≥ 8 · thuộc ★ giờ lái 2024 · nghi chấm thấp (Scope hoặc Complexity = 1 nhưng tiêu đề có từ khóa rủi ro). Kết quả: **33 / 69 issue lá** vào mẫu; PL **sửa 4**, giữ 29 (lý do giữ ghi cho từng issue).

| Issue | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|
| #16 Chuyển RLS từ auth.uid() sang current_setting('app.user_id') | 2 × 3 → 8 | Giữ 8 | Đổi toàn bộ policy RLS + hàm app_uid(); rủi ro cao nhưng khối lượng đã rõ (75 policy). |
| #18 SSO OIDC + MFA với IdP khách, phiên & đăng xuất an toàn | 3 × 2 → 8 | Giữ 8 | IdP của khách hỗ trợ OIDC chuẩn (Q&A No.7); 8 SWP hợp lý. |
| #19 Nhiều vai trò/1 user: bảng user_roles, 8 vai trò, requireRol | 3 × 2 → 8 | Giữ 8 | Bảng mới + sửa requireRole() + RLS: đúng mức Scope 3 × Complexity 2. |
| #20 RLS ghi theo ma trận quyền từng bảng | 2 × 3 → 8 | Giữ 8 | Khối lượng tính theo ma trận Role_Matrix đã có; không cần tách thêm. |
| #22 Idempotency chung: cột request_id/client_uuid + UNIQUE | 2 × 3 → 8 | Giữ 8 | Đồng thời + unique index: Complexity 3 đúng. |
| #26 Component UI chung CS-15〜21 (loading, empty, chống gửi trùng | 2 × 1 → 2 | **Sửa → 3** | 7 trạng thái dùng cho cả 13 màn hình, cần Storybook + review UX; Complexity 1 là thấp. |
| #28 Áp dụng master SKU theo effective_from (không áp ngay khi du | 2 × 3 → 8 | Giữ 8 | Mọi chỗ đọc SKU phải chọn version theo ngày: xuyên module, giữ 8. |
| #29 API kiểm hàng INB-4 trong 1 transaction (kiểm hàng → lô → sự | 2 × 3 → 8 | Giữ 8 | Function DB nhiều bước + rollback; giữ 8. |
| #30 Quy tắc P0 + truy xuất gạo/bò (BR-INB-01〜05) | 1 × 2 → 2 | **Sửa → 3** | 5 nhóm quy tắc P0 + 2 luồng truy xuất (gạo/bò) + 3 message riêng — nhiều ca test hơn mức 2 SWP. |
| #31 Tự cách ly khi lệch nhiệt/dải nhiệt/bao bì + tạo alarm & cas | 2 × 3 → 8 | Giữ 8 | Tạo 3 loại bản ghi (lô cách ly, alarm, case) trong 1 nghiệp vụ; giữ 8. |
| #36 Đổi API đọc/ghi tồn & allocate/ship sang inventory_units | 2 × 3 → 8 | Giữ 8 | Ảnh hưởng allocate/ship; giữ 8, đã tách migration (#35) riêng. |
| #42 Thực thi hành động sau duyệt trong transaction (release/scra | 2 × 3 → 8 | Giữ 8 | 3 loại hành động sau duyệt, transaction + 409; giữ 8. |
| #48 allocate_line() nguyên tử + test đồng thời | 2 × 3 → 8 | Giữ 8 | Đã có bản prototype chạy được; 8 SWP gồm test đồng thời. |
| #53 Kiểm tra trước xuất + ship_order() (ORD-6) + UI phần D | 2 × 3 → 8 | Giữ 8 | ship_order() đã có ở prototype; phần mới là UI + alarm PRESHIP; giữ 8. |
| #57 Hàng đợi IndexedDB mã hóa, hạn 8 giờ, hiển thị thời gian còn | 2 × 3 → 8 | Giữ 8 | Mã hóa IndexedDB + TTL + UI thời gian còn lại; giữ 8. |
| #58 Đồng bộ lại idempotent (client_uuid) + xử lý xung đột | 2 × 3 → 8 | Giữ 8 | Xung đột khi đồng bộ là phần khó nhất ADR-008; giữ 8. |
| #61 ★ Bảng driver_rule_versions v1 (đủ tham số 2024) + seed | 1 × 2 → 2 | Giữ 2 | Chỉ thêm cột tham số + seed; 2 SWP đủ. |
| #62 ★ Đối chiếu tham số với văn bản 改善基準告示 2024, BrSE + khách xá | 1 × 2 → 2 | Giữ 2 | Việc đối chiếu văn bản, không code; 2 SWP (6h) khớp thời gian họp + biên bản. |
| #64 ★ Phân loại đoạn DRIVE / WORK(荷役・荷待ち) / BREAK — 荷役 không tín | 1 × 2 → 2 | Giữ 2 | Đã có ở prototype, chỉ tách hàm + test; giữ 2. |
| #65 ★ Lái liên tục ≤4h; nghỉ ≥30' gộp đoạn ≥10'; ngắt <10' không | 1 × 3 → 3 | **Sửa → 5** | Thêm quy tắc 'ngắt <10' không quá 2 lần liên tiếp' phát hiện khi break → nhiều biến hơn skill thấy trong tiêu đề cũ. |
| #66 ★ Ràng buộc ngày 13h (tối đa 15h) + vượt 14h tối đa 2 lần/tu | 2 × 3 → 8 | Giữ 8 | Cần dữ liệu 7 ngày + đếm số lần >14h/tuần; giữ 8. |
| #67 ★ Nghỉ giữa ca 11h cơ bản, không dưới 9h | 1 × 3 → 3 | Giữ 3 | Một khoảng cách giữa 2 ca; logic đơn nhưng phụ thuộc work_records; giữ 3. |
| #68 ★ Lái trung bình 2 ngày ≤9h (xét cả cặp trước và sau ngày đí | 2 × 3 → 8 | Giữ 8 | Phải xét cả 2 cặp ngày (trước/sau) — PL xác nhận 8 là đúng. |
| #69 ★ Lái trung bình 2 tuần ≤44h/tuần | 2 × 3 → 8 | Giữ 8 | Khung 2 tuần cố định + dữ liệu thực tế; giữ 8. |
| #70 ★ Ràng buộc tháng 284h / năm 3,300h (+ thỏa thuận 310h/3,400 | 2 × 3 → 8 | Giữ 8 | Cộng dồn tháng/năm + điều kiện 6 tháng / 3 tháng liên tiếp; giữ 8. |
| #71 ★ Bộ test biên giờ lái (fixture) cho toàn bộ quy tắc | 2 × 2 → 5 | Giữ 5 | ≥40 ca biên nhưng là dữ liệu bảng; giữ 5. |
| #73 ★ Bảng work_records + import dữ liệu digital tacho | 2 × 3 → 8 | Giữ 8 | Chưa có mẫu file tacho → rủi ro, nhưng điểm theo phạm vi đã biết; giữ 8 và theo dõi ở rủi ro. |
| #74 ★ Nhập/sửa giờ làm thủ công có lý do + audit | 2 × 2 → 5 | Giữ 5 | Form + audit; giữ 5. |
| #76 ★ SCR-701 bảng timeline tuyến + tô vùng vi phạm | 2 × 2 → 5 | **Sửa → 8** | Timeline vẽ đoạn + chồng vùng vi phạm + tooltip: phần UI phức tạp nhất dự án, không phải bảng thường. |
| #77 ★ SCR-702 chi tiết vi phạm + chèn nghỉ / dời giờ + kiểm tra  | 2 × 2 → 5 | Giữ 5 | Chèn nghỉ/dời giờ gọi lại engine có sẵn; giữ 5. |
| #78 ★ SCR-703 publish có version, khóa khi vi phạm, lý do khi pu | 2 × 2 → 5 | Giữ 5 | Logic publish đã có ở prototype; giữ 5. |
| #82 SCR-803 case sai lệch + cách ly lô bị ảnh hưởng + đóng case | 2 × 3 → 8 | Giữ 8 | Case + cách ly lô theo thiết bị; giữ 8. |
| #85 E2E kịch bản chính (nhập → phân bổ → xuất → POD; nhiệt độ; t | 3 × 2 → 8 | Giữ 8 | 3 luồng E2E; giữ 8. |

## 2. Cách quy ra giờ
- **Cách chọn:** quy ước đổi SWP → giờ theo bảng cố định, không ước trực tiếp từng issue.
- **Vì sao:** 69 issue lá do một người (PL + AI) ước; ước trực tiếp từng issue dễ thiên lệch theo cảm giác. Bảng cố định làm SWP và giờ luôn nhất quán, và khi PL không đồng ý thì sửa **SWP** (có lý do), không sửa giờ.
- **Quy tắc:** 1 SWP → 3h · 2 → 6h · 3 → 10h · 5 → 16h · 8 → 26h · 13 → không cho phép (phải tách). Giờ = code + unit test + review, **không tính lợi ích AI** (PREMISE A-07); không gồm thiết kế, kiểm thử tích hợp hệ thống, quản lý (giống cột 製造・単体 của LAB-1).
- **Áp dụng nhất quán:** giờ được tính bằng `skills/swp-scorer/score.py`, không nhập tay; issue cha/epic = tổng con; script `tools/setup_github.py` ghi đúng các số này lên field `Giờ ước lượng`.
- **Kiểm chứng với năng lực:** 1 người × 10 ngày × 6.5h = 65h/sprint (A-06). Sprint 1 chỉ hoàn thành 37 SWP = 117h ước lượng trong khi 6 người tham gia (năng lực ~355h) → dấu hiệu bảng đổi giờ lạc quan hoặc chi phí khởi động; theo dõi ở rủi ro R-05 (progress-report.md).

## 3. Tổng theo epic
| Epic | Số issue lá | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| #1 — Nền tảng, hạ tầng AWS Tokyo & bảo mật | 12 | 65 | 210 |  |
| #2 — Master & tham số có phiên bản | 2 | 13 | 42 |  |
| #3 — Kiểm hàng nhập (SCR-202) | 5 | 25 | 81 |  |
| #4 — Tồn kho, lô & phê duyệt 2 người (SCR-302/307/308/003) | 7 | 35 | 112 |  |
| #5 — Đơn hàng & phân bổ lô (SCR-403/404) | 8 | 30 | 96 |  |
| #6 — Picking & kiểm tra trước xuất (SCR-403 C/D = 502〜504) | 2 | 13 | 42 |  |
| #7 — Giao hàng, POD & PWA offline (SCR-601〜603) | 5 | 28 | 90 |  |
| #8 — ★ Lập tuyến & giới hạn giờ lái xe tải 2024 (SCR-701〜703) | 15 | 82 | 264 | ★ ràng buộc giờ lái 2024 |
| #9 — Nhiệt độ, alarm & case HACCP (SCR-801〜803) | 5 | 26 | 84 |  |
| #10 — Kiểm thử hệ thống, hiệu năng & phát hành | 3 | 18 | 58 |  |
| #11 — Làm rõ yêu cầu (câu hỏi cho khách) | 5 | 6 | 18 | issue làm rõ, không code |
| **Tổng** | 69 | **341** | **1097** |  |

## 4. So với estimate LAB-1
So sánh với cột **製造・単体 (làm + unit test)** của LAB-1 cho các chức năng tương ứng (người-ngày × 8h), vì giờ LAB-5 cũng chỉ gồm làm + unit test + review.

| Phần (epic / chức năng LAB-1) | LAB-1 (giờ) | LAB-5 (giờ) | Chênh | Vì sao |
|---|---|---|---|---|
| #1 — Nền tảng, hạ tầng AWS Tokyo & bảo mật<br>LAB-1: F11-01, F11-02, F11-03, F11-04 | 280 | 210 | -70 (75%) | LAB-1 tính hạ tầng ở WBS riêng (môi trường 40 người-ngày); LAB-5 mới break dựng môi trường + bảo mật, chưa có giám sát/BCP |
| #2 — Master & tham số có phiên bản<br>LAB-1: F01-07 | 80 | 42 | -38 (52%) | Chỉ phần version chính sách nhiệt độ + SKU theo ngày; màn hình master chưa có detail design |
| #3 — Kiểm hàng nhập (SCR-202)<br>LAB-1: F02-02, F02-04, F02-05, F02-07 | 280 | 81 | -199 (29%) | Tái dùng `inbound.ts` (D-01); SCR-201/203/204 chưa thành issue |
| #4 — Tồn kho, lô & phê duyệt 2 người (SCR-302/307/308/003)<br>LAB-1: F03-02, F03-04, F03-06, F11-05 | 384 | 112 | -272 (29%) | Kiểm kê (P1) và tìm kiếm tồn chưa thành issue; thêm inventory_units (G01) mà LAB-1 không tính riêng |
| #5 — Đơn hàng & phân bổ lô (SCR-403/404)<br>LAB-1: F04-02, F04-03, F04-04, F04-05, F04-06 | 504 | 96 | -408 (19%) | Engine phân bổ đã có ở prototype với test (D-01) → giảm mạnh; SCR-401/402/405 chưa thành issue |
| #6 — Picking & kiểm tra trước xuất (SCR-403 C/D = 502〜504)<br>LAB-1: F05-02, F05-03 | 272 | 42 | -230 (15%) | Màn HT 502〜504 chưa thành issue (D-03) |
| #7 — Giao hàng, POD & PWA offline (SCR-601〜603)<br>LAB-1: F06-01, F06-02, F06-03, F06-04 | 440 | 90 | -350 (20%) | Khiếu nại/trả hàng (SCR-605) và tra cứu POD chưa thành issue |
| #8 — ★ Lập tuyến & giới hạn giờ lái xe tải 2024 (SCR-701〜703)<br>LAB-1: F07-01, F07-02, F07-04, F07-07, F01-08 | 552 | 264 | -288 (48%) | Giảm ít nhất trong các epic nghiệp vụ (E3〜E9) dù có prototype: thêm S-01〜S-04, bộ test biên, nguồn giờ làm thực tế (D-02) |
| #9 — Nhiệt độ, alarm & case HACCP (SCR-801〜803)<br>LAB-1: F08-01, F08-02, F08-03, F08-04 | 496 | 84 | -412 (17%) | HACCP review, biểu đồ nhiệt độ (SCR-804〜807) chưa thành issue; tái dùng `temperature.ts` |
| **Tổng E1〜E9** | 3288 | 1021 | -2267 (31%) | Xem nhận xét dưới bảng |

**Nhận xét:**
1. LAB-5 thấp hơn LAB-1 chủ yếu vì **(a) chỉ break phần đã có detail design ở LAB-4** (13 sheet / 19 mã màn hình trên 65), các màn hình còn lại chưa thành issue (task-breakdown §2), và **(b) tái dùng rule engine + schema của prototype LAB-2** (PREMISE D-01).
2. Epic giờ lái 2024 có tỷ lệ LAB-5/LAB-1 **cao nhất trong các epic nghiệp vụ E3〜E9** (48% so với 15〜29%) — đúng với việc phát hiện thêm quy tắc (PREMISE S-01〜S-04).
3. Estimate LAB-1 **vẫn là con số cam kết** cho tới khi toàn bộ 65 màn hình được break; con số LAB-5 chỉ dùng để lập sprint. Sẽ đối chiếu lại sau khi break nốt phần còn lại.
4. Có khả năng bảng đổi giờ hơi lạc quan (đặc biệt 8 SWP = 26h cho việc có đồng thời/offline). Sprint 1 là dữ liệu đầu tiên để hiệu chỉnh — xem rủi ro R-05 ở progress-report.md.
