#!/usr/bin/env python3
import argparse
import json
import os
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

MASTER_PROMPT_FILE = Path(__file__).resolve().parent.parent / "master-prompt.md"
DEFAULT_OUTPUT_DIRECTORY = Path.home() / "Pictures" / "pestlande-concept-art"
STYLE_SEED_WIKI_PATH = "/api/files/01a1412a-e02a-701c-b255-7a80f6d9f004/Dl990SfA7yEe.jpg"
STYLE_SEED_FILE = Path.home() / ".cache" / "pestlande-concept-art" / "style-seed.jpg"
GENERATION_TIMEOUT_SECONDS = 900


def build_prompt(master_prompt, description, reference_count):
    sections = [
        "Generate exactly one image with your built-in image generation tool. "
        "Do not write or run code, and do not create the image any other way.",
        master_prompt.strip(),
        "The first attached image is the style reference. Copy its linework, washes, paper and lettering, "
        "but none of its subject, costume or text.",
        f"Subject of this image:\n{description.strip()}",
    ]
    if reference_count:
        sections.append(
            "The further attached images are references for the subject. "
            "Keep the art style defined above unless the subject says otherwise."
        )
    return "\n\n".join(sections)


def build_command(codex_executable, references):
    command = [codex_executable, "exec", "--json", "--skip-git-repo-check", "--sandbox", "read-only"]
    for reference in references:
        command.append(f"--image={reference}")
    return command + ["-"]


def find_thread_id(event_lines):
    for line in event_lines.splitlines():
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if isinstance(event, dict) and event.get("type") == "thread.started":
            return event.get("thread_id")
    return None


def codex_home():
    return Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")


def newest_image(image_directory):
    images = sorted(image_directory.glob("*.png"), key=lambda image: image.stat().st_mtime)
    return images[-1] if images else None


def generate(description, references, output_directory, style_seed):
    codex_executable = shutil.which("codex")
    if not codex_executable:
        sys.exit("Codex CLI not found. Install it and run `codex login`.")
    if not style_seed.is_file():
        sys.exit(
            f"Style seed missing. Download {STYLE_SEED_WIKI_PATH} with the notes tool "
            f"docmost_download_image and save it as {style_seed}"
        )
    missing_references = [str(reference) for reference in references if not reference.is_file()]
    if missing_references:
        sys.exit(f"Reference image not found: {', '.join(missing_references)}")

    prompt = build_prompt(MASTER_PROMPT_FILE.read_text(encoding="utf-8"), description, len(references))
    output_directory.mkdir(parents=True, exist_ok=True)
    try:
        run = subprocess.run(
            build_command(codex_executable, [image.resolve() for image in [style_seed, *references]]),
            input=prompt,
            capture_output=True,
            text=True,
            encoding="utf-8",
            cwd=output_directory,
            timeout=GENERATION_TIMEOUT_SECONDS,
        )
    except subprocess.TimeoutExpired:
        sys.exit(f"Codex did not finish within {GENERATION_TIMEOUT_SECONDS} seconds.")

    thread_id = find_thread_id(run.stdout)
    image = newest_image(codex_home() / "generated_images" / thread_id) if thread_id else None
    if not image:
        sys.exit(f"Codex returned no image (exit code {run.returncode}).\n{run.stdout[-2000:]}\n{run.stderr[-2000:]}")

    target = output_directory / f"concept-{datetime.now():%Y%m%d-%H%M%S-%f}.png"
    shutil.copyfile(image, target)
    return target


def main():
    parser = argparse.ArgumentParser(description="Generate Pestlande concept art through Codex.")
    parser.add_argument("description", help="What the image shows")
    parser.add_argument("--reference", action="append", default=[], type=Path, help="Reference image, repeatable")
    parser.add_argument("--output-directory", default=DEFAULT_OUTPUT_DIRECTORY, type=Path)
    parser.add_argument("--style-seed", default=STYLE_SEED_FILE, type=Path)
    arguments = parser.parse_args()
    if not arguments.description.strip():
        parser.error("description must not be empty")
    print(generate(arguments.description, arguments.reference, arguments.output_directory, arguments.style_seed))


if __name__ == "__main__":
    main()
