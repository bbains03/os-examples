# OS Examples

30 hands-on Python examples demonstrating operating system
interaction, filesystem management, and automation.

## Getting Started

Install uv and run `uv sync` from the project root.

## Packages Used

| Package | Purpose |
|---|---|
| os | Built-in Python module for interacting with the operating system, files, directories, paths, and environment variables. |

## Beginner Examples (01–10)

| Example | Function | Purpose |
|---|---|---|
| 01 | os.getcwd() | Get the current working directory |
| 02 | os.listdir() | List directory contents |
| 03 | os.path.exists() | Check whether a path exists |
| 04 | os.path.join() | Combine path components |
| 05 | os.path.abspath() | Resolve an absolute path |
| 06 | os.path.basename() | Extract a filename |
| 07 | os.path.dirname() | Extract the parent directory |
| 08 | os.path.splitext() | Separate a filename and extension |
| 09 | os.path.isfile(), os.path.isdir() | Distinguish files from directories |
| 10 | os.makedirs() | Create nested directories |

## Intermediate Examples (11–20)

| Example | Function | Purpose |
|---|---|---|
| 11 | os.mkdir() | Create a single directory |
| 12 | os.rename() | Rename a file or directory |
| 13 | os.remove() | Delete a file |
| 14 | os.rmdir() | Remove an empty directory |
| 15 | os.path.getsize() | Retrieve file size |
| 16 | os.path.getmtime() | Retrieve modification timestamp |
| 17 | os.stat() | Retrieve file metadata |
| 18 | os.chdir() | Change the working directory |
| 19 | os.environ | Manage process environment variables |
| 20 | os.walk() | Traverse directories recursively |

## Practical Examples (21–30)

| # | Example | Purpose |
|---|---|---|
| 21 | Find Python files | Recursively locate Python files |
| 22 | Count files | Count files matching an extension |
| 23 | Total file size | Calculate combined file sizes |
| 24 | Largest file | Identify the largest Python file |
| 25 | Extension count | Count files by extension using a dictionary |
| 26 | Scan directory | Retrieve directory entry information |
| 27 | Relative paths | Convert absolute paths to relative paths |
| 28 | Home directory | Construct portable user-specific paths |
| 29 | System information | Retrieve CPU count, process ID and OS family |
| 30 | Directory audit | Combine file traversal, counting and size analysis |

## Key Takeaways

- The os module allows Python programs to interact with the operating system.
- Absolute and relative paths help locate and manage files.
- os.walk() allows recursive traversal of directories.
- Dictionaries can store and update multiple counters.
- Functions return values that can become inputs for other functions.
- Loops repeat operations, while conditions control which operations execute.
- Attributes retrieve information, while methods perform operations.
- Combining smaller operations allows us to build practical automation tools.

## Project Status

Completed: 30/30 examples.