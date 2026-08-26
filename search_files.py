import fnmatch
import os
import sys

images = ['*.jpg', '*.jpeg', '*.png', '*.tif', '*.tiff']
matches = []

search_root = sys.argv[1] if len(sys.argv) > 1 else "."
if not os.path.exists(search_root):
    print(f"Search root does not exist: {search_root}", file=sys.stderr)
    sys.exit(1)
if not os.path.isdir(search_root):
    print(f"Search root is not a directory: {search_root}", file=sys.stderr)
    sys.exit(1)


def report_walk_error(error):
    print(f"Error accessing {error.filename}: {error}", file=sys.stderr)


for root, dirnames, filenames in os.walk(search_root, onerror=report_walk_error):
    for extensions in images:
        for filename in fnmatch.filter(filenames, extensions):
            matches.append(os.path.join(root, filename))
for file in matches:
    print(file)