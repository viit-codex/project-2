# Health SymptomSense - Flask Application Startup Script
# This script will start the Flask application and open it in your browser

Write-Host "🏥 HEALTH SYMPTOMSENSE - AI-POWERED DISEASE PREDICTION" -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Cyan

# Check if Python is installed
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python is not installed or not in PATH" -ForegroundColor Red
    Write-Host "Please install Python from https://python.org" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if required files exist
$requiredFiles = @(
    "main.py",
    "models/svc.pkl",
    "datasets/description.csv",
    "datasets/precautions_df.csv",
    "datasets/medications.csv",
    "datasets/diets.csv",
    "datasets/workout_df.csv",
    "templates/index.html"
)

Write-Host "🔍 Checking required files..." -ForegroundColor Yellow
$allFilesExist = $true

foreach ($file in $requiredFiles) {
    if (Test-Path $file) {
        Write-Host "  ✅ $file" -ForegroundColor Green
    } else {
        Write-Host "  ❌ $file - MISSING!" -ForegroundColor Red
        $allFilesExist = $false
    }
}

if (-not $allFilesExist) {
    Write-Host "❌ Some required files are missing!" -ForegroundColor Red
    Write-Host "Please ensure all files are in the correct location." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if required Python packages are installed
Write-Host "📦 Checking Python packages..." -ForegroundColor Yellow
$requiredPackages = @("flask", "pandas", "numpy", "scikit-learn")

foreach ($package in $requiredPackages) {
    try {
        python -c "import $package" 2>$null
        Write-Host "  ✅ $package" -ForegroundColor Green
    } catch {
        Write-Host "  ❌ $package - NOT INSTALLED" -ForegroundColor Red
        Write-Host "Installing $package..." -ForegroundColor Yellow
        pip install $package
    }
}

Write-Host "🚀 Starting Flask application..." -ForegroundColor Green
Write-Host "📱 The application will open at: http://localhost:5000" -ForegroundColor Cyan
Write-Host "⚠️  IMPORTANT: Always access via http://localhost:5000, NOT by opening HTML files directly!" -ForegroundColor Yellow
Write-Host "=" * 60 -ForegroundColor Cyan

# Start Flask application
try {
    # Start Flask in background
    $flaskProcess = Start-Process python -ArgumentList "main.py" -PassThru -NoNewWindow
    
    # Wait a moment for Flask to start
    Start-Sleep -Seconds 3
    
    # Open browser
    Write-Host "🌐 Opening browser..." -ForegroundColor Green
    Start-Process "http://localhost:5000"
    
    Write-Host "✅ Flask application started successfully!" -ForegroundColor Green
    Write-Host "📱 Access your application at: http://localhost:5000" -ForegroundColor Cyan
    Write-Host "🛑 Press Ctrl+C to stop the server" -ForegroundColor Yellow
    Write-Host "=" * 60 -ForegroundColor Cyan
    
    # Wait for Flask process
    $flaskProcess.WaitForExit()
    
} catch {
    Write-Host "❌ Error starting Flask application: $($_.Exception.Message)" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "👋 Application stopped. Goodbye!" -ForegroundColor Cyan
