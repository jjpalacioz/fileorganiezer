"""
File Organizer
==============
Automatically organizes files in a directory by type:
PDFs, Images, Videos, and Documents.

Usage:
    python main.py                      # organizes the current directory
    python main.py /path/to/directory   # organizes a specific directory
"""

import os
import shutil
import sys
import logging

# ---------------------------------------------------------------------------
# Configuration – edit these mappings to add or change categories
# ---------------------------------------------------------------------------

# Maps a destination folder name to the file extensions it should contain.
FILE_CATEGORIES = {
    "PDFs": [".pdf"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg", ".webp"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv", ".wmv", ".flv", ".webm"],
    "Documents": [".doc", ".docx", ".odt", ".xls", ".xlsx", ".ods",
                  ".ppt", ".pptx", ".txt", ".csv", ".rtf"],
}

# ---------------------------------------------------------------------------
# Logging setup
# ---------------------------------------------------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Helper functions
# ---------------------------------------------------------------------------

def build_extension_map(categories: dict) -> dict:
    """
    Invert FILE_CATEGORIES so we can look up a category by extension quickly.

    Example:
        {'.pdf': 'PDFs', '.jpg': 'Images', ...}
    """
    ext_map = {}
    for folder, extensions in categories.items():
        for ext in extensions:
            ext_map[ext.lower()] = folder
    return ext_map


def ensure_folder(path: str) -> None:
    """
    Create *path* (and any intermediate directories) if it does not exist.
    Raises OSError if the directory cannot be created.
    """
    if not os.path.exists(path):
        os.makedirs(path)
        logger.info("Created folder: %s", path)


def get_unique_destination(destination: str) -> str:
    """
    If *destination* already exists, append a counter suffix so we never
    silently overwrite a file.

    Example:
        report.pdf  ->  report_1.pdf  ->  report_2.pdf  ...
    """
    if not os.path.exists(destination):
        return destination

    base, ext = os.path.splitext(destination)
    counter = 1
    while os.path.exists(f"{base}_{counter}{ext}"):
        counter += 1
    return f"{base}_{counter}{ext}"


def organize_directory(target_dir: str) -> dict:
    """
    Scan *target_dir* and move every recognized file into its category
    sub-folder.  Unrecognized files are left untouched.

    Returns a summary dict  {category: [filenames moved]}.
    """
    # Validate that the target directory actually exists
    if not os.path.isdir(target_dir):
        raise FileNotFoundError(
            f"Target directory not found: '{target_dir}'"
        )

    ext_map = build_extension_map(FILE_CATEGORIES)
    summary: dict = {cat: [] for cat in FILE_CATEGORIES}
    summary["Skipped"] = []

    logger.info("Scanning directory: %s", os.path.abspath(target_dir))

    # Iterate over every entry in the target directory (non-recursive)
    for filename in os.listdir(target_dir):
        file_path = os.path.join(target_dir, filename)

        # Skip sub-directories (including the category folders we create)
        if os.path.isdir(file_path):
            continue

        # Skip hidden files (e.g. .DS_Store on macOS)
        if filename.startswith("."):
            continue

        # Skip this script itself so we don't accidentally move it
        if os.path.abspath(file_path) == os.path.abspath(__file__):
            continue

        _, ext = os.path.splitext(filename)
        category = ext_map.get(ext.lower())

        if category is None:
            # Extension not recognized – leave the file in place
            summary["Skipped"].append(filename)
            logger.debug("Skipped (unknown type): %s", filename)
            continue

        # Make sure the destination folder exists
        dest_folder = os.path.join(target_dir, category)
        ensure_folder(dest_folder)

        # Build a unique destination path to avoid overwrites
        dest_path = get_unique_destination(os.path.join(dest_folder, filename))

        try:
            shutil.move(file_path, dest_path)
            summary[category].append(filename)
            logger.info("Moved %-30s  ->  %s/", filename, category)
        except (OSError, shutil.Error) as exc:
            logger.error("Could not move '%s': %s", filename, exc)

    return summary


def print_summary(summary: dict) -> None:
    """Print a human-readable report of what was moved."""
    print("\n" + "=" * 50)
    print("  ORGANIZATION SUMMARY")
    print("=" * 50)
    for category, files in summary.items():
        if files:
            print(f"\n📁  {category} ({len(files)} file(s))")
            for f in files:
                print(f"    • {f}")
    print("\n" + "=" * 50 + "\n")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    """
    Parse command-line arguments and run the organizer.

    If a directory path is provided as the first argument, that directory is
    organized.  Otherwise the current working directory is used.
    """
    if len(sys.argv) > 1:
        target = sys.argv[1]
    else:
        target = os.getcwd()
        logger.info("No directory specified – using current directory.")

    try:
        summary = organize_directory(target)
        print_summary(summary)
    except FileNotFoundError as exc:
        logger.error("%s", exc)
        sys.exit(1)
    except PermissionError as exc:
        logger.error("Permission denied: %s", exc)
        sys.exit(1)


if __name__ == "__main__":
    main()
