"""Create and run independent katas, list exercises, or test all exercises."""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parent
BUILD = ROOT / ".build" / "cpp"
TEMPLATES = ROOT / "templates"
JAVA_LIBS = ROOT / "build" / "libs"
LANGUAGES = {
    "cpp": (ROOT / "cpp", ".cpp"),
    "java": (ROOT / "java" / "net" / "atatat" / "java" / "katas", ".java"),
    "python": (ROOT / "python", ".py"),
}


def execute(*args: str) -> None:
    subprocess.run(args, cwd=ROOT, check=True)


def discover(language: str) -> dict[str, Path]:
    directory, suffix = LANGUAGES[language]
    return {
        path.relative_to(directory).with_suffix("").as_posix(): path
        for path in sorted(directory.glob(f"kyu[1-8]/*{suffix}"))
        if path.is_file()
    }


def resolve(language: str, kata: str) -> tuple[str, Path]:
    exercises = discover(language)
    if language == "java" and kata not in exercises:
        if re.fullmatch(r"kyu[1-8]/[a-z][a-z0-9_]*", kata):
            level, name = kata.split("/")
            kata = level + "/" + "".join(part.capitalize() for part in name.split("_"))
    if kata not in exercises:
        raise ValueError(f"Unknown {language} kata: {kata}. Use 'list {language}' to see choices.")
    return kata, exercises[kata]


def create_kata(language: str, kata: str) -> Path:
    directory, suffix = LANGUAGES[language]
    kata = kata.removesuffix(suffix)
    level, separator, name = kata.partition("/")
    if not separator or not re.fullmatch(r"kyu[1-8]", level):
        raise ValueError("Use a kata ID such as kyu8/even_or_odd (kyu1 through kyu8).")

    if language == "java":
        if re.fullmatch(r"[a-z][a-z0-9_]*", name):
            name = "".join(part.capitalize() for part in name.split("_"))
        if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", name):
            raise ValueError("Java kata names must be PascalCase or snake_case.")
    elif not re.fullmatch(r"[a-z][a-z0-9_]*", name):
        raise ValueError("C++ and Python kata names must be snake_case.")

    path = directory / level / f"{name}{suffix}"
    if not path.resolve().is_relative_to(ROOT):
        raise ValueError("The kata path must be inside the repository.")

    template_path = TEMPLATES / f"{language}{suffix}.tmpl"
    template = Template(template_path.read_text(encoding="utf-8"))
    content = template.substitute(level=level, class_name=name)

    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        # Exclusive creation protects existing solutions, even during concurrent runs.
        with path.open("x", encoding="utf-8", newline="\n") as file:
            file.write(content)
    except FileExistsError as error:
        raise ValueError(f"Kata already exists: {path.relative_to(ROOT).as_posix()}") from error

    return path


def configure_cpp() -> None:
    execute(
        "cmake", "-S", str(ROOT), "-B", str(BUILD),
        "-DCMAKE_BUILD_TYPE=Debug",
    )


def build_java() -> Path:
    gradle = shutil.which("gradle")
    if gradle is None:
        raise FileNotFoundError("Gradle is not on PATH. Install Gradle to run Java katas.")
    execute(gradle, "jar")

    # The application plugin builds a single JAR containing all kata classes.
    # Do not silently select a stale JAR after a project version change.
    jars = sorted(
        path for path in JAVA_LIBS.glob("kata-codewars-*.jar")
        if path.is_file() and not path.name.endswith(("-sources.jar", "-javadoc.jar"))
    )
    if len(jars) != 1:
        raise ValueError(
            f"Expected one kata-codewars JAR in {JAVA_LIBS}, found {len(jars)}. "
            "Try 'gradle clean jar'."
        )
    return jars[0]


def java_main_class(path: Path) -> str:
    # Java's declared package, not the physical source directory, determines
    # the fully qualified class name stored in the JAR.
    source = path.read_text(encoding="utf-8")
    package = re.search(
        r"(?m)^[ \t]*package\s+([A-Za-z_$][\w$]*(?:\.[A-Za-z_$][\w$]*)*)\s*;",
        source,
    )
    return f"{package.group(1)}.{path.stem}" if package else path.stem


def run(language: str, kata: str, path: Path, java_jar: Path | None = None) -> None:
    if language == "cpp":
        target = kata.replace("/", "_")
        execute("cmake", "--build", str(BUILD), "--config", "Debug", "--target", f"run_{target}")
    elif language == "java":
        if java_jar is None:
            java_jar = build_java()
        execute("java", "-ea", "-cp", str(java_jar), java_main_class(path))
    else:
        execute(sys.executable, str(path))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for language in LANGUAGES:
        command = commands.add_parser(language, help=f"Run a {language} kata")
        command.add_argument("kata", help="Path without extension, e.g. kyu8/even_or_odd")
    new_command = commands.add_parser("new", help="Create a minimal kata from a template")
    new_command.add_argument("language", choices=list(LANGUAGES))
    new_command.add_argument("kata", help="Path, e.g. kyu6/two_sum (extension optional)")
    for action in ("list", "test-all"):
        command = commands.add_parser(action, help=f"{action} exercises in one language or all")
        command.add_argument("language", nargs="?", choices=list(LANGUAGES))
    args = parser.parse_args()

    try:
        if args.command == "new":
            path = create_kata(args.language, args.kata)
            print(f"Created {path.relative_to(ROOT).as_posix()}")
            return 0
        if args.command in LANGUAGES:
            kata, path = resolve(args.command, args.kata)
            if args.command == "cpp":
                configure_cpp()
            run(args.command, kata, path)
        else:
            languages = [args.language] if args.language else LANGUAGES
            passed = 0
            failures = []
            for language in languages:
                exercises = discover(language)
                if args.command == "list":
                    for kata in exercises:
                        print(f"{language:6} {kata}")
                    continue
                if language == "cpp" and exercises:
                    try:
                        configure_cpp()
                    except (OSError, subprocess.CalledProcessError) as error:
                        failures.append(f"cpp configuration: {error}")
                        continue
                java_jar = None
                if language == "java" and exercises:
                    try:
                        java_jar = build_java()
                    except (OSError, ValueError, subprocess.CalledProcessError) as error:
                        failures.append(f"java build: {error}")
                        continue
                for kata, path in exercises.items():
                    print(f"Running {language}/{kata}", flush=True)
                    try:
                        run(language, kata, path, java_jar)
                        passed += 1
                    except (OSError, subprocess.CalledProcessError) as error:
                        failures.append(f"{language}/{kata}: {error}")
            if args.command == "test-all":
                print(f"{passed} passed; {len(failures)} failed")
                for failure in failures:
                    print(failure, file=sys.stderr)
                return int(bool(failures))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
