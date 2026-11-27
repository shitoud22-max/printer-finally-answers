#!/usr/bin/env python3
"""
The Printer Finally Answers - Make.fun Bounty Entrant

Generates a single funny line in the voice of an office printer.
Writes it to output/entry.txt (or MAKEFUN_OUTPUT_DIR if set).
No README or LICENSE overwritten when running.
"""

import os
import shutil

# A cleaner, punchier printer comeback
PRINTER_LINE = "My paper jam is metaphorical: I'm not stuck, you just stopped loading me."

def main():
    # Get output directory (default to 'output')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', 'output')
    
    # Create directory if needed
    os.makedirs(output_dir, exist_ok=True)
    
    # Copy the entry line to the output file
    entry_path = os.path.join(output_dir, 'entry.txt')
    with open(entry_path, 'w', encoding='utf-8') as f:
        f.write(PRINTER_LINE)
    
    print("Wrote entry (%d chars): %r" % (len(PRINTER_LINE), PRINTER_LINE))
    print("Path: %s" % entry_path)

if __name__ == '__main__':
    main()
