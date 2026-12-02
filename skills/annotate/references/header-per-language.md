# Where the header attaches, by language

A file header is attached by the language's own rule, and a header placed one line off either documents nothing or documents the wrong thing. This file is useful at the moment the header is written, because the four answers are the same in every language and the attachment is not.

## Python

- A **module docstring** is the first statement of the file: after the shebang, after the encoding line, before every import.
- The docstring is the module's `__doc__`, so it is readable at run time and any string placed first becomes the header whether it was meant as one.
- A docstring inside a function documents the function; it is not a file header.

## Rust

- **Inner doc comments** `//!` at the top of the module file document the module; `/*! ... */` is the same form.
- `///` documents the next item and is not a file header, so a header written with `///` above `use` attaches to the import.
- A crate-level header exists only in the crate root, `lib.rs` or `main.rs`; other files carry module headers.

## Go

- A **package comment** sits immediately above `package x`, with no blank line, and ordinarily opens "Package x …".
- A repository that keeps package documentation in `doc.go` writes the header there and keeps the other files free of one.
- A comment above the imports with a blank line after it is not a package comment.

## JavaScript and TypeScript

- A **block comment** `/** … */` at the top of the file, before imports, is the file header; a `//` block works the same way.
- JSDoc above an export documents that export, so a file header written as JSDoc above `export` attaches to the export and not to the file.
- A directive prologue such as `'use strict'` must stay ahead of any comment that would displace it from the first statement.

## Java and C#

- A **block comment** above the `package` statement is the file header; Javadoc above the class documents the class.
- A file holding one public class usually carries the header above the class instead, and the repository's convention decides which.

## C and C++

- A **block comment** above the includes is the file header; in a header file it sits above or below the include guard according to the repository's convention, and above is the common one.
- `#pragma once` and the guard are machine-read and stay where they are.

## Shell and SQL

- A **`#` block** after the shebang in a shell script, and a **`--` block** above the first statement in SQL, are the header.
- A shebang must remain the first line of the file, so the header follows it rather than preceding it.

## Rules that hold in every language

- **The header is the first thing a reader of the file meets**, after any line a tool requires to come first.
- **A blank line separates the header from the code**, so it does not attach to the first symbol by accident.
- **One header per file**, because two attach to different things and a reader trusts whichever they read first.
- **A generated file gets the generator's marker and no header**, because the next generation deletes it.
