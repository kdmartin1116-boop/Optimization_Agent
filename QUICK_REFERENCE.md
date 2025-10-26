# 🚀 QUICK REFERENCE - PC Optimization Agent

## 📋 ESSENTIAL COMMANDS

### Safe First Run
```bash
python optimizer.py --help                          # Show all options
python optimizer.py --dry-run                       # Preview what would happen
python optimizer.py "C:\Path\To\Directory" --dry-run # Test on specific folder
```

### Conservative Cleanup
```bash
python optimizer.py --auto-delete --backup --dry-run     # Preview with backup plan
python optimizer.py --auto-delete --backup              # Execute with backup
```

### Advanced Options
```bash
--keep-strategy newest          # Keep newest duplicate (newest, oldest, first)
--large-files 50               # Show files >50MB
--max-delete-size 5.0          # Limit deletion to 5GB
--max-delete-count 500         # Limit to 500 files max
--force                        # Override safety limits (DANGEROUS)
```

## 🛡️ SAFETY CHECKLIST

- [ ] ✅ Start with `--dry-run` ALWAYS
- [ ] ✅ Use `--backup` for important folders
- [ ] ✅ Test on small directory first
- [ ] ✅ Close all applications before running
- [ ] ❌ Never run on `C:\Windows` or `C:\Program Files`
- [ ] ❌ Never use `--force` unless you're 100% sure

## 📁 RECOMMENDED TARGETS

### ✅ Safe Directories
- Downloads folder
- Desktop
- Temp directories
- Personal document folders

### ⚠️ Use Caution
- Program data folders
- Application caches
- Browser profiles

## 🚨 EMERGENCY STOPS

If you see these messages, STOP immediately:
- `SAFETY CHECK FAILED`
- `protected system directory`
- `Error deleting [system path]`

## 📊 OUTPUT MEANINGS

| Symbol | Meaning |
|--------|---------|
| 🔍 | Scanning directory |
| 📁 | Large files found |
| 🔄 | Duplicates detected |
| 💾 | Space that can be saved |
| 🤖 | Auto-deletion in progress |
| ✅ | Operation successful |
| ⚠️ | Warning - review needed |
| 🚨 | Error - stop immediately |

## 🔧 FILE CATEGORIES

- **Images**: jpg, png, gif, bmp, etc.
- **Documents**: doc, pdf, txt, xls, etc.
- **Videos**: mp4, avi, mov, mkv, etc.
- **Audio**: mp3, wav, flac, aac, etc.
- **Archives**: zip, rar, 7z, tar, etc.
- **Code**: py, js, html, css, etc.
- **Temporary/Junk**: tmp, cache, log, bak
- **Executables**: exe, msi, app, etc.

## ⚡ POWER USER EXAMPLES

```bash
# Clean Downloads with newest duplicate strategy
python optimizer.py "C:\Users\Me\Downloads" --auto-delete --backup --keep-strategy newest

# Find large files without deleting anything
python optimizer.py "C:\Users\Me\Documents" --large-files 100 --dry-run

# Conservative cleanup with strict limits
python optimizer.py --auto-delete --backup --max-delete-size 2.0 --max-delete-count 200

# Interactive mode for manual control
python optimizer.py "C:\Path" --backup
```

## 📝 LOG FILES

Every run creates: `optimizer_log_YYYYMMDD_HHMMSS.log`
- Contains detailed operation history
- Shows all errors and warnings
- Essential for troubleshooting

## 💾 BACKUP FOLDERS

Created as: `backup_YYYYMMDD_HHMMSS/`
- Keep for at least 30 days
- Contains copies of deleted files
- Preserves original file dates

---
**Remember**: When in doubt, use `--dry-run` first! 🛡️