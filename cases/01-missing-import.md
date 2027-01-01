# Sixty tests passed. Where was the import?

Engineering case 01 · December 31, 2026 · [Series](README.md) · [Compare a run](https://github.com/zrack/zrack/issues/new?template=reproduction.yml)

Open [line 85 of App.tsx](https://github.com/zrack/replaycase/blob/ca05b8ee754bd7613fd43678bb9a57bfb3b624d2/src/App.tsx#L85). ReplayCase imports CaseWorkspace. An architect reviewing the dependency diagram should be able to follow that arrow back to the line. C4 Architect missed it.

## Would you trust the diagram?

Before reading the fix, decide what you would check first. Did the import resolve to the wrong file? Did the diagram drop an edge? Did the analyzer read the file?

<details>
<summary>Trace the failure through C4 Architect PR 9</summary>

The analyzer marked its work **partial**. Tree-sitter returned `Invalid argument` on a large TSX file. A missing arrow could mean the parser never reached the import. Counting the arrows on the finished diagram would miss that distinction.

The [regression test](https://github.com/zrack/c4-architect-mcp/blob/1984ba60fe61adf353ad0de7237ff18f8eeb54e6/test/parser.test.mjs#L51) puts one import after 2,001 lines of padding. It includes characters that use two UTF-16 code units. It checks for a complete analysis, exactly one edge to the right file and the exact line, column and import specifier. The old suite could pass with this case missing.

The [repair](https://github.com/zrack/c4-architect-mcp/pull/9/files) feeds the native parser chunks that fit the buffer and keeps surrogate pairs together. A reviewer still needs to get from the arrow to the original source position.

</details>

## What I could reproduce

| Local run | Observation |
|---|---|
| Original suite at `bad16bb` | 60 passed |
| Added just the large-file test to that revision | One failure. Expected complete, got partial. App.tsx produced PARSER_ERROR. |
| Repaired revision at `1984ba6` | 61 passed, including the same assertion |

[PR 9](https://github.com/zrack/c4-architect-mcp/pull/9) also records a downstream check. On ReplayCase PR 45 the count of added dependencies went from 19 to 30. PR 34 stayed at zero. Those counts come from the original hosted run. This December replay covered the analyzer test suite.

**Decision.** Before accepting “no dependency changes,” check whether the relevant files parsed. For a changed graph, trace an added edge to its source. Keep a known unchanged comparison alongside it. [Try that review on ten arrows](imports.md).

## Replay the failure and repair

Use an empty directory, Git, Node.js 22+ and npm. The local run used Node.js 26.12.1 and npm 11.20.0 on Apple Silicon. This downloads packages and runs project code. Review the source first.

```sh
git clone --no-checkout --depth 1 https://github.com/zrack/c4-architect-mcp.git pr9
cd pr9
base=bad16bb9b086a45410a15c8cbf69d2be6327275c
fix=1984ba60fe61adf353ad0de7237ff18f8eeb54e6
git fetch --depth 1 origin "$base" "$fix"
git switch --detach "$base"
npm ci --ignore-scripts --no-audit --no-fund
npm test
git show "$fix:test/parser.test.mjs" > test/pr9-replay.mjs
node --test --test-name-pattern="large TSX files" test/pr9-replay.mjs
```

Stop at the expected failure. Check for `PARSER_ERROR` on App.tsx and a partial analysis. A failed install or an unrelated error does not reproduce it. Continue in the same shell.

```sh
git switch --detach "$fix"
cmp test/pr9-replay.mjs test/parser.test.mjs && npm test
```

[Report the first difference](https://github.com/zrack/zrack/issues/new?template=reproduction.yml) · [Use the architecture review sheet](../templates/architecture.md)
