import sys
import os

def parse_conflict(file_path):
    """
    Scans a file for git conflict markers.
    """
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return

    with open(file_path, 'r') as f:
        lines = f.readlines()

    conflict_count = 0
    in_conflict = False
    
    print(f"--- Analyzing {file_path} ---")

    # for i, line in enumerate(lines):
    #     if line.startswith('<<<<<<<'):
    #         in_conflict = True
    #         conflict_count += 1
    #         print(f"[Line {i+1}] Conflict START found (Incoming Change)")
    #     elif line.startswith('======='):
    #         if in_conflict:
    #             print(f"[Line {i+1}] Divider found (Separator)")
    #     elif line.startswith('>>>>>>>'):
    #         if in_conflict:
    #             in_conflict = False
    #             print(f"[Line {i+1}] Conflict END found (Current Change)")
    for i, line in enumerate(lines):
        # .strip() removes invisible spaces from the start/end of the line
        clean_line = line.strip() 
        
        if clean_line.startswith('<<<<<<<'):
            in_conflict = True
            conflict_count += 1
            print(f"[Line {i+1}] Conflict START found (Incoming Change)")
        elif clean_line.startswith('======='):
            if in_conflict:
                print(f"[Line {i+1}] Divider found (Separator)")
        elif clean_line.startswith('>>>>>>>'):
            if in_conflict:
                in_conflict = False
                print(f"[Line {i+1}] Conflict END found (Current Change)")

    print(f"Total Conflicts Found: {conflict_count}")
    return conflict_count

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python conflict_resolver.py <file_path>")
    else:
        parse_conflict(sys.argv[1])