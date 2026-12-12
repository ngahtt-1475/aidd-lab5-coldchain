# Cold-chain WMS — Backlog, ước lượng & tiến độ (LAB-5)

**Dự án:** Hệ thống quản lý chuỗi kho lạnh 3 dải nhiệt (tên mã CCS) · **Mã học viên:** ngahtt-1475 · **Đề:** Product B — chuỗi kho lạnh thực phẩm

> Toàn bộ nội dung do học viên tự viết; dữ liệu là giả lập, không có tên khách hàng thật, chi phí hay dữ liệu cá nhân.

## 1. Tổng quan
- Backlog được break từ **bộ specs LAB-4 nộp ngày 2026-12-12** (bản đã bổ sung Detail Design: 13 sheet màn hình, 214 item, 124 event, 55 test case).
- **PREMISE.md có thay đổi** so với LAB-4: sửa 4 quy tắc giờ lái 2024 phát hiện khi break task, thêm 7 giả định, chốt 5 hướng đi — xem [PREMISE.md](PREMISE.md).
- **11 epic**, 80 issue/sub-issue (trong đó 69 issue lá có ước lượng) · tổng **341 SWP / 1097 giờ**.
- Epic chịu ràng buộc đặc thù: #8 — ★ Lập tuyến & giới hạn giờ lái xe tải 2024 (SCR-701〜703) — tách thành 15 issue lá riêng.
- Sprint giả lập đã chạy: **Sprint 1 (2026-11-30 → 2026-12-11)** — xem [progress-report.md](progress-report.md).

## 2. Link
| | Link |
|---|---|
| Repo | https://github.com/ngahtt-1475/aidd-lab5-coldchain |
| GitHub Project | https://github.com/users/ngahtt-1475/projects/1 |
| Báo cáo HTML của skill chấm SWP | [reports/swp-report.html](reports/swp-report.html) · xem trực tiếp: https://htmlpreview.github.io/?https://github.com/ngahtt-1475/aidd-lab5-coldchain/blob/main/reports/swp-report.html |

Kiểm tra truy cập công khai: đã mở thử repo, Project và báo cáo HTML bằng **cửa sổ ẩn danh** (không đăng nhập) ngày 2026-12-12 — mở được.

## 3. Cấu trúc repo
| File / thư mục | Nội dung |
|---|---|
| README.md | File này: tổng quan, link, cấu trúc, ánh xạ spec → epic |
| PREMISE.md | Khác biệt so với LAB-4: spec thêm/bỏ/sửa, giả định bổ sung, hướng đã chốt |
| task-breakdown.md | Nguyên tắc chia task, spec → issue, hạng mục giờ lái 2024 tách riêng, chỗ hở của spec |
| estimate.md | Mẫu skill chọn để kiểm, cách quy ra giờ, tổng theo epic, so với LAB-1 |
| progress-report.md | Báo cáo tiến độ Sprint 1: trạng thái, burndown, rủi ro trễ |
| AI-report.md | Cách dùng AI: skill, prompt, review, vấn đề phát hiện |
| reports/ | `swp-report.html` (báo cáo của skill chấm SWP), `burndown-sprint1.png` |
| skills/swp-scorer/ | Skill tự viết: thang Scope × Complexity → SWP, bảng đổi giờ, chọn mẫu, xuất HTML |
| tools/ | `backlog.json` (toàn bộ issue + ước lượng) và `setup_github.py` (tạo issue, sub-issue, Project, field, giá trị) |

## 4. Spec (LAB-4) → Epic trên Project
| Spec (mã / file LAB-4, hoặc dòng PREMISE) | Epic trên Project | Ghi chú |
|---|---|---|
| 01_architecture; ADR-001/002/006/007/010; prototype-gap G02, G08, G10, G12, G13, G15, G16, G18, G19, G21 | #1 — Nền tảng, hạ tầng AWS Tokyo & bảo mật |  |
| ADR-003; BR-TEMP-01; G09 | #2 — Master & tham số có phiên bản | Ngưỡng 常温/冷凍 còn giả định (#87) |
| SCR-202; BR-INB; G17, G20 | #3 — Kiểm hàng nhập (SCR-202) |  |
| SCR-302, SCR-307_308, SCR-003; BR-LOT, BR-APPR; G01, G06 | #4 — Tồn kho, lô & phê duyệt 2 người (SCR-302/307/308/003) |  |
| SCR-403 A/B, SCR-404; BR-ALLOC; ADR-005 | #5 — Đơn hàng & phân bổ lô (SCR-403/404) | 日付逆転・1/3 ルール mỗi bước 1 sub-issue |
| SCR-403 C/D (= SCR-502〜504); BR-SHIP | #6 — Picking & kiểm tra trước xuất (SCR-403 C/D = 502〜504) | PREMISE D-03 |
| SCR-602_603; BR-POD; ADR-008; G07, G14 | #7 — Giao hàng, POD & PWA offline (SCR-601〜603) |  |
| SCR-701, SCR-702_703; BR-HOS; ADR-009; G03, G04; PREMISE S-01〜S-04 | #8 — ★ Lập tuyến & giới hạn giờ lái xe tải 2024 (SCR-701〜703) | ★ Giới hạn giờ lái xe tải 2024 (改善基準告示) — ràng buộc đặc thù Product B |
| SCR-801, SCR-802, SCR-803; BR-TEMP; ADR-011; G05 | #9 — Nhiệt độ, alarm & case HACCP (SCR-801〜803) |  |
| NFR-PERF-01; G22; Role_Matrix; 07_traceability | #10 — Kiểm thử hệ thống, hiệu năng & phát hành |  |
| PREMISE LAB-4 §4 (QA-L4-01, QA-L4-04); task-breakdown §4 | #11 — Làm rõ yêu cầu (câu hỏi cho khách) | Issue làm rõ với khách |
