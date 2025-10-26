import os
import hashlib
import argparse
import datetime
import shutil
import logging
import sys
from collections import defaultdict
from pathlib import Path
from tqdm import tqdm

# Protected directories that should never be scanned/modified
PROTECTED_DIRS = [
    "C:\\Windows", "C:\\Program Files", "C:\\Program Files (x86)", 
    "C:\\System", "C:\\Boot", "C:\\Recovery", "C:\\$Recycle.Bin",
    "C:\\ProgramData\\Microsoft", "C:\\Users\\All Users", 
    "/System", "/usr", "/bin", "/sbin", "/etc", "/dev", "/proc", "/sys"
]

# Default directories to exclude from scans
DEFAULT_EXCLUDE = [".venv", ".git", "node_modules", "__pycache__"]

def setup_logging():
    """Set up detailed logging for all operations."""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_filename = f"optimizer_log_{timestamp}.log"
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_filename),
            logging.StreamHandler(sys.stdout)
        ]
    )
    return log_filename

def is_safe_directory(path):
    """Check if a directory is safe to scan/modify."""
    abs_path = os.path.abspath(path).upper()
    
    for protected in PROTECTED_DIRS:
        if abs_path.startswith(protected.upper()):
            return False
    
    # Additional Windows system checks
    if os.name == 'nt':  # Windows
        dangerous_patterns = ['SYSTEM32', 'SYSWOW64', 'DRIVERS', 'WINSXS']
        for pattern in dangerous_patterns:
            if pattern in abs_path:
                return False
    
    return True

def verify_file_integrity(file_path):
    """Verify a file exists and is accessible."""
    try:
        if not os.path.exists(file_path):
            return False
        if not os.access(file_path, os.R_OK):
            return False
        # Try to get file stats
        os.stat(file_path)
        return True
    except (OSError, IOError):
        return False

def scan_directory(path, exclude_patterns=None):
    """
    Scans a directory and returns a list of files with their properties.
    """
    if not is_safe_directory(path):
        raise ValueError(f"Directory {path} is protected and cannot be scanned for safety reasons")
    
    files_list = []
    skipped_count = 0
    
    # Combine default and user-provided exclusion patterns
    exclude = DEFAULT_EXCLUDE + (exclude_patterns or [])
    
    logging.info(f"Starting directory scan: {path} (excluding: {', '.join(exclude)})")
    
    # First, count the total number of files for the progress bar
    total_files = sum(len(files) for r, d, files in os.walk(path) if not any(ex in r for ex in exclude))

    with tqdm(total=total_files, desc="Scanning files", unit="file") as pbar:
        for root, dirs, files in os.walk(path):
            # Exclude directories
            dirs[:] = [d for d in dirs if d not in exclude]

            for file in files:
                pbar.update(1)
                file_path = os.path.join(root, file)
                try:
                    if not verify_file_integrity(file_path):
                        skipped_count += 1
                        continue
                        
                    file_size = os.path.getsize(file_path)
                    files_list.append({
                        "path": file_path,
                        "size": file_size,
                        "name": file
                    })
                except (OSError, IOError, PermissionError) as e:
                    logging.warning(f"Cannot access file {file_path}: {e}")
                    skipped_count += 1
    
    logging.info(f"Scan complete: {len(files_list)} files found, {skipped_count} files skipped")
    return files_list

def group_files_by_size(files_list):
    """
    Groups files by size to find potential duplicates.
    """
    size_groups = defaultdict(list)
    for file_info in files_list:
        size_groups[file_info["size"]].append(file_info["path"])
    return {size: files for size, files in size_groups.items() if len(files) > 1}

def find_duplicate_files(size_groups):
    """
    Finds duplicate files by hashing files with the same size.
    """
    duplicate_files = []
    # Get the total number of files to hash for the progress bar
    total_files_to_hash = sum(len(files) for files in size_groups.values())

    with tqdm(total=total_files_to_hash, desc="Hashing files", unit="file") as pbar:
        for size in size_groups:
            hash_groups = defaultdict(list)
            for file_path in size_groups[size]:
                pbar.update(1)
                try:
                    hasher = hashlib.md5()
                    with open(file_path, 'rb') as f:
                        buf = f.read(65536)
                        while len(buf) > 0:
                            hasher.update(buf)
                            buf = f.read(65536)
                    file_hash = hasher.hexdigest()
                    hash_groups[file_hash].append(file_path)
                except (OSError, IOError):
                    # Ignore files that can't be read
                    pass

            for file_paths in hash_groups.values():
                if len(file_paths) > 1:
                    duplicate_files.append(file_paths)
    return duplicate_files

def categorize_files(files_list):
    """
    Categorizes files based on their extension.
    """
    categories = defaultdict(list)
    for file_info in files_list:
        extension = os.path.splitext(file_info["name"])[1].lower()
        if extension in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg']:
            categories["Images"].append(file_info["path"])
        elif extension in ['.doc', '.docx', '.pdf', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx']:
            categories["Documents"].append(file_info["path"])
        elif extension in ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm', '.m4v']:
            categories["Videos"].append(file_info["path"])
        elif extension in ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a']:
            categories["Audio"].append(file_info["path"])
        elif extension in ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2']:
            categories["Archives"].append(file_info["path"])
        elif extension in ['.exe', '.msi', '.deb', '.dmg', '.app']:
            categories["Executables"].append(file_info["path"])
        elif extension in ['.py', '.js', '.html', '.css', '.cpp', '.c', '.java', '.php', '.rb', '.go']:
            categories["Code"].append(file_info["path"])
        elif extension in ['.tmp', '.temp', '.cache', '.log', '.bak']:
            categories["Temporary/Junk"].append(file_info["path"])
        else:
            categories["Other"].append(file_info["path"])
    return categories

def create_backup(files_to_backup, backup_dir):
    """
    Creates backups of important files before deletion.
    """
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
    
    backed_up = []
    for file_path in files_to_backup:
        try:
            filename = os.path.basename(file_path)
            backup_path = os.path.join(backup_dir, filename)
            
            # Handle duplicate names in backup
            counter = 1
            while os.path.exists(backup_path):
                name, ext = os.path.splitext(filename)
                backup_path = os.path.join(backup_dir, f"{name}_{counter}{ext}")
                counter += 1
            
            shutil.copy2(file_path, backup_path)
            backed_up.append(backup_path)
            print(f"Backed up: {file_path} -> {backup_path}")
        except (OSError, IOError) as e:
            print(f"Error backing up {file_path}: {e}")
    
    return backed_up

def validate_deletion_safety(files_to_delete, max_total_size_gb=10, max_file_count=1000):
    """Validate that the deletion operation is safe."""
    if len(files_to_delete) > max_file_count:
        raise ValueError(f"Attempting to delete {len(files_to_delete)} files, which exceeds safety limit of {max_file_count}")
    
    total_size = 0
    for file_path in files_to_delete:
        try:
            if verify_file_integrity(file_path):
                total_size += os.path.getsize(file_path)
        except (OSError, IOError):
            continue
    
    total_size_gb = total_size / (1024 ** 3)
    if total_size_gb > max_total_size_gb:
        raise ValueError(f"Attempting to delete {total_size_gb:.2f} GB of data, which exceeds safety limit of {max_total_size_gb} GB")
    
    # Check for critical files
    critical_extensions = ['.dll', '.sys', '.exe', '.ini', '.cfg', '.config']
    critical_files = []
    for file_path in files_to_delete:
        ext = os.path.splitext(file_path)[1].lower()
        if ext in critical_extensions:
            critical_files.append(file_path)
    
    if critical_files:
        logging.warning(f"Found {len(critical_files)} potentially critical files in deletion list")
        for cf in critical_files[:5]:  # Show first 5
            logging.warning(f"Critical file: {cf}")
    
    return total_size_gb

def delete_files(files_to_delete, create_backup_first=False, force=False):
    """
    Deletes a list of files with comprehensive safety checks.
    """
    if not files_to_delete:
        logging.info("No files to delete")
        return
    
    try:
        # Safety validation
        if not force:
            total_size_gb = validate_deletion_safety(files_to_delete)
            logging.info(f"Deletion safety check passed: {len(files_to_delete)} files, {total_size_gb:.3f} GB")
        
        # Create backup if requested
        if create_backup_first:
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_dir = f"backup_{timestamp}"
            logging.info(f"Creating backup in {backup_dir}")
            create_backup(files_to_delete, backup_dir)
        
        # Verify all files before deletion
        verified_files = []
        for file_path in files_to_delete:
            if verify_file_integrity(file_path):
                verified_files.append(file_path)
            else:
                logging.warning(f"Skipping non-existent or inaccessible file: {file_path}")
        
        # Perform deletion
        successful_deletions = 0
        failed_deletions = 0
        
        for file_path in tqdm(verified_files, desc="Deleting files", unit="file"):
            try:
                os.remove(file_path)
                logging.info(f"Deleted: {file_path}")
                successful_deletions += 1
            except (OSError, IOError, PermissionError) as e:
                logging.error(f"Error deleting {file_path}: {e}")
                failed_deletions += 1
        
        print(f"Successfully deleted {successful_deletions} files")
        if failed_deletions > 0:
            print(f"Failed to delete {failed_deletions} files (see log)")
            
    except ValueError as e:
        logging.error(f"Safety check failed: {e}")
        print(f"SAFETY CHECK FAILED: {e}")
        print("Operation cancelled for your protection")
        return False
    
    return True

def find_large_files(files_list, size_threshold_mb=100):
    """
    Finds files larger than the specified threshold.
    """
    threshold_bytes = size_threshold_mb * 1024 * 1024
    return [f for f in files_list if f["size"] > threshold_bytes]

def auto_handle_duplicates(duplicates, keep_strategy="first"):
    """
    Automatically handles duplicates without user input.
    keep_strategy: "first", "newest", "oldest"
    """
    files_to_delete = []
    
    for group in duplicates:
        if keep_strategy == "first":
            files_to_delete.extend(group[1:])  # Keep first, delete rest
        elif keep_strategy == "newest":
            # Keep the newest file (latest modification time)
            files_with_mtime = []
            for file_path in group:
                try:
                    mtime = os.path.getmtime(file_path)
                    files_with_mtime.append((file_path, mtime))
                except OSError:
                    continue
            
            if files_with_mtime:
                files_with_mtime.sort(key=lambda x: x[1], reverse=True)
                # Keep the newest, delete the rest
                files_to_delete.extend([f[0] for f in files_with_mtime[1:]])
        elif keep_strategy == "oldest":
            # Keep the oldest file
            files_with_mtime = []
            for file_path in group:
                try:
                    mtime = os.path.getmtime(file_path)
                    files_with_mtime.append((file_path, mtime))
                except OSError:
                    continue
            
            if files_with_mtime:
                files_with_mtime.sort(key=lambda x: x[1])
                # Keep the oldest, delete the rest
                files_to_delete.extend([f[0] for f in files_with_mtime[1:]])
    
    return files_to_delete

def main():
    """
    Main function to run the optimization agent.
    """
    parser = argparse.ArgumentParser(description="PC Optimization Agent - Clean up duplicates and organize files")
    parser.add_argument("directory", nargs="?", default=".", help="Directory to scan (default: current directory)")
    parser.add_argument("--exclude", nargs="+", help="List of directory names to exclude from the scan")
    parser.add_argument("--auto-delete", action="store_true", help="Automatically delete duplicates without prompts")
    parser.add_argument("--keep-strategy", choices=["first", "newest", "oldest"], default="first", 
                       help="Strategy for keeping files when auto-deleting (default: first)")
    parser.add_argument("--backup", action="store_true", help="Create backups before deleting files")
    parser.add_argument("--large-files", type=int, default=100, metavar="MB", 
                       help="Report files larger than specified MB (default: 100)")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be deleted without actually deleting")
    parser.add_argument("--force", action="store_true", help="Override safety limits (USE WITH EXTREME CAUTION)")
    parser.add_argument("--max-delete-size", type=float, default=10.0, metavar="GB", 
                       help="Maximum total size to delete in GB (default: 10.0)")
    parser.add_argument("--max-delete-count", type=int, default=1000, metavar="N", 
                       help="Maximum number of files to delete (default: 1000)")
    
    args = parser.parse_args()
    
    # Set up logging
    log_file = setup_logging()
    print(f"Logging to: {log_file}")
    
    target_directory = args.directory

    if not os.path.isdir(target_directory):
        error_msg = f"Error: Directory not found at {target_directory}"
        logging.error(error_msg)
        print(error_msg)
        return

    # Safety check for protected directories
    if not is_safe_directory(target_directory):
        error_msg = f"ERROR: {target_directory} is a protected system directory!"
        logging.error(error_msg)
        print(f"{error_msg}")
        print("This directory is protected for system stability. Please choose a different directory.")
        return

    abs_path = os.path.abspath(target_directory)
    print(f"Scanning directory: {abs_path}")
    logging.info(f"Starting optimization scan of: {abs_path}")

    try:
        all_files = scan_directory(target_directory, args.exclude)
        print(f"Found {len(all_files)} files.")
    except ValueError as e:
        logging.error(f"Directory scan failed: {e}")
        print(f"{e}")
        return
    except Exception as e:
        logging.error(f"Unexpected error during scan: {e}")
        print(f"Unexpected error: {e}")
        return

    # Find and report large files
    large_files = find_large_files(all_files, args.large_files)
    if large_files:
        print(f"\nLarge files (>{args.large_files}MB):")
        for file_info in sorted(large_files, key=lambda x: x["size"], reverse=True)[:10]:
            size_mb = file_info["size"] / 1024 / 1024
            print(f"  - {file_info['path']} ({size_mb:.1f} MB)")

    # Find duplicates
    size_groups = group_files_by_size(all_files)
    duplicates = find_duplicate_files(size_groups)
    
    if duplicates:
        total_duplicate_size = sum(
            sum(os.path.getsize(fp) for fp in group[1:]) 
            for group in duplicates
        )
        print(f"\nFound {len(duplicates)} sets of duplicate files")
        print(f"Potential space savings: {total_duplicate_size / 1024 / 1024:.2f} MB")

        if args.auto_delete:
            files_to_delete = auto_handle_duplicates(duplicates, args.keep_strategy)
            
            # Apply max_delete_count limit if specified
            if args.max_delete_count and len(files_to_delete) > args.max_delete_count:
                files_to_delete = files_to_delete[:args.max_delete_count]
                print(f"\nLimited to first {len(files_to_delete)} files due to --max-delete-count limit")
            
            print(f"\nAuto-deleting {len(files_to_delete)} duplicate files using '{args.keep_strategy}' strategy...")
            
            if args.dry_run:
                print("DRY RUN - Files that would be deleted:")
                for file_path in files_to_delete:
                    print(f"  - {file_path}")
            else:
                delete_files(files_to_delete, args.backup)
        else:
            # Interactive mode
            files_to_delete = []
            for i, group in enumerate(duplicates, 1):
                print(f"\nDuplicate set {i}:")
                for j, file_path in enumerate(group):
                    size_mb = os.path.getsize(file_path) / 1024 / 1024
                    mtime = datetime.datetime.fromtimestamp(os.path.getmtime(file_path))
                    print(f"  {j + 1}: {file_path} ({size_mb:.1f} MB, modified: {mtime.strftime('%Y-%m-%d %H:%M')})")
                
                choice = input(f"Choose a file to keep (1-{len(group)}), or 's' to skip: ")
                if choice.lower() == 's':
                    continue
                
                try:
                    choice_index = int(choice) - 1
                    if 0 <= choice_index < len(group):
                        files_to_delete.extend(group[:choice_index] + group[choice_index+1:])
                    else:
                        print("Invalid choice. Skipping this set.")
                except ValueError:
                    print("Invalid input. Skipping this set.")

            if files_to_delete:
                if args.dry_run:
                    print(f"\nDRY RUN - Would delete {len(files_to_delete)} files:")
                    for file_path in files_to_delete:
                        print(f"  - {file_path}")
                else:
                    confirm = input(f"\nAbout to delete {len(files_to_delete)} files. Are you sure? (y/n): ")
                    if confirm.lower() == 'y':
                        delete_files(files_to_delete, args.backup)
                    else:
                        print("Deletion cancelled.")
    else:
        print("\nNo duplicate files found.")

    # Show file categories and statistics
    all_files = scan_directory(target_directory, args.exclude) # Rescan to get updated file list
    categories = categorize_files(all_files)
    print("\nFile Categories:")
    total_size = 0
    for category, files in sorted(categories.items()):
        category_size = sum(os.path.getsize(file_path) for file_path in files if os.path.exists(file_path))
        total_size += category_size
        print(f"  - {category}: {len(files)} files, {category_size / 1024 / 1024:.2f} MB")
    
    print(f"\nTotal scanned: {total_size / 1024 / 1024:.2f} MB")

    # Suggest cleanup actions
    temp_files = categories.get("Temporary/Junk", [])
    if temp_files:
        temp_size = sum(os.path.getsize(fp) for fp in temp_files if os.path.exists(fp))
        print(f"\nSuggestion: You have {len(temp_files)} temporary/junk files ({temp_size / 1024 / 1024:.2f} MB)")
        print("   Consider running with --auto-delete to clean them up")


if __name__ == "__main__":
    main()
