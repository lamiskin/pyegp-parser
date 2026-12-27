# Contributing to pyegp-parser

Thanks for your interest in contributing!

## Development setup

This project uses [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/lamiskin/pyegp-parser
cd pyegp-parser
uv sync --all-extras         # create the venv and install everything
uv run pre-commit install    # enable the git hooks (optional but recommended)
```

## Everyday commands

```bash
uv run pytest                # run tests
uv run ruff check            # lint
uv run ruff format           # auto-format
uv run mypy                  # type-check
```

All of the above run in CI on every pull request across Python 3.11–3.15.

## Guidelines

- **Never commit real or confidential `.egp` data.** Most tests generate their
  input in-memory. The exceptions are the two sanitised real-world fixtures in
  `tests/fixtures/real_world/`: public upstream samples with identifiers rewritten
  before committing and guard tests against leaks (see that directory's README) —
  do not add real project files beyond that sanitised set.
- Add or update tests for any behaviour change.
- Keep public APIs typed (the package ships `py.typed`).
- Do not bump versions or edit `CHANGELOG.md` by hand — release-please owns
  both, and generates them from your commit messages.

## Commit messages

This project uses [Conventional Commits](https://www.conventionalcommits.org/).
Release automation reads them, so the prefix determines the version bump:

| Prefix | Effect |
|---|---|
| `fix:` | patch release |
| `feat:` | minor release |
| `feat!:` or `BREAKING CHANGE:` | major release |
| `deps:`, `docs:`, `perf:`, `revert:` | patch release |
| `ci:`, `test:`, `chore:`, `refactor:`, `style:`, `build:` | no release |

Dependency updates that only touch `uv.lock` use `chore:`, because the lock file
is not part of the published package. Use `fix(deps):` when you change a runtime
constraint in `pyproject.toml`, since that does reach users.

## Releases

Releases are automated with release-please: merging the generated "release" PR
tags a new version and publishes to PyPI via Trusted Publishing.

For a full release, GitHub Actions pauses at the `pypi` deployment environment
for manual approval before publishing. A maintainer must review and approve the
deployment in the Actions run; do not assume the release is published until
that environment gate is approved and the publish job succeeds. No manual
package upload is needed. Pre-releases publish to TestPyPI through the
`testpypi` environment.

### Dry run (maintainers)

To test the pipeline without touching real PyPI, run the **Publish** workflow
manually (`workflow_dispatch`) with target `testpypi`. It builds, validates the
metadata, smoke-tests the wheel, and publishes to TestPyPI once the `testpypi`
environment is approved. The PyPI job is unreachable from that trigger. An index
never accepts the same version twice, so the upload fails if that version is
already on TestPyPI.
