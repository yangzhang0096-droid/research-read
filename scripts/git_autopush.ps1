# Auto-push at end of Claude Code turn (Stop hook).
# Exits silently (code 0) when:
#   - not a git repo
#   - HEAD has no upstream configured
#   - nothing new to push (git push itself is a no-op then)

$ErrorActionPreference = 'SilentlyContinue'

Set-Location (Split-Path -Parent $PSScriptRoot)

git rev-parse --git-dir *>$null
if ($LASTEXITCODE -ne 0) { exit 0 }

git rev-parse --abbrev-ref --symbolic-full-name '@{u}' *>$null
if ($LASTEXITCODE -ne 0) { exit 0 }

git push --quiet *>$null

exit 0
