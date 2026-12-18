<#
.SYNOPSIS
PowerShell runner for standalone skill repository prj-hiring-scorecard-job-post.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/prj-hiring-scorecard-job-post'
)

$ErrorActionPreference = 'Stop'
$SkillId = '431'
$SkillSlug = 'prj-hiring-scorecard-job-post'
$RepoUrl = 'https://github.com/vbc-official/prj-hiring-scorecard-job-post.git'

$RequiredInputs = @(
    @{ Field = 'Role Title & Level'; Detail = 'Internal job title, compensation band/level, and reporting line.' },
    @{ Field = 'Mission & 12-Month Outcomes'; Detail = 'The 3-5 concrete business outcomes this hire must deliver in year one.' },
    @{ Field = 'Core Competencies'; Detail = 'Technical, operational, and collaboration behaviors required to hit the outcomes.' },
    @{ Field = 'Location & Compensation'; Detail = 'Remote/hybrid/onsite policy, salary range, and visa/timezone constraints.' }
)
$Checklist = @(
    'Completed Hiring Scorecard (Mission, 3-5 Outcomes, 5-7 Competencies with 1-4 rating anchors).',
    'Interview stage-to-competency coverage matrix.',
    'Bias-checked, outcome-focused Job Description ready for posting.',
    'Recruiter + Hiring Manager intake alignment notes.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Writing Outcome-Based Hiring Scorecards and Unbiased Job Posts'
            Category = 'Operations, Projects & Leadership'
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
