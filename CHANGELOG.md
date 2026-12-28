# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres
to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.2.1](https://github.com/lamiskin/pyegp-parser/compare/v0.2.0...v0.2.1) (2026-12-28)


### Bug Fixes

* **deps:** require mcp&gt;=2.2.0 for the mcp extra ([#65](https://github.com/lamiskin/pyegp-parser/issues/65)) ([74b0a4b](https://github.com/lamiskin/pyegp-parser/commit/74b0a4b3077fd3889a63802522a3cef4bfd12d8b))
* **mcp:** count import tasks correctly and label lineage element inputs ([#63](https://github.com/lamiskin/pyegp-parser/issues/63)) ([cc1b85a](https://github.com/lamiskin/pyegp-parser/commit/cc1b85a9a242643efe780e70eb53b700b478a67a))
* reject project and task XML nested beyond 256 levels ([#66](https://github.com/lamiskin/pyegp-parser/issues/66)) ([c5f7378](https://github.com/lamiskin/pyegp-parser/commit/c5f7378a3563c69b3caab5abedaf1e84cb2c9e33))

## [0.2.0](https://github.com/lamiskin/pyegp-parser/compare/v0.1.8...v0.2.0) (2026-12-11)


### Features

* add python -m entry point; docs: correct schema claims ([#52](https://github.com/lamiskin/pyegp-parser/issues/52)) ([09acb7f](https://github.com/lamiskin/pyegp-parser/commit/09acb7f49098a0f588e07bd27f43f9459de79eec))

## [0.1.8](https://github.com/lamiskin/pyegp-parser/compare/v0.1.7...v0.1.8) (2026-12-11)


### Bug Fixes

* attach execution logs and bound archive sizes ([#45](https://github.com/lamiskin/pyegp-parser/issues/45)) ([b63b42f](https://github.com/lamiskin/pyegp-parser/commit/b63b42f0ebdc8941494d788cbd10ae1a3a79298a))
* cap DNA nesting depth ([#49](https://github.com/lamiskin/pyegp-parser/issues/49)) ([bdbd5a0](https://github.com/lamiskin/pyegp-parser/commit/bdbd5a064a51729989e5c7f616b42b90ea9fd9ac))
* redact MCP output uniformly and warn about untrusted tool data ([#46](https://github.com/lamiskin/pyegp-parser/issues/46)) ([d4b968d](https://github.com/lamiskin/pyegp-parser/commit/d4b968d2ab118d8ec75e01cb985716287cbb0e3c))


### Dependencies

* move jsonschema to dev dependencies ([#50](https://github.com/lamiskin/pyegp-parser/issues/50)) ([4cd41e1](https://github.com/lamiskin/pyegp-parser/commit/4cd41e166d3d4671c67d6dc2c111950d29d64438))


### Documentation

* correct fixture wording in README and CONTRIBUTING ([#43](https://github.com/lamiskin/pyegp-parser/issues/43)) ([a149110](https://github.com/lamiskin/pyegp-parser/commit/a149110ae823e6d83871eeba7cd7907d96608085))

## [0.1.7](https://github.com/lamiskin/pyegp-parser/compare/v0.1.6...v0.1.7) (2026-12-10)


### Dependencies

* bump filelock from 4.2.1 to 4.3.0 ([#36](https://github.com/lamiskin/pyegp-parser/issues/36)) ([3a48973](https://github.com/lamiskin/pyegp-parser/commit/3a48973106672cc754bfefe71c97e95e0bb64ab4))
* bump opentelemetry-api from 1.45.1 to 1.45.2 ([#35](https://github.com/lamiskin/pyegp-parser/issues/35)) ([accc9b1](https://github.com/lamiskin/pyegp-parser/commit/accc9b19ccc0829108e07604ff79ef366cf01b2f))


### Documentation

* align CONTRIBUTING approval note and add Python 3.15 support ([#38](https://github.com/lamiskin/pyegp-parser/issues/38)) ([d9d9b93](https://github.com/lamiskin/pyegp-parser/commit/d9d9b930b23e79c88ea49a231d3a16568cf78e09))

## [0.1.6](https://github.com/lamiskin/pyegp-parser/compare/v0.1.5...v0.1.6) (2026-10-25)


### Dependencies

* bump certifi from 2026.7.22 to 2026.10.19 ([#31](https://github.com/lamiskin/pyegp-parser/issues/31)) ([e9c10c9](https://github.com/lamiskin/pyegp-parser/commit/e9c10c98819d8a428a00825faa0d449f68959e65))
* bump filelock from 3.32.0 to 4.2.1 ([#32](https://github.com/lamiskin/pyegp-parser/issues/32)) ([66f63bc](https://github.com/lamiskin/pyegp-parser/commit/66f63bc0e74d95b46a319a6c8e6e5e436e1a31e5))
* bump opentelemetry-api from 1.44.0 to 1.45.1 ([#30](https://github.com/lamiskin/pyegp-parser/issues/30)) ([20c3184](https://github.com/lamiskin/pyegp-parser/commit/20c318490c03054c57c5e54f10138538fb8e013a))
* bump virtualenv from 21.7.13 to 21.14.13 ([#28](https://github.com/lamiskin/pyegp-parser/issues/28)) ([7deb9df](https://github.com/lamiskin/pyegp-parser/commit/7deb9df4316e6c0995f9d4f483cd510a5dc45730))

## [0.1.5](https://github.com/lamiskin/pyegp-parser/compare/v0.1.4...v0.1.5) (2026-10-10)


### Dependencies

* bump mcp ([#24](https://github.com/lamiskin/pyegp-parser/issues/24)) ([a1d8d7f](https://github.com/lamiskin/pyegp-parser/commit/a1d8d7fbc1f4d9f8b9782063f52b4997cb6e22af))
* bump pyjwt from 2.13.0 to 2.15.0 ([#20](https://github.com/lamiskin/pyegp-parser/issues/20)) ([81098eb](https://github.com/lamiskin/pyegp-parser/commit/81098eb5b29d5af9c821487a4a4bb2d90d822ed8))
* bump urllib3 from 2.7.0 to 2.8.0 ([#23](https://github.com/lamiskin/pyegp-parser/issues/23)) ([473ca8b](https://github.com/lamiskin/pyegp-parser/commit/473ca8b657c60bb4b9c314f1588427a3cb3f9f6c))
* bump virtualenv from 21.7.0 to 21.7.13 ([#22](https://github.com/lamiskin/pyegp-parser/issues/22)) ([f36b118](https://github.com/lamiskin/pyegp-parser/commit/f36b118e92dd52ac76433a7af62def6913201bc9))

## [0.1.4](https://github.com/lamiskin/pyegp-parser/compare/v0.1.3...v0.1.4) (2026-09-22)


### Dependencies

* bump the python-dependencies group with 2 updates ([#16](https://github.com/lamiskin/pyegp-parser/issues/16)) ([eb303f0](https://github.com/lamiskin/pyegp-parser/commit/eb303f0e489ef8a99753668bf7c1bc006a2af5df))

## [0.1.3](https://github.com/lamiskin/pyegp-parser/compare/v0.1.2...v0.1.3) (2026-09-14)


### Dependencies

* bump the python-dependencies group with 2 updates ([#14](https://github.com/lamiskin/pyegp-parser/issues/14)) ([6156218](https://github.com/lamiskin/pyegp-parser/commit/61562182ca4e05a5836a39ca10c327ec15866a56))

## [0.1.2](https://github.com/lamiskin/pyegp-parser/compare/v0.1.1...v0.1.2) (2026-09-07)


### Dependencies

* bump the python-dependencies group with 2 updates ([#11](https://github.com/lamiskin/pyegp-parser/issues/11)) ([01a5291](https://github.com/lamiskin/pyegp-parser/commit/01a52914b2baaea449ca756c43a1bf9c7fc1df41))

## [0.1.1](https://github.com/lamiskin/pyegp-parser/compare/v0.1.0...v0.1.1) (2026-08-29)


### Bug Fixes

* **ci:** use a real PAT for release-please, not GITHUB_TOKEN ([#8](https://github.com/lamiskin/pyegp-parser/issues/8)) ([40dbc09](https://github.com/lamiskin/pyegp-parser/commit/40dbc09a63f93684cbd745f51aa15ffc703565b4)), closes [#7](https://github.com/lamiskin/pyegp-parser/issues/7)
* **deps:** bump cryptography to 50.0.1, patching a high-severity CVE ([#6](https://github.com/lamiskin/pyegp-parser/issues/6)) ([ab8c4bf](https://github.com/lamiskin/pyegp-parser/commit/ab8c4bf2626e37b04d7a3609b02c46a4170898aa))
* **tests:** assert parser_version against __version__, not a literal ([#9](https://github.com/lamiskin/pyegp-parser/issues/9)) ([cbcce46](https://github.com/lamiskin/pyegp-parser/commit/cbcce4648391e57f41e13d5d26a86736546a9abc))


### Dependencies

* bump the python-dependencies group across 1 directory with 4 updates ([#4](https://github.com/lamiskin/pyegp-parser/issues/4)) ([ef78f70](https://github.com/lamiskin/pyegp-parser/commit/ef78f7092f734db7a38cfb9d9188c5f494f2f10a))

## [Unreleased]

## [0.1.0] - 2026-08-28

### Added

- Initial public release.
- Parse SAS Enterprise Guide `.egp` project files into structured JSON.
- Extraction of project metadata, elements, tasks, queries, data references, and shortcuts.
- Execution DAG reconstruction and data-lineage tracing.
- Embedded SAS code, execution log, and ODS result extraction.
- CLI (`pyegp-parser`) with `parse`, `bulk`, and `print` commands.
- Optional MCP server (`pyegp-parser-mcp`) and a Claude Agent Skill for AI-assisted exploration.
- Optional JSON-schema validation of the output.
- Best-effort credential redaction for passwords embedded in SAS code,
  execution logs, and task configuration.

[Unreleased]: https://github.com/lamiskin/pyegp-parser/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/lamiskin/pyegp-parser/releases/tag/v0.1.0
