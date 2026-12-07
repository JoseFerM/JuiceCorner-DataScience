$ErrorActionPreference = "Stop"
$d = $PSScriptRoot
Set-Location $d
python gen_lamina13.py
$e = "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
$u = ([uri]"$d\lamina13.html").AbsoluteUri
if (Test-Path "$d\lamina13.pdf") { Remove-Item "$d\lamina13.pdf" }
$p = Start-Process -FilePath $e -ArgumentList @("--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--user-data-dir=$env:TEMP\edge_l13", "--print-to-pdf=$d\lamina13.pdf", $u) -PassThru -Wait
python -W ignore -c "import fitz; d=fitz.open('lamina13.pdf'); print('pages', d.page_count, d[0].rect); d[0].get_pixmap(dpi=144).save('lamina13_preview.png')"
