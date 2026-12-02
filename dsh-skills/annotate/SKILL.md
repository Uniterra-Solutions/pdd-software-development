---
name: annotate
description: "Use when a file's comments must be written or gathered into one header."
version: 1.0.0
author: Tsz Kin Lai (LaiTszKin), Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [software-development, comments, documentation, design-rationale]
    related_skills: [plan, explain]
---

# Annotate — one header per file, four questions

The agent gives each source file a single comment block at its top that answers four questions — what the file does, why it is needed, how it works, and why no other implementation was chosen — and takes the comments scattered through the body out of the way.

## Input

- **The file in full**, because a header written from the file's name describes the name rather than the mechanism.
- **What the file does**: the responsibility it holds, the entry points it exposes, and what a caller gets back.
- **Why the file exists**: what breaks if it is deleted, and which neighbour could not absorb it.
- **How it works**: the mechanism in the order a reader needs it — the shape of the data, the steps, the state it keeps, the boundary it does not cross.
- **Why the alternatives lost**: the implementation that was plausible here and the constraint that ruled it out, taken from the commits, the PRD, an issue or the user, never invented.
- **Every comment already in the file**, as a candidate for the header, for a test or a type, or for deletion (`references/what-stays-inline.md`).
- **The language's attachment rule**, because a Python module docstring, Rust's `//!`, a Go package comment and JSDoc attach in different places (`references/header-per-language.md`).

## Output

- **One header block at the top of each file**, answering the four questions in order and nothing else (`references/header-content.md`).
- **No comment inside the body**, except a machine-read directive, a licence header, a generated marker and a doc comment the language attaches to a public symbol (`references/what-stays-inline.md`).
- **Every answer states something the code does not say**, because a header that restates the signature has moved the code rather than explained it.
- **The fourth answer names a plausible alternative and the constraint that ruled it out**, because a rejected option nobody would have picked explains nothing.
- **An answer the evidence does not support is asked of the user or marked `unknown`**, because an invented rationale survives longer than the truth.
- **The header fits on one screen**, because a header nobody reads to the end is a comment in the way.
- **The file still compiles and its tests still pass**, because a header edit that changes behaviour is a refactor wearing a comment.
