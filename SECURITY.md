# Security Policy

## Supported Versions

Security fixes land on `main` and the latest tagged release.

## Security Boundaries

1. **Read-only Git subprocess isolation**: `muda` passes `--no-replace-objects` and `--no-optional-locks`, sets `GIT_GRAFT_FILE` to the null device (`/dev/null` on Unix, `NUL` on Windows), and removes the nine repository-redirect variables (`GIT_DIR`, `GIT_WORK_TREE`, `GIT_INDEX_FILE`, `GIT_OBJECT_DIRECTORY`, `GIT_ALTERNATE_OBJECT_DIRECTORIES`, `GIT_NAMESPACE`, `GIT_PREFIX`, `GIT_CEILING`, `GIT_CEILING_DIRECTORIES`) before invoking `git`. Run in a trusted environment when evaluating untrusted repositories, as standard `GIT_CONFIG_*` or host Git configuration still applies.
2. **Repository write-refusal guard**: `muda` resolves `-o` and refuses to write when the resolved path lies inside the target repository's worktree or `.git` directory (`exit 1`); an `-o` path that is itself a symlink inside the repository is replaced in place rather than followed (SB-65a).

## Reporting a Vulnerability

Report security vulnerabilities privately via [GitHub Security Advisories](https://github.com/david-engelmann/muda/security/advisories/new).
