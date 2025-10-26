# PC Optimization Agent 🚀

A powerful Python-based tool to optimize your PC by finding duplicates, organizing files, and freeing up space.

## Features ✨

- **Duplicate Detection**: Find and remove duplicate files using MD5 hashing
- **File Categorization**: Automatically organize files by type (Images, Documents, Videos, etc.)
- **Large File Detection**: Identify files consuming significant disk space
- **Backup System**: Safely backup files before deletion
- **Multiple Modes**: Interactive and automatic operation modes
- **Dry Run**: Preview actions before executing them

## Quick Start 🏃‍♂️

### Basic Usage
```bash
# Scan current directory
python optimizer.py

# Scan specific directory
python optimizer.py "C:\Users\YourName\Documents"
```

### Automatic Cleanup
```bash
# Auto-delete duplicates (keeps first occurrence)
python optimizer.py --auto-delete

# Auto-delete with backup
python optimizer.py --auto-delete --backup

# Preview what would be deleted
python optimizer.py --auto-delete --dry-run
```

## Advanced Options 🛠️

### Keep Strategy
Choose which duplicate to keep:
```bash
# Keep the first file found (default)
python optimizer.py --auto-delete --keep-strategy first

# Keep the newest file (latest modification date)
python optimizer.py --auto-delete --keep-strategy newest

# Keep the oldest file
python optimizer.py --auto-delete --keep-strategy oldest
```

### Large File Detection
```bash
# Find files larger than 50MB
python optimizer.py --large-files 50

# Find files larger than 1GB
python optimizer.py --large-files 1000
```

## File Categories 📁

The optimizer automatically categorizes files into:

- **Images**: jpg, jpeg, png, gif, bmp, tiff, webp, svg
- **Documents**: doc, docx, pdf, txt, rtf, odt, xls, xlsx, ppt, pptx
- **Videos**: mp4, avi, mov, mkv, wmv, flv, webm, m4v
- **Audio**: mp3, wav, flac, aac, ogg, wma, m4a
- **Archives**: zip, rar, 7z, tar, gz, bz2
- **Executables**: exe, msi, deb, dmg, app
- **Code**: py, js, html, css, cpp, c, java, php, rb, go
- **Temporary/Junk**: tmp, temp, cache, log, bak
- **Other**: Everything else

## Safety Features 🛡️

1. **Backup Creation**: Use `--backup` to create timestamped backups
2. **Dry Run**: Use `--dry-run` to preview actions
3. **Interactive Mode**: Default mode asks for confirmation before deletion
4. **Error Handling**: Gracefully handles file access errors

## Example Workflows 💡

### Clean Up Downloads Folder
```bash
python optimizer.py "C:\Users\YourName\Downloads" --auto-delete --backup --large-files 50
```

### Safe Cleanup with Preview
```bash
# First, see what would be cleaned
python optimizer.py "C:\Your\Directory" --dry-run --auto-delete

# If satisfied, run the actual cleanup
python optimizer.py "C:\Your\Directory" --auto-delete --backup
```

### Interactive Cleanup
```bash
# Manual control over which duplicates to delete
python optimizer.py "C:\Your\Directory"
```

## Output Example 📊

```
🔍 Scanning directory: C:\Users\YourName\Documents
Found 1,247 files.

📁 Large files (>100MB):
  - C:\Users\YourName\Documents\video.mp4 (350.2 MB)
  - C:\Users\YourName\Documents\backup.zip (125.7 MB)

🔄 Found 15 sets of duplicate files
💾 Potential space savings: 2,847.3 MB

📊 File Categories:
  - Documents: 892 files, 1,234.5 MB
  - Images: 234 files, 3,456.7 MB
  - Videos: 45 files, 8,901.2 MB
  - Temporary/Junk: 23 files, 145.8 MB

💾 Total scanned: 13,738.2 MB

🧹 Suggestion: You have 23 temporary/junk files (145.8 MB)
   Consider running with --auto-delete to clean them up
```

## Tips for Maximum Effectiveness 💪

1. **Start with Dry Run**: Always use `--dry-run` first to see what will be affected
2. **Use Backups**: Enable `--backup` for important directories
3. **Target Specific Folders**: Start with Downloads, Desktop, and temp directories
4. **Regular Maintenance**: Run weekly on frequently used directories
5. **Large File Review**: Use `--large-files` to identify space hogs

## Safety Warnings ⚠️

- Always backup important data before running cleanup operations
- Test on a small directory first to understand the tool's behavior
- Review dry-run output carefully before proceeding
- Be cautious with system directories - stick to user folders

## Requirements 📋

- Python 3.6+
- Standard library only (no external dependencies)
- Windows/Linux/macOS compatible