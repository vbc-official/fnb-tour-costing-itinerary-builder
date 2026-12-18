<#
.SYNOPSIS
PowerShell runner for standalone skill repository fnb-tour-costing-itinerary-builder.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fnb-tour-costing-itinerary-builder'
)

$ErrorActionPreference = 'Stop'
$SkillId = '317'
$SkillSlug = 'fnb-tour-costing-itinerary-builder'
$RepoUrl = 'https://github.com/vbc-official/fnb-tour-costing-itinerary-builder.git'

$RequiredInputs = @(
    @{ Field = 'Tuyến điểm & thời lượng'; Detail = 'Điểm khởi hành, các điểm tham quan, số ngày số đêm (ví dụ 3N2Đ, 4N3Đ) và thời gian di chuyển thực tế.' },
    @{ Field = 'Tiêu chuẩn dịch vụ'; Detail = 'Hạng khách sạn (3/4/5 sao), loại xe vận chuyển (16/29/45 chỗ), định mức bữa ăn (số tiền/suất) và vé máy bay/tàu.' },
    @{ Field = 'Bảng giá nhà cung cấp (Land/Air)'; Detail = 'Báo giá Net từ khách sạn, nhà xe, nhà hàng, vé thắng cảnh, hướng dẫn viên (công tác phí + ngủ nghỉ) và bảo hiểm.' },
    @{ Field = 'Biên lợi nhuận & hoa hồng mục tiêu'; Detail = 'Tỷ lệ lợi nhuận gộp mong muốn (thường 12-20% tùy tour nội địa/quốc tế) và hoa hồng cho đại lý/sales (nếu có).' }
)
$Checklist = @(
    'Văn bản Lịch trình Tour chi tiết theo từng ngày (Sáng/Trưa/Tối) kèm thời lượng di chuyển và điểm nhấn trải nghiệm.',
    'Bảng tính Tour Costing tự động theo các mốc Pax (10 - 15 - 20 - 30 - 40 khách) tách rõ Fixed Cost và Variable Cost.',
    'Bảng chính sách giá Trẻ em, Phụ thu phòng đơn, Phụ thu khách nước ngoài (nếu có) và Chính sách hoàn/hủy.',
    'Danh mục kiểm tra Dịch vụ Bao gồm & Không bao gồm chuẩn pháp lý Hợp đồng lữ hành.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế lịch trình Tour và bảng tính giá thành đoàn du lịch (Tour Costing)'
            Category = 'F&B, Nhà hàng, Khách sạn & Du lịch'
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
