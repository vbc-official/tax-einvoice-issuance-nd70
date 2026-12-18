<#
.SYNOPSIS
PowerShell runner for standalone skill repository tax-einvoice-issuance-nd70.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tax-einvoice-issuance-nd70'
)

$ErrorActionPreference = 'Stop'
$SkillId = '031'
$SkillSlug = 'tax-einvoice-issuance-nd70'
$RepoUrl = 'https://github.com/vbc-official/tax-einvoice-issuance-nd70.git'

$RequiredInputs = @(
    @{ Field = 'Loại hình giao dịch'; Detail = 'Bán hàng hóa thông thường, cung cấp dịch vụ, xây dựng lắp đặt, chuyển nhượng BĐS, xuất khẩu hay bán lẻ.' },
    @{ Field = 'Chứng từ giao nhận / nghiệm thu'; Detail = 'Phiếu xuất kho, biên bản bàn giao, biên bản nghiệm thu hoàn thành khối lượng, tờ khai hải quan.' },
    @{ Field = 'Lịch thu tiền tạm ứng'; Detail = 'Ngày nhận tiền đặt cọc hoặc thu tiền trước khi cung cấp dịch vụ (đối với dịch vụ phải lập HĐ khi thu tiền).' },
    @{ Field = 'Hệ thống phần mềm HĐĐT'; Detail = 'Giải pháp HĐĐT đang dùng, có tích hợp máy tính tiền hay ký số theo lô hay không.' }
)
$Checklist = @(
    'Ma trận quy định thời điểm xuất HĐĐT cho từng luồng doanh thu của doanh nghiệp.',
    'Checklist kiểm tra nội dung bắt buộc trên HĐĐT chuẩn Nghị định 70/2025/NĐ-CP.',
    'Quy trình xử lý đối với khoản tiền đặt cọc vs tiền trả trước dịch vụ.',
    'Báo cáo kiểm soát độ trễ giữa ngày giao hàng/nghiệm thu và ngày lập HĐĐT.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm soát thời điểm lập Hóa đơn điện tử chuẩn Nghị định 70/2025/NĐ-CP'
            Category = 'Thuế & Kế toán Doanh nghiệp 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
