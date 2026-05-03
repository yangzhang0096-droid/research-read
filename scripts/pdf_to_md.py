"""PDF → Markdown using pymupdf4llm. CLI entry for the pdf-to-markdown skill."""
import argparse
import sys
from pathlib import Path

try:
    import pymupdf4llm
except ImportError:
    print("ERROR: pymupdf4llm not installed. Run: pip install -r requirements.txt", file=sys.stderr)
    sys.exit(1)


def convert(pdf_path: Path, out_dir: Path) -> tuple[Path, int]:
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = pdf_path.stem
    image_dir = out_dir / f"{stem}_images"
    image_dir.mkdir(exist_ok=True)

    md_text = pymupdf4llm.to_markdown(
        str(pdf_path),
        write_images=True,
        image_path=str(image_dir),
        image_format="png",
    )

    md_path = out_dir / f"{stem}.md"
    md_path.write_text(md_text, encoding="utf-8")

    image_count = sum(1 for _ in image_dir.glob("*.png"))
    return md_path, image_count


def main():
    ap = argparse.ArgumentParser(description="Convert a PDF to Markdown using pymupdf4llm.")
    ap.add_argument("pdf", type=Path, help="Path to input PDF")
    ap.add_argument("--output-dir", type=Path, default=Path("data/markdown"),
                    help="Output directory (default: data/markdown)")
    args = ap.parse_args()

    if not args.pdf.exists():
        print(f"ERROR: File not found: {args.pdf}", file=sys.stderr)
        sys.exit(1)
    if args.pdf.suffix.lower() != ".pdf":
        print(f"WARN: Input does not have .pdf extension: {args.pdf}", file=sys.stderr)

    md_path, n_images = convert(args.pdf, args.output_dir)
    md_size_kb = md_path.stat().st_size / 1024
    md_lines = md_path.read_text(encoding="utf-8").count("\n")

    print(f"OK")
    print(f"  output: {md_path}")
    print(f"  size:   {md_size_kb:.1f} KB ({md_lines} lines)")
    print(f"  images: {n_images} extracted into {md_path.with_suffix('').name}_images/")


if __name__ == "__main__":
    main()
