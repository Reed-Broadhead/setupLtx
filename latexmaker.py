#!/usr/bin/env python3
# PYTHON_ARGCOMPLETE_OK

import argparse
import shutil
from pathlib import Path

try:
    import argcomplete
except ImportError:
    argcomplete = None


templates_dir = Path(__file__).resolve().parent / "templates"
TEMPLATE_CHOICES = sorted(file.stem for file in templates_dir.glob("*.tex"))

#TEMPLATE_CHOICES = ["example", "blank"]


def build_parser():
    parser = argparse.ArgumentParser(
        description="Create a LaTeX file from a base template."
    )

    parser.add_argument(
        "-t",
        "--template",
        choices=TEMPLATE_CHOICES,
        default="main",
        help="Choose which LaTeX template to use.",
    )

    parser.add_argument(
        "-n",
        "--name",
        default="main",
        help="Name of the output .tex file, without the extension.",
    )

    return parser


def create_tex_file(name, template):
    current_dir = Path.cwd()

    output_file = current_dir / f"{name}.tex"
    template_file = templates_dir / f"{template}.tex"
    

    if output_file.exists():
        print(f"{output_file.name} already exists.")
        return

    if not template_file.exists():
        print(f"Template file not found: {template_file}")
        return

    shutil.copy(template_file, output_file)
    print(f"Created {output_file.name} using {template} template.")


def main():
    parser = build_parser()

    if argcomplete:
        argcomplete.autocomplete(parser)

    args = parser.parse_args()

    create_tex_file(args.name, args.template)


if __name__ == "__main__":
    main()
