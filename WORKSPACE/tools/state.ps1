param($done,$next,$run='Không',$block='Đang kiểm tra quyền Drive, nguồn V1/V2',$status='IN_PROGRESS')
$t=Get-Date -Format 'yyyy-MM-dd HH:mm:ss K'
$dir="$PSScriptRoot/../AUDIT"
$entry="- $t | $done | Tiếp theo — $next | Đang chạy — $run | Chặn — $block"
Add-Content "$dir/EXECUTION_LOG.md" $entry -Encoding utf8
@"
# SE02-202416568 • $status
Trần Thái Minh · SE_02 · 202416568 · UR SE_15 · DR SE_08
Cập nhật $t
Đã xác minh — $done
Tiếp theo — $next
Đang chạy — $run
Chặn — $block
Persistent trực tiếp, không có lịch nền. Đọc nhật ký và kiểm tra tệp, PID trước khi chạy tiếp.

## Các mốc đã ghi
$(Get-Content "$dir/EXECUTION_LOG.md" -Raw)
"@ | Set-Content "$dir/STATE.md" -Encoding utf8
