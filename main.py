import argparse
import os
import shutil
from pathlib import Path


def batches(source_folder, size):
    if size < 1:
        raise ValueError("Batch size must be positive")
    word_exts = [".doc", ".docx", ".docm"]
    pdf_exts = [".pdf"]
    valid_exts = word_exts + pdf_exts
    all_files = [f for f in os.listdir(source_folder)
                 if (source_folder / f).is_file() and not (source_folder / f).is_symlink()
                    and os.path.splitext(f)[1].lower() in valid_exts]

    # Group files by their base name (name without extension)
    group_dict = {}
    for f in all_files:
        base, ext = os.path.splitext(f)
        if base not in group_dict:
            group_dict[base] = []
        group_dict[base].append(f)

    groups = [sorted(group_dict[key]) for key in sorted(group_dict)]
    for i in range(0, len(groups), size):
        yield [name for group in groups[i:i + size] for name in group]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Keep related documents together")
    parser.add_argument("source", type=Path)
    parser.add_argument("--size", type=int, default=10)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    plan = list(batches(args.source, args.size))
    if args.output:
        args.output.mkdir()
    for index, names in enumerate(plan, 1):
        label = f"batch-{index:03d}"
        print(label, *names)
        if args.output:
            folder = args.output / label
            folder.mkdir()
            for name in names:
                shutil.copy2(args.source / name, folder / name)
