# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Context

This folder is section 08 ("Anthropic apps — Claude Code and computer use") of a personal course-exercise repo (see the repo-root `README.md`). The code lives in `app_starter/`, the course's starter project: a Python MCP server ("docs") that exposes document-processing tools. `app_starter.zip` is the original course download; it is git-ignored, so don't edit it.

## Commands

Run everything from `app_starter/`. It uses `uv` and has its own `pyproject.toml` and `uv.lock`, separate from the shared `.venv` at the repo root.

```bash
cd app_starter
uv venv && source .venv/bin/activate && uv pip install -e .   # one-time setup
uv run main.py                                                # start the MCP server (stdio)
uv run mcp dev main.py                                        # MCP Inspector (from mcp[cli])
uv run pytest                                                 # all tests
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_pdf  # one test
```

There is no linter or formatter configured.

## Architecture

- `main.py` creates `FastMCP("docs")` and registers plain functions as tools with `mcp.tool()(fn)`. Tools are defined in `tools/` without decorators, so tests can import and call them directly.
- `tools/math.py` (`add`) is the reference example for how a tool should look. Parameters use `pydantic.Field(description=...)`. The docstring starts with a one-line summary, then gives details, a "When to use" section, and examples. New tools should follow this format, because FastMCP builds the schema and description the model sees from it.
- `tools/document.py` has `binary_document_to_markdown(bytes, file_type)`, which wraps `markitdown` (`StreamInfo(extension=...)`) to convert docx/pdf bytes to markdown. It is **not yet registered** in `main.py`; wiring it up and adding tools is the course exercise.
- Tests live in `tests/` and read binary fixtures from `tests/fixtures/`. The repo-root `.gitignore` excludes `*.pdf`, so `mcp_docs.pdf` is not committed, and the PDF test fails on a fresh clone unless the fixture is restored from `app_starter.zip`.
- `mcp[cli]` is pinned to `==1.8.0`. Check that FastMCP APIs exist in that version before using them.
- `app_starter/.gitignore` lists `.trees`, the course's convention for git worktrees used to run parallel Claude Code sessions.
