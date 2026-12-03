$logDir  = "C:\Users\satya\nse_circuit_limits\logs"
$date    = Get-Date -Format "yyyy-MM-dd"
$logFile = "$logDir\near_52w_high_chart_dashboard_$date.log"
New-Item -ItemType Directory -Force -Path $logDir | Out-Null

function Log($msg) {
    $line = "[$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')] $msg"
    $line | Tee-Object -FilePath $logFile -Append
}

Log "=== NSE_NEAR_52W_HIGH_CHART_DASHBOARD START ==="

Log "--- Repairing scanner OHLC gaps against Kite sessions ---"
& C:\Python313\python.exe C:\Users\satya\nse_circuit_limits\tools\repair_near52_ohlc.py --apply 2>&1 |
    ForEach-Object { $_ | Tee-Object -FilePath $logFile -Append }
$pythonExit = $LASTEXITCODE
if ($pythonExit -ne 0) {
    Log "=== ERROR: OHLC repair FAILED (exit $pythonExit) ==="
    exit $pythonExit
}

& C:\Python313\python.exe C:\Users\satya\nse_circuit_limits\near_52w_high_chart_dashboard.py 2>&1 |
    ForEach-Object { $_ | Tee-Object -FilePath $logFile -Append }
$pythonExit = $LASTEXITCODE
if ($pythonExit -ne 0) {
    Log "=== ERROR: dashboard generation FAILED (exit $pythonExit) ==="
    exit $pythonExit
}
Log "--- Benchmark comparison dashboard ---"
& C:\Python313\python.exe C:\Users\satya\nse_circuit_limits\near_52w_benchmark_dashboard.py 2>&1 |
    ForEach-Object { $_ | Tee-Object -FilePath $logFile -Append }
$pythonExit = $LASTEXITCODE
if ($pythonExit -ne 0) {
    Log "=== ERROR: benchmark dashboard generation FAILED (exit $pythonExit) ==="
    exit $pythonExit
}
Log "=== FINISHED exit=0 ==="

Log "--- Git commit+push ---"
& git -C C:\Users\satya\nse_circuit_limits add dashboard/near_52w_high_charts.html dashboard/near_52w_benchmark.html 2>&1 | ForEach-Object { $_ | Tee-Object -FilePath $logFile -Append }
& git -C C:\Users\satya\nse_circuit_limits commit --no-verify -m "[scan $date] near_52w_high_charts: dashboard refresh" 2>&1 | ForEach-Object { $_ | Tee-Object -FilePath $logFile -Append }
. "C:\Users\satya\nse_circuit_limits\git_helpers.ps1"; Push-GitWithRetry -RepoPath "C:\Users\satya\nse_circuit_limits" -LogFile $logFile
if ($LASTEXITCODE -ne 0) {
    Log "=== ERROR: git push FAILED (exit $LASTEXITCODE) - commits NOT on GitHub, check for non-fast-forward ==="
    exit 1
}
Log "--- Done ---"

# To register the scheduled task (run once as admin):
# schtasks /create /tn "NSE_Near52WHighChartDashboard" /tr "powershell -NonInteractive -File C:\Users\satya\nse_circuit_limits\run_near_52w_high_chart_dashboard.ps1" /sc WEEKLY /d MON,TUE,WED,THU,FRI /st 16:37 /f
