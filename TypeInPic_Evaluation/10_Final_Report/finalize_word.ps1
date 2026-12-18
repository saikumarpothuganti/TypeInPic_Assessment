$ErrorActionPreference = 'Stop'
$directory = $PSScriptRoot
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
$document = $null
try {
    $document = $word.Documents.Open((Join-Path $directory 'TypeInPic_Complete_Evaluation.docx'))
    $range = $document.Content
    $range.Find.ClearFormatting()
    $range.Find.MatchWildcards = $false
    if (-not $range.Find.Execute('[[TOC]]')) { throw 'Table of contents marker not found.' }
    $range.Text = ''
    $range.Collapse(1)
    $contents = $document.TablesOfContents.Add($range, $true, 1, 1)
    $document.Repaginate()
    $contents.Update()
    $document.Repaginate()
    $contents.UpdatePageNumbers()
    $document.RemovePersonalInformation = $true
    $document.Save()
    $document.ExportAsFixedFormat((Join-Path $directory 'TypeInPic_Complete_Evaluation.pdf'), 17, $false, 0, 0, 1, 1, 0, $false)
    Write-Output ('Exported ' + $document.ComputeStatistics(2) + ' pages')
} finally {
    if ($document) { $document.Close($false) }
    $word.Quit()
}

