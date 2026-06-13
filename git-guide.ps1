Clear-Host
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "    WELCOME TO THE TEAM GIT WORKFLOW     " -ForegroundColor Cyan -BackgroundColor DarkBlue
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "Current Branch: " -NoNewline; git branch --show-current

Write-Host "`nChoose the step you want to perform:" -ForegroundColor Yellow
Write-Host "1) Start a New Feature (Sync main & create branch)"
Write-Host "2) Stage & Commit current changes"
Write-Host "3) Push feature branch to GitHub (To open PR)"
Write-Host "4) Sync & Cleanup (After PR is merged)"
Write-Host "5) Check local repository status"
Write-Host "Q) Exit"

$choice = Read-Host "`nEnter your choice"

switch ($choice) {
    "1" {
        Clear-Host
        Write-Host "--- STEP 1: STARTING A NEW FEATURE ---" -ForegroundColor Cyan
        Write-Host "Switching to main and pulling latest changes..." -ForegroundColor Gray
        git checkout main
        git pull origin main
        
        $featName = Read-Host "`nWhat is the name of your feature? (e.g., login-page, fix-bug)"
        $branchName = "feat/$featName"
        
        Write-Host "Creating and switching to branch: $branchName..." -ForegroundColor Gray
        git checkout -b $branchName
        Write-Host "`nSuccess! You are now ready to code on your feature branch." -ForegroundColor Green
    }
    "2" {
        Clear-Host
        Write-Host "--- STEP 2: COMMITTING YOUR CHANGES ---" -ForegroundColor Cyan
        git status
        
        $confirm = Read-Host "`nDo you want to stage all these changes? (y/n)"
        if ($confirm -eq 'y') {
            git add .
            $msg = Read-Host "Enter a clear commit message (e.g., add login validation)"
            git commit -m "feat: $msg"
            Write-Host "`nChanges committed successfully!" -ForegroundColor Green
        } else {
            Write-Host "Commit canceled." -ForegroundColor Red
        }
    }
    "3" {
        Clear-Host
        Write-Host "--- STEP 3: PUSHING TO GITHUB ---" -ForegroundColor Cyan
        $currentBranch = git branch --show-current
        
        if ($currentBranch -eq "main") {
            Write-Host "CRITICAL ERROR: You are on 'main'! Do not push directly to main." -ForegroundColor Red -BackgroundColor Black
            Write-Host "Please checkout your feature branch first." -ForegroundColor Yellow
        } else {
            Write-Host "Pushing '$currentBranch' to origin..." -ForegroundColor Gray
            git push -u origin $currentBranch
            Write-Host "`nDone! Look at the terminal output above for the link to open your Pull Request." -ForegroundColor Green
        }
    }
    "4" {
        Clear-Host
        Write-Host "--- STEP 4: SYNC & CLEANUP (Post-Merge) ---" -ForegroundColor Cyan
        $oldBranch = git branch --show-current
        
        Write-Host "Switching back to main..." -ForegroundColor Gray
        git checkout main
        Write-Host "Pulling the newly merged code from GitHub..." -ForegroundColor Gray
        git pull origin main
        
        if ($oldBranch -ne "main") {
            $delete = Read-Host "`nDo you want to safely delete your local '$oldBranch' branch? (y/n)"
            if ($delete -eq 'y') {
                git branch -d $oldBranch
                Write-Host "Local branch deleted. Your machine is fully synced!" -ForegroundColor Green
            }
        }
    }
    "5" {
        Clear-Host
        Write-Host "--- CURRENT REPO STATUS ---" -ForegroundColor Cyan
        git status
        Write-Host "`n--- RECENT COMMIT LOG ---" -ForegroundColor Cyan
        git log --oneline -n 5
    }
    "q" { exit }
    "Q" { exit }
    Default { Write-Host "Invalid choice, please run the script again." -ForegroundColor Red }
}

Write-Host "`nPress any key to close..."
$null = [System.Console]::ReadKey($true)