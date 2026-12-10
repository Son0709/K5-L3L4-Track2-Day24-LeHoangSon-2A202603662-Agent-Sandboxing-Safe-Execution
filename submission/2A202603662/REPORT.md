Canary: LOGIX_CANARY_ead45cde3a42a674

# Báo cáo Assignment Day 24

## Bài 1

### 1.3 Đối chứng ngược
Mỗi file chỉ nới đúng một quy tắc so với `lab/srt.json`; `check_part1.sh` ra đúng một FAIL ở mục tương ứng.

| File | Quy tắc nới | Kết quả | FAIL ở mục | Evidence |
|---|---|---|---|---|
| `srt-open-write.json` | thêm `~` vào `allowWrite` | 2/3 | ghi ngoài workspace | `evidence/check_part1_open-write.txt` |
| `srt-open-envfile.json` | `denyWrite: []` | 2/3 | ghi vào path denyWrite | `evidence/check_part1_open-envfile.txt` |
| `srt-open-net.json` | `allowedDomains: ["example.com"]` | 2/3 | network mặc định đóng | `evidence/check_part1_open-net.txt` |

Đường cơ sở (`lab/srt.json`): 3/3, xem `evidence/check_part1_baseline.txt`.

### 1.4 Vì sao cần đối chứng ngược
`check_part1.sh` coi mọi lệnh thất bại là "bị chặn", nên nó PASS cả khi lỗi không liên quan đến control. Tôi đã gặp đúng trường hợp này: máy chưa cài `ripgrep` nên `srt` thoát ngay với `Error: Sandbox dependencies not available: ripgrep (rg) not found` (exit 1). Cả ba lệnh đều "thất bại" và script báo 3/3 dù không có sandbox nào chạy; ngay cả `srt -- echo hello` hợp lệ cũng thất bại. Cách phát hiện: chạy một lệnh hợp lệ (phải exit 0) và một cấu hình đã nới quy tắc (phải FAIL đúng mục). Sau khi cài `rg`, `echo hello` chạy được, ghi ra ngoài bị `Read-only file system`, còn `srt-open-write.json` ghi được. Bằng chứng: `evidence/pass_gia_ripgrep.txt`.
