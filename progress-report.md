# Báo cáo tiến độ — Sprint 1 (giả lập)

**Iteration trên Project:** `Sprint 1` · **Thời gian giả lập:** 2026-11-30 (T2) → 2026-12-11 (T6), 10 ngày làm việc · **Ngày báo cáo:** 2026-12-11 · Project: https://github.com/users/ngahtt-1475/projects/1

> **Tóm tắt (gửi khách hàng):** Sprint 1 hoàn thành **37/81 SWP (46%)**. Nền tảng hạ tầng Tokyo, cơ chế chống gửi trùng và 4 bước của engine phân bổ đã xong. Phần kiểm tra giờ lái 2024 phát hiện **4 quy tắc còn thiếu trong thiết kế** và đã bổ sung (PREMISE S-01〜S-04). Việc nhập dữ liệu giờ làm thực tế đang **chờ quý công ty gửi mẫu file digital tacho** — đây là điểm cần hỗ trợ trước 2026-12-18.
>
> 【お客様向け要約】Sprint 1 の完了は 37/81 SWP です。基盤（東京リージョン）、二重登録防止、引当エンジン4ステップが完了しました。改善基準告示（2024年）の照合で設計上の不足4件を発見し、設計に反映済みです。デジタルタコグラフのデータ様式のご提供（12/18まで）をお願いいたします。

## 1. Trạng thái
| Trạng thái | Số issue | Tổng SWP | Tổng giờ | Ghi chú / issue |
|---|---|---|---|---|
| Done | 13 | 37 | 117 | Hoàn thành theo DoD<br>#13, #15, #22, #24, #26, #44, #45, #47, #61, #62, #64, #65, #89 |
| In Review | 3 | 13 | 42 | Code xong, đang chờ review/staging → chuyển sang Sprint 2<br>#14, #27, #46 |
| In Progress | 5 | 23 | 74 | Đang làm → chuyển sang Sprint 2<br>#18, #66, #71, #87, #88 |
| Blocked | 1 | 8 | 26 | Chờ khách gửi mẫu dữ liệu tacho (#88)<br>#73 |
| **Tổng Sprint 1** | 22 | 81 | 259 | Cam kết ban đầu 78 SWP, thêm 3 SWP trong sprint |

Toàn backlog: 69 issue lá / 341 SWP — đã xong 37 SWP (11%), còn **304 SWP**.

## 2. Burndown
![Burndown Sprint 1](reports/burndown-sprint1.png)

| Ngày (cuối ngày) | Phạm vi (SWP) | Kế hoạch còn lại | Đã xong (lũy kế) | Thực tế còn lại |
|---|---|---|---|---|
| Bắt đầu | 78 | 78.0 | 0 | 78 |
| 11-30 | 78 | 70.2 | 0 | 78 |
| 12-01 | 79 | 62.4 | 2 | 77 |
| 12-02 | 79 | 54.6 | 6 | 73 |
| 12-03 | 81 | 46.8 | 8 | 73 |
| 12-04 | 81 | 39.0 | 10 | 71 |
| 12-07 | 81 | 31.2 | 14 | 67 |
| 12-08 | 81 | 23.4 | 16 | 65 |
| 12-09 | 81 | 15.6 | 27 | 54 |
| 12-10 | 81 | 7.8 | 32 | 49 |
| 12-11 | 81 | 0.0 | 37 | 44 |

**Lệch kế hoạch ở đâu:**
- **Tuần 1 gần như phẳng (78 → 71):** các việc lớn (IaC, idempotency, SSO) đều 5〜8 SWP, chỉ tính khi xong hẳn; trong khi đó các việc 1〜2 SWP xong sớm. Bài học: sprint sau tách 8 SWP thành 2 × 3〜5 nếu được.
- **Phạm vi tăng +3 SWP:** ngày 12-01 thêm câu hỏi 労使協定 (#89); ngày 12-03 đối chiếu luật (#62) phát hiện quy tắc ngắt <10 phút → #65 nâng 3 → 5 SWP.
- **Bị chặn 8 SWP:** #73 (work_records từ tacho) không bắt đầu được vì chưa có mẫu file.
- **SSO #18 (8 SWP) chưa xong:** môi trường IdP thử nghiệm của khách được cấp muộn 3 ngày.
- **13 SWP ở trạng thái In Review:** code xong nhưng pipeline staging (#14) chưa ổn định → không deploy để nghiệm thu được. Đây là nút thắt chính cuối sprint.

## 3. Rủi ro trễ tiến độ
Velocity thực tế Sprint 1 = **37 SWP** (kế hoạch ~80). Nếu giữ velocity này, 304 SWP còn lại cần thêm ~9 sprint, trong khi kế hoạch chỉ còn 4 sprint (Sprint 2〜5) + 1 sprint dự phòng → nguy cơ trễ mốc **hoàn thành build lõi (cuối Sprint 6, 2027-02-26)**.

| ID | Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|---|
| R-01 | Khách chưa gửi mẫu dữ liệu digital tacho → không có giờ làm thực tế cho kiểm tra nghỉ giữa ca, 2 ngày, 2 tuần, tháng | #73, #88; kéo theo #67〜#70 | Hoàn thành engine giờ lái (cuối Sprint 3, 2027-01-15) | Hạn chót trả lời 12-18; nếu không có → dùng nhập tay #74 (PREMISE A-04), làm #74 ngay đầu Sprint 2 | PL gửi nhắc 12-14; BrSE họp với khách 12-16 |
| R-02 | Pipeline staging chưa ổn định → việc đã code không nghiệm thu được | #14; 13 SWP In Review | Sprint 2 review (2026-12-25) | Ưu tiên số 1 đầu Sprint 2, BE-2 làm toàn thời gian tới khi xong | BE-2, 12-14〜12-16 |
| R-03 | Sprint 2 kế hoạch 100 SWP + 44 SWP chuyển từ Sprint 1 vượt năng lực (velocity 37) | Toàn Sprint 2 | Sprint 2 review; mốc build lõi | Sprint 2 chỉ cam kết ~55 SWP: xong 44 SWP chuyển sang (ưu tiên 13 SWP In Review) + việc đường găng giờ lái #67, #68; phần còn lại dời sang Sprint 3〜6 và cập nhật Iteration trên Project | PL, sprint planning 12-14 |
| R-04 | Hiểu sai quy tắc giờ lái → công bố tuyến vi phạm luật | #66, #68, #70 | UAT (2027-03) | Bộ test biên #71 chạy trong CI; khách xác nhận bảng tham số v1 bằng văn bản | QA-1 tới 12-25; BrSE xin xác nhận 12-18 |
| R-05 | Bảng đổi giờ lạc quan (8 SWP = 26h); 2 việc 8 SWP chưa xong sau trọn 1 sprint | #18, #66 | Toàn bộ kế hoạch | Sau Sprint 2 hiệu chỉnh bảng đổi giờ theo thực tế 2 sprint; báo lại estimate cho khách | PL, 2026-12-25 |
| R-06 | Ngưỡng 常温/冷凍 chưa xác nhận | #87, #27 | Sprint 3 (kiểm hàng, nhiệt độ) | Thiết kế đổi bằng dữ liệu (không sửa code); nhắc khách cùng lúc với R-01 | BrSE, 12-16 |
