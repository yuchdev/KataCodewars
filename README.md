# KataCodewars

Kata from Codewars in C++23, Java and Python. Every exercise is a standalone
source file containing the solution, self-tests and an executable entry point.
The links in the source files identify the original Codewars exercises; the
implementations and local test code are independent.

## Layout

```text
KataCodewars/
├── CMakeLists.txt
├── build.gradle
├── settings.gradle
├── run_kata.py
├── templates/
│   ├── cpp.cpp.tmpl
│   ├── java.java.tmpl
│   └── python.py.tmpl
├── cpp/
│   ├── kyu8/
│   │   └── *.cpp
│   └── kyu7/
│       └── *.cpp
├── java/
│   └── net/atatat/java/katas/
│       ├── kyu8/
│       │   └── *.java
│       └── kyu7/
│           └── *.java
└── python/
    ├── pyproject.toml
    ├── kyu8/
    │   └── *.py
    └── kyu7/
        └── *.py
```

Add directories as needed for kyu levels 8 through 1.

## Prerequisites

- Python 3.10+ for the universal launcher and Python exercises.
- CMake 3.20+ and a C++23-capable compiler/toolchain for C++.
- A JDK compatible with your installed Gradle version, and both `gradle` and
  `java` on PATH (configure `JAVA_HOME` if needed). The launcher uses the local
  Gradle installation, not the Gradle wrapper.

No third-party language libraries are needed. On Windows, replace `python3`
with `py -3` if necessary.

## Run one kata

From the repository root, including the terminal in CLion or IntelliJ IDEA:

```sh
python3 run_kata.py cpp kyu8/even_or_odd
python3 run_kata.py java kyu8/EvenOrOdd
python3 run_kata.py python kyu8/even_or_odd
```

The launcher also accepts Java kata IDs in snake_case, e.g.
`python3 run_kata.py java kyu8/even_or_odd`.

The C++ command configures CMake into `.build/cpp`, compiles the chosen target
and runs it. For Java, the launcher runs `gradle jar` at the repository root,
selects the project JAR in `build/libs/`, then executes the selected class with
`java -ea -cp`. The JAR contains every compiled Java kata; it does not need a
`Main-Class` manifest. The class name is derived from the source file's declared
package and filename, not its directory path. `test-all java` builds the JAR
once and runs every Java exercise against it. Python runs its file directly.
A failing test returns a nonzero exit status, even with optimizations enabled.

More commands:

```sh
python3 run_kata.py list
python3 run_kata.py list cpp
python3 run_kata.py test-all java
python3 run_kata.py test-all
```

## IDEs

- **CLion:** Open the repository root as a CMake project. Each C++ kata has an
  executable target (e.g. `kyu8_even_or_odd`) that can be run or debugged
  independently. CMake discovers new kata files automatically on reconfigure.
- **IntelliJ IDEA:** Open the repository root as a Gradle project using
  `build.gradle`. Select your installed Gradle distribution and a compatible
  JDK, then run/debug the `main` method in any Java exercise or use the
  universal launcher from the repository root.
- **Python:** Run the file directly using PyCharm or an IDEA Python plugin,
  or use the launcher in either IDE's terminal.

Native commands without the launcher:

```sh
cmake -S . -B .build/cpp
cmake --build .build/cpp --target run_kyu8_even_or_odd
cmake --build .build/cpp
ctest --test-dir .build/cpp -C Debug --output-on-failure

gradle jar
java -ea -cp build/libs/kata-codewars-0.1.0.jar katas.kyu8.EvenOrOdd

python3 python/kyu8/even_or_odd.py
```

When using a multi-configuration CMake generator, add `--config Debug`
to the CMake build commands.

The native Java command uses the current Gradle project name and version.
If you change the version and leave multiple JARs in `build/libs/`, run
`gradle clean jar` to remove obsolete artifacts before using the launcher.

## Adding a kata

Generate an empty, runnable kata with the launcher:

```sh
python3 run_kata.py new cpp kyu6/two_sum
python3 run_kata.py new java kyu6/TwoSum
python3 run_kata.py new python kyu6/two_sum
```

This creates the appropriate source directory if needed. You can optionally
include the language-specific file extension, and Java also accepts snake_case
(e.g. `kyu6/two_sum`) and converts it to PascalCase. Existing files are never
overwritten. The Java class name and package are derived from the kata ID,
and the file is created under `java/net/atatat/java/katas/`.

The templates in `templates/` contain only the entry point; customize them to
change future scaffolds. Add your solution and self-tests before relying on
`test-all` (an empty scaffold is runnable, but does not yet test a solution).

For manual creation:

1. Choose its difficulty and create the relevant `kyu1`–`kyu8` directory.
2. Use `snake_case.cpp` or `snake_case.py` for C++/Python, and
   `PascalCase.java` for Java in `java/net/atatat/java/katas/kyuN/`, retaining
   the current `katas.kyuN` package declaration.
3. Include the title, difficulty and original Codewars URL as a comment,
   then the solution and self-tests in the same file.
4. Add a `main()` (C++), `public static void main(String[] args)` (Java)
   or `if __name__ == "__main__":` block (Python).
5. Run the new exercise with the launcher. No manifest or per-kata build
   file is needed.

The local tests intentionally use explicit checks and exceptions rather than
language assertions that can be disabled. Submit only the solution in the
format required by Codewars, not the standalone entry point or local tests.

## License

See [LICENSE](LICENSE).
