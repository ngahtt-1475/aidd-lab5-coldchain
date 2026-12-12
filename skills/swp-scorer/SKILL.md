---
name: swp-scorer
description: Chấm Story Weight Point (SWP = Scope × Complexity) cho issue backlog, đổi ra giờ theo bảng quy ước, chọn mẫu để PL review và xuất báo cáo HTML. Dùng khi break task từ detail design hoặc khi cần chấm lại điểm sau thay đổi spec.
---

# swp-scorer — chấm SWP cho backlog

Skill do học viên tự viết cho LAB-5 (skill sun-estimate của tổ chức chưa nạp được trong phiên làm bài — xem AI-report.md).

## 1. Đầu vào
`tools/backlog.json`: mỗi issue lá (leaf) có tiêu đề, spec LAB-4 tham chiếu, mô tả/tiêu chí xong.

## 2. Thang chấm (AI chấm từng issue lá, phải ghi lý do 1 dòng)

| Điểm | Scope — khối lượng phải chạm vào | Complexity — độ khó logic |
|---|---|---|
| 1 | 1 hàm / 1 thành phần UI / ≤ 5 trường / 1 bảng không đổi cấu trúc | CRUD, hiển thị, không rẽ nhánh nghiệp vụ |
| 2 | 1 màn hình **hoặc** 1 API có nhiều nhánh **hoặc** 1 migration + backfill | Có rẽ nhánh / validation / máy trạng thái, quy tắc đã chốt rõ |
| 3 | Nhiều màn hình/API, xuyên module | Quy tắc pháp lý/hợp đồng nhiều biến, đồng thời (concurrency), offline/idempotency, khung thời gian nhiều cấp |

`SWP = map(Scope × Complexity)`: 1→1, 2→2, 3→3, 4→5, 6→8, 9→13.

**Quy tắc độ hạt:** issue lá phải ≤ 8 SWP. 13 → bắt buộc tách sub-issue. Issue cha = tổng con (không chấm riêng).

## 3. Đổi ra giờ (baseline không dùng AI, gồm code + unit test + review)

| SWP | 1 | 2 | 3 | 5 | 8 |
|---|---|---|---|---|---|
| Giờ | 3 | 6 | 10 | 16 | 26 |

Không cộng/trừ tay. Nếu PL thấy giờ sai thì **sửa SWP** (ghi lý do ở cột "Bạn chốt"), giờ tự đổi theo bảng — để SWP và giờ luôn nhất quán.

## 4. Chọn mẫu để người review
Skill tự chọn issue vào mẫu kiểm khi thỏa ít nhất một điều kiện:
- SWP ≥ 8 (sai ở đây tốn nhiều giờ nhất);
- gắn ★ (ràng buộc đặc thù của đề — giờ lái 2024);
- Scope hoặc Complexity = 1 nhưng tiêu đề chứa từ khóa rủi ro (`chung`, `timeline`, `đồng thời`, `quy tắc`, `ngắt`) — nghi chấm thấp.

PL ghi quyết định cho từng mẫu: **Giữ** hoặc **Sửa → SWP mới + lý do**.

## 5. Đầu ra
- `reports/swp-report.html` — bảng toàn bộ issue lá, mẫu kiểm, quyết định PL, tổng theo epic.
- Trường `SWP (đã review)` và `Giờ ước lượng` trên GitHub Project (ghi bằng `tools/setup_github.py`).

## 6. Cách chạy
```
python3 skills/swp-scorer/score.py tools/backlog.json reports/swp-report.html
```
