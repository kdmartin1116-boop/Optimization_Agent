# 🛡️ SAFETY GUIDE - READ BEFORE USING ON YOUR PC

## ⚠️ CRITICAL SAFETY IMPROVEMENTS IMPLEMENTED

Your PC Optimization Agent now includes **enterprise-grade safety features** to prevent data loss:

### 🔒 Protected Directory System
- **Automatically blocks** scanning of system directories:
  - `C:\Windows`, `C:\Program Files`, `C:\System32`
  - `/usr`, `/bin`, `/etc`, `/sys` (Linux/Mac)
- **Prevents accidental system damage**

### 📊 Data Volume Limits
- **Default limits**: Max 1,000 files or 10GB per operation
- **Configurable safety thresholds**:
  ```bash
  --max-delete-size 5.0    # Limit to 5GB
  --max-delete-count 500   # Limit to 500 files
  ```
- **Override only with `--force`** (use extreme caution)

### 🔍 File Verification System
- **Pre-deletion validation**: Ensures files exist and are accessible
- **Integrity checks**: Verifies file permissions and status
- **Skip corrupted/locked files** automatically

### 📝 Comprehensive Logging
- **Every operation logged** with timestamps
- **Error tracking** and recovery information
- **Audit trail** for compliance and debugging

### 💾 Enhanced Backup System
- **Timestamped backups**: `backup_20251025_123456/`
- **Handles duplicate names** in backup folders
- **Preserves file metadata** (dates, permissions)

## 🚀 RECOMMENDED USAGE WORKFLOW

### 1. First Run (ALWAYS start here)
```bash
# Safe exploration - no changes made
python optimizer.py "C:\Users\YourName\Downloads" --dry-run

# Check for large files
python optimizer.py "C:\Users\YourName\Downloads" --dry-run --large-files 50
```

### 2. Safe Cleanup with Backup
```bash
# Conservative approach with full backup
python optimizer.py "C:\Users\YourName\Downloads" --auto-delete --backup --dry-run

# If satisfied with dry-run results, remove --dry-run
python optimizer.py "C:\Users\YourName\Downloads" --auto-delete --backup
```

### 3. Advanced Operations
```bash
# Keep newest duplicates with size limit
python optimizer.py "C:\Path" --auto-delete --keep-strategy newest --max-delete-size 2.0 --backup

# Interactive mode for manual control
python optimizer.py "C:\Path" --backup
```

## 📁 RECOMMENDED SAFE DIRECTORIES TO START

### ✅ Generally Safe:
- `C:\Users\[YourName]\Downloads`
- `C:\Users\[YourName]\Desktop`
- `C:\Users\[YourName]\Documents` (be careful with work files)
- `C:\Users\[YourName]\Pictures`
- `C:\temp` or `C:\tmp`

### ⚠️ Use Caution:
- `C:\Users\[YourName]\AppData\Local\Temp`
- Browser cache directories
- Game installation folders

### 🚫 NEVER SCAN:
- `C:\Windows`
- `C:\Program Files`
- `C:\System32`
- Any folder with active applications

## 🛠️ TROUBLESHOOTING & SAFETY

### If Something Goes Wrong:
1. **Check the log file**: `optimizer_log_YYYYMMDD_HHMMSS.log`
2. **Restore from backup**: Backups are in `backup_YYYYMMDD_HHMMSS/`
3. **Review dry-run first**: Always use `--dry-run` for unfamiliar directories

### Safety Alerts to Watch For:
```
🚨 SAFETY CHECK FAILED: Attempting to delete X GB of data, which exceeds safety limit
⚠️  Found X potentially critical files in deletion list
🚨 ERROR: [Directory] is a protected system directory!
```

### Emergency Recovery:
If you accidentally delete important files:
1. **Stop immediately** - don't run any more operations
2. **Check backup folder** created by the tool
3. **Use Windows File History** or System Restore if available
4. **Consider professional data recovery** for critical data

## 🎯 BEST PRACTICES

### Before Running:
- [ ] **Backup important data** separately (external drive, cloud)
- [ ] **Close all applications** that might have open files
- [ ] **Run Windows Disk Cleanup** first to remove obvious junk
- [ ] **Test on small directory** first

### During Operation:
- [ ] **Always start with `--dry-run`**
- [ ] **Use `--backup` for important directories**
- [ ] **Monitor log file** for errors or warnings
- [ ] **Stop if anything looks suspicious**

### After Operation:
- [ ] **Verify important files** still exist and work
- [ ] **Keep backup folders** for at least 30 days
- [ ] **Review log file** for any errors or warnings

## 📊 UNDERSTANDING THE OUTPUT

### Safe Indicators:
```
✅ Successfully deleted X files
📊 File Categories: [normal distribution]
💾 Potential space savings: [reasonable amount]
```

### Warning Signs:
```
⚠️  Failed to delete X files (see log)
🧹 Suggestion: You have X temporary/junk files
⚠️  Found X potentially critical files
```

### Stop Immediately If You See:
```
🚨 SAFETY CHECK FAILED: [any message]
ERROR: Directory not found
Error deleting [system file path]
```

## 🔧 CONFIGURATION EXAMPLES

### Ultra-Conservative (Recommended for first use):
```bash
python optimizer.py --dry-run --max-delete-count 100 --max-delete-size 1.0
```

### Balanced Cleanup:
```bash
python optimizer.py --auto-delete --backup --keep-strategy newest
```

### Power User (experienced only):
```bash
python optimizer.py --auto-delete --backup --large-files 200 --max-delete-size 20.0
```

Remember: **Better safe than sorry!** Always start with `--dry-run` and `--backup` when in doubt.