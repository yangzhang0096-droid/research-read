# Auto-commit after Claude Code Write/Edit/NotebookEdit.
# Reads JSON payload on stdin and commits ONLY the file that was just touched.
# Exits silently (code 0) when:
#   - no file_path in payload
#   - project is not a git repo
#   - file is gitignored / unchanged (nothing staged for that path)

$ErrorActionPreference = 'SilentlyContinue'

# Move to project root (script lives in <project>/scripts/)
Set-Location (Split-Path -Parent $PSScriptRoot)

# Parse stdin JSON
$payload = $input | Out-String | ConvertFrom-Json
$file = $payload.tool_response.filePath
if (-not $file) { $file = $payload.tool_input.file_path }
if (-not $file) { exit 0 }

# Skip if not in a git repo
git rev-parse --git-dir *>$null
if ($LASTEXITCODE -ne 0) { exit 0 }

# Stage the file (silently no-ops on gitignored / nonexistent paths)
git add -- $file *>$null

# Anything actually staged FOR THIS FILE? (avoids committing user's unrelated WIP)
git diff --cached --quiet -- $file
if ($LASTEXITCODE -eq 0) { exit 0 }

# Commit with fixed template, path-restricted so unrelated staged changes stay staged
$tool = $payload.tool_name
$basename = Split-Path -Leaf $file
git commit -m "auto: $tool $basename via Claude Code" -- $file *>$null

exit 0
