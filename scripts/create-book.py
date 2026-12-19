from pathlib import Path
import argparse
import os
import re
import shutil
import subprocess
import tempfile

import yaml

# ============================================================
# Project configuration
# ============================================================

# Languages to be generated.
LANGUAGES = ["pt-BR", "es", "en", "it"]

# Project directories.
PROJECT_DIR = Path(__file__).resolve().parent.parent
BOOKS_DIR = PROJECT_DIR / "opera-canonica" / "codex-existentiae"

# Output filename prefix.
PROJECT_NAME = "codex-existentiae"

# PDF page size. It matches the 1410x2250 px cover proportion,
# so the cover fills the page without distortion.
PAGE_WIDTH = "14cm"
PAGE_HEIGHT = "22.34cm"

# Books and their chapters, in publication order.
# Each chapter is a directory containing a language-specific Markdown file.
BOOKS = {
    "01-de-natura-existentiae": [
        "introduction",
        "01-on-the-origin-of-the-great-questions",
        "02-of-the-two-great-interpretations-of-existence",
        "03-on-existence-and-the-logos",
        "04-on-the-dominium-of-existence",
        "05-on-the-fundamental-principles-of-arcania",
        "06-on-the-relations-between-arcania-and-the-other-dominium",
        "07-on-the-cosmography-of-arcania",
        "08-on-the-geography-of-arcania",
        "09-on-the-beings-of-arcania",
        "10-on-destiny-and-the-veil-of-death",
        "conclusion",
    ],
    "02-de-origine-creationis": [
        "introduction",
        "01-the-first-age-the-primordial-age",
        "02-second-age-the-age-of-the-immortals",
        "03-third-age-the-age-of-kings",
        "04-fourth-age-the-age-of-mages",
        "conclusion",
    ],
    "03-ars-magica": [
        "introduction",
        "01-on-the-nature-of-mana",
        "02-on-vigor",
        "03-on-arcane-will",
        "04-on-memory-and-the-arcane-legacy",
        "05-on-true-names",
        "06-on-the-auxiliary-arts-and-arcane-internalization",
        "07-on-the-limitations-of-magic",
        "conclusion",
    ],
    "04-de-societate-arcana": [
        "introduction",
        "01-on-archmages-and-their-professions",
        "02-on-traditions-and-schools",
        "03-on-the-arcane-houses",
        "04-on-the-arcane-cities-and-their-peace",
        "05-on-contracts-oaths-and-justice",
        "06-on-arcane-societies",
        "07-on-the-duties-and-customs-of-the-arcane-community",
        "conclusion",
    ],
}


# ============================================================
# Configuration helpers
# ============================================================

def get_language_paths(book, language):
    """Build all file paths for a language edition of a book."""
    book_dir = BOOKS_DIR / book
    output_dir = book_dir / "output"

    return {
        "metadata": book_dir / "metadata" / f"{language}.yaml",
        "cover": book_dir / "cover" / f"{language}.jpg",
        "pdf": output_dir / f"{PROJECT_NAME}-{book}-{language}.pdf",
        "epub": output_dir / f"{PROJECT_NAME}-{book}-{language}.epub",
    }


def check_dependencies():
    """Check whether required external tools are installed."""
    required_tools = ["pandoc", "xelatex"]

    for tool in required_tools:
        if shutil.which(tool) is None:
            raise RuntimeError(
                f"Required tool '{tool}' was not found in PATH."
            )


def load_metadata(metadata_file):
    """Load and validate book metadata."""
    if not metadata_file.is_file():
        raise FileNotFoundError(
            f"Metadata file not found: {metadata_file}"
        )

    with metadata_file.open("r", encoding="utf-8") as file:
        metadata = yaml.safe_load(file)

    if not isinstance(metadata, dict):
        raise ValueError(
            f"Invalid metadata file: {metadata_file}"
        )

    return metadata


def get_cover_path(metadata, book, language):
    """Resolve and validate the cover image path."""
    cover_value = metadata.get(
        "cover-image",
        f"cover/{language}.jpg"
    )

    cover_path = (BOOKS_DIR / book / cover_value).resolve()

    if not cover_path.is_file():
        raise FileNotFoundError(
            f"Cover image not found: {cover_path}"
        )

    return cover_path


def get_chapter_paths(book, language):
    """Resolve chapter Markdown files in publication order."""

    filename_by_language = {
        "pt-BR": "README.pt-BR.md",
        "en": "README.md",
        "es": "README.es.md",
        "it": "README.it.md",
    }

    if language not in filename_by_language:
        raise ValueError(f"Unsupported language: {language}")

    chapter_paths = []

    for chapter in BOOKS[book]:
        chapter_path = (
            BOOKS_DIR / book / chapter / filename_by_language[language]
        ).resolve()

        # Prevent chapter paths from escaping the project directory.
        if PROJECT_DIR not in chapter_path.parents:
            raise ValueError(f"Invalid chapter path: {chapter_path}")

        if not chapter_path.is_file():
            raise FileNotFoundError(
                f"Chapter file not found: {chapter_path}"
            )

        chapter_paths.append(chapter_path)

    if not chapter_paths:
        raise ValueError("No chapters configured.")

    return chapter_paths


# ============================================================
# Markdown and resource helpers
# ============================================================

def build_resource_path(chapter_paths):
    """Build the resource search path for local images and assets."""
    resource_dirs = {PROJECT_DIR}

    for chapter_path in chapter_paths:
        resource_dirs.add(chapter_path.parent)

    return os.pathsep.join(
        str(path) for path in sorted(resource_dirs)
    )


def remove_language_table(content):
    """Remove the language navigation table placed before the chapter title."""
    lines = content.splitlines()

    for index, line in enumerate(lines):
        if line.startswith("# "):
            header = [
                item for item in lines[:index]
                if not item.lstrip("\ufeff").startswith("|")
            ]
            return "\n".join(header + lines[index:]).strip()

    raise ValueError("Chapter title not found.")


def create_combined_markdown(chapter_paths, destination, add_page_breaks):
    """Combine chapters while preserving the configured order."""
    with destination.open("w", encoding="utf-8") as output_file:
        for index, chapter_path in enumerate(chapter_paths):

            if index > 0 and add_page_breaks:
                # Insert a page break before each new chapter in the PDF.
                output_file.write("\n\\newpage\n\n")
            else:
                output_file.write("\n\n")

            chapter_content = chapter_path.read_text(
                encoding="utf-8"
            )

            output_file.write(remove_language_table(chapter_content))
            output_file.write("\n\n")


def escape_latex_path(path):
    """Escape special characters in a LaTeX file path."""
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
    }

    return "".join(
        replacements.get(character, character)
        for character in path
    )

def create_pdf_header(cover_path, destination):
    """Create a LaTeX header for the PDF cover and page layout."""
    cover_relative_path = cover_path.relative_to(
        PROJECT_DIR
    ).as_posix()

    cover_relative_path = escape_latex_path(
        cover_relative_path
    )

    latex_header = rf"""
\usepackage{{graphicx}}
\usepackage{{eso-pic}}
\usepackage{{etoolbox}}
\usepackage{{geometry}}
\geometry{{
    paperwidth={PAGE_WIDTH},
    paperheight={PAGE_HEIGHT},
    top=2cm,
    bottom=2cm,
    inner=2cm,
    outer=1.8cm
}}

% Insert the cover as the background of the first page.
\AtBeginDocument{{
    \thispagestyle{{empty}}
    \AddToShipoutPictureBG*{{%
        \AtPageLowerLeft{{%
            \includegraphics[
                width=\paperwidth,
                height=\paperheight
            ]{{{cover_relative_path}}}%
        }}%
    }}
    \null
    \clearpage
    \ClearShipoutPictureBG
    \let\maketitle\relax
}}

% Start the introduction on a new page after the table of contents.
\apptocmd{{\tableofcontents}}{{\clearpage}}{{}}{{}}
"""

    destination.write_text(
        latex_header,
        encoding="utf-8"
    )


# ============================================================
# PDF generation
# ============================================================

def build_pdf(metadata_file, chapter_paths, cover_path, output_file):
    """Generate the PDF edition."""
    with tempfile.TemporaryDirectory(
        dir=output_file.parent,
        prefix="pdf-"
    ) as temp_dir:

        temp_path = Path(temp_dir)
        combined_file = temp_path / "book.md"
        header_file = temp_path / "cover-header.tex"

        create_combined_markdown(
            chapter_paths,
            combined_file,
            add_page_breaks=True,
        )

        create_pdf_header(
            cover_path,
            header_file,
        )

        resource_path = build_resource_path(chapter_paths)

        command = [
            "pandoc",
            str(combined_file),
            "--from=markdown",
            "--standalone",
            f"--metadata-file={metadata_file}",
            "--toc",
            "--toc-depth=2",
            "--pdf-engine=xelatex",
            f"--include-in-header={header_file}",
            f"--resource-path={resource_path}",
            f"--output={output_file}",
        ]

        subprocess.run(
            command,
            cwd=PROJECT_DIR,
            check=True,
        )

    print(f"PDF generated: {output_file}")


# ============================================================
# EPUB generation
# ============================================================

def build_epub(metadata_file, chapter_paths, cover_path, output_file):
    """Generate the EPUB edition."""
    with tempfile.TemporaryDirectory(
        dir=output_file.parent,
        prefix="epub-"
    ) as temp_dir:

        combined_file = Path(temp_dir) / "book.md"

        # EPUB is reflowable, so fixed page breaks are not inserted.
        create_combined_markdown(
            chapter_paths,
            combined_file,
            add_page_breaks=False,
        )

        resource_path = build_resource_path(chapter_paths)

        command = [
            "pandoc",
            str(combined_file),
            "--from=markdown",
            "--standalone",
            f"--metadata-file={metadata_file}",
            "--toc",
            "--toc-depth=2",
            "--split-level=1",
            f"--epub-cover-image={cover_path}",
            f"--resource-path={resource_path}",
            f"--output={output_file}",
        ]

        subprocess.run(
            command,
            cwd=PROJECT_DIR,
            check=True,
        )

    print(f"EPUB generated: {output_file}")


# ============================================================
# Book generation
# ============================================================

def build_language_edition(book, language):
    """Generate PDF and EPUB files for one language edition of a book."""
    print(f"\nBuilding book edition: {book} ({language})")

    paths = get_language_paths(book, language)

    paths["pdf"].parent.mkdir(parents=True, exist_ok=True)

    metadata = load_metadata(paths["metadata"])
    cover_path = get_cover_path(metadata, book, language)
    chapter_paths = get_chapter_paths(book, language)

    print(f"Found {len(chapter_paths)} chapters:")

    for chapter_path in chapter_paths:
        print(f"  - {chapter_path.relative_to(PROJECT_DIR)}")

    build_pdf(
        paths["metadata"],
        chapter_paths,
        cover_path,
        paths["pdf"],
    )

    build_epub(
        paths["metadata"],
        chapter_paths,
        cover_path,
        paths["epub"],
    )


def parse_arguments():
    """Read the optional book and language filters."""
    parser = argparse.ArgumentParser(
        description="Generate the PDF and EPUB editions of the Codex Existentiae."
    )
    parser.add_argument(
        "--book",
        nargs="+",
        choices=list(BOOKS),
        default=list(BOOKS),
        help="Books to generate (default: all).",
    )
    parser.add_argument(
        "--lang",
        nargs="+",
        choices=LANGUAGES,
        default=LANGUAGES,
        help="Languages to generate (default: all).",
    )

    return parser.parse_args()


def main():
    """Generate the selected book editions."""
    arguments = parse_arguments()

    check_dependencies()

    for book in arguments.book:
        for language in arguments.lang:
            build_language_edition(book, language)

    print("\nBook generation completed.")


if __name__ == "__main__":
    main()
