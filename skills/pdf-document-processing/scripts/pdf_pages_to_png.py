#!/usr/bin/env python3
"""Render each page of a PDF to PNG using macOS PDFKit via PyObjC.

Use this after WeasyPrint (or any HTML→PDF tool) to verify that content
fits each page without overflow, cut-off text, or footer collisions.

Requires PyObjC. On macOS:
    /opt/homebrew/bin/python3 -c "from Quartz import PDFDocument"  # check
If not available:
    brew install python-pyobjc
    # or use the system /opt/homebrew/bin/python3 (Homebrew python ships PyObjC)

Usage:
    python3 pdf_pages_to_png.py input.pdf [output_dir] [--dpi 150]

Default output: ./pages/page-NN.png
"""
import sys
import os
import argparse
from Quartz import PDFDocument, NSURL, NSImage
from AppKit import NSBitmapImageRep, NSBitmapImageFileTypePNG


def render_pages(pdf_path, out_dir, dpi):
    os.makedirs(out_dir, exist_ok=True)
    url = NSURL.fileURLWithPath_(os.path.abspath(pdf_path))
    doc = PDFDocument.alloc().initWithURL_(url)
    if doc is None:
        print(f"ERROR: could not open PDF at {pdf_path}")
        sys.exit(1)
    page_count = doc.pageCount()
    print(f"PDF has {page_count} pages (rendering at {dpi} DPI)")

    scale = dpi / 72.0
    # A4 = 595 x 842 pts; PDFKit will scale to the box you request
    pixel_w = int(595 * scale)
    pixel_h = int(842 * scale)

    for i in range(page_count):
        page = doc.pageAtIndex_(i)
        # imageOfSize_forBox_withOptions_:
        #   size: target pixel size
        #   box: 0 = MediaBox (full page including any bleed)
        #   options: None uses defaults
        img = page.imageOfSize_forBox_withOptions_(
            (pixel_w, pixel_h), 0, None
        )
        if img is None:
            print(f"  page {i+1}: FAILED to render")
            continue
        tiff = img.TIFFRepresentation()
        rep = NSBitmapImageRep.imageRepWithData_(tiff)
        png_data = rep.representationUsingType_properties_(
            NSBitmapImageFileTypePNG, None
        )
        out_path = os.path.join(out_dir, f"page-{i+1:02d}.png")
        png_data.writeToFile_atomically_(out_path, True)
        size_kb = os.path.getsize(out_path) // 1024
        print(f"  page {i+1:2d}: {out_path} ({size_kb} KB)")

    print(f"Done — {page_count} pages rendered to {out_dir}/")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("pdf", help="Path to input PDF")
    parser.add_argument("out_dir", nargs="?", default="pages",
                        help="Output directory for PNGs (default: pages)")
    parser.add_argument("--dpi", type=int, default=150,
                        help="Render DPI (default: 150)")
    args = parser.parse_args()
    render_pages(args.pdf, args.out_dir, args.dpi)


if __name__ == "__main__":
    main()