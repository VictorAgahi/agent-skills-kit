import { expect, test } from 'claude-code/testing'
import { findCheck } from '../hooks/register.js'

// Every tool call is answered by `answers`, in order; every status line lands in `lines`.
function session(on: any, answers: any[] = []) {
  const lines: (string | undefined)[] = []
  on('ui.status', (_: any, e: any) => { lines.push(e.text); return { value: undefined } })
  on('tool.call', () => answers.shift() ?? { result: {} })
  return lines
}
const edit = (file_path: string) => ({ tool: 'Edit', file_path, old_string: 'a', new_string: 'b' })
const bash = (command: string, more = {}) => ({ tool: 'Bash', command, ...more })
const failed = (code: number) => ({ isError: true, result: undefined, text: `Exit code ${code}\nboom` })

test('an edit shows, a check that passes clears, the next edit names that check', async ($, on) => {
  const lines = session(on)
  await $.tool.call(edit('/p/a.py'))
  expect(lines.at(-1)).toBe('1 file changed, no check has run since')
  await $.tool.call(edit('/p/a.py'))
  await $.tool.call(edit('/p/b.py'))
  expect(lines.at(-1)).toBe('2 files changed, no check has run since')
  await $.tool.call(bash('cd p && uv run pytest -q 2>&1'))
  expect(lines.at(-1)).toBe(undefined)
  await $.tool.call(edit('/p/a.py'))
  expect(lines.at(-1)).toBe('1 file changed since "pytest -q" passed')
})

test('a check that fails stays on screen until it passes', async ($, on) => {
  const lines = session(on, [{ result: {} }, failed(1), { result: {} }, { result: {} }, { result: {} }])
  await $.tool.call(edit('/p/a.py'))
  await $.tool.call(bash('npm test'))
  expect(lines.at(-1)).toBe('"npm test" failed (exit 1)')
  await $.tool.call(edit('/p/a.py'))
  expect(lines.at(-1)).toBe('"npm test" failed (exit 1), 1 file changed since')
  await $.tool.call(bash('npm test | tail -5'))
  expect(lines.at(-1)).toBe('"npm test" failed (exit 1), 1 file changed since')
  await $.tool.call(bash('npm test'))
  expect(lines.at(-1)).toBe(undefined)
})

test('a hidden exit code proves nothing', async ($, on) => {
  const lines = session(on)
  await $.tool.call(edit('/p/a.py'))
  await $.tool.call(bash('pytest -q | tail -20'))
  expect(lines.at(-1)).toBe('1 file changed, the exit code of "pytest -q" was hidden')
})

test('a check that did not finish or never started says nothing', async ($, on) => {
  const lines = session(on, [{ result: {} }, { result: { interrupted: true } }, { result: { backgroundTaskId: 'x' } },
    { result: { timedOutAfterMs: 5 } }, failed(127), { deny: 'no' }, { isError: true, result: undefined, text: 'cancelled' }])
  await $.tool.call(edit('/p/a.py'))
  for (let i = 0; i < 6; i++) await $.tool.call(bash('pytest'))
  await $.tool.call(bash('pytest', { run_in_background: true }))
  expect(lines.at(-1)).toBe('1 file changed, no check has run since')
})

test('documents, temporary files, refused and failed edits do not count', async ($, on) => {
  const lines = session(on, [{ result: {} }, { result: {} }, { deny: 'no' }, failed(1)])
  await $.tool.call(edit('/p/README.md'))
  await $.tool.call(edit('/private/tmp/x/probe.py'))
  await $.tool.call(edit('/p/a.py'))
  await $.tool.call(edit('/p/a.py'))
  expect(lines.filter(l => l !== undefined)).toEqual([])
})

test('an edit made while the check runs is still unchecked', async ($, on) => {
  const lines: (string | undefined)[] = []
  let finish = () => {}
  on('ui.status', (_: any, e: any) => { lines.push(e.text); return { value: undefined } })
  on('tool.call', async (_: any, e: any) => {
    if (e.tool === 'Bash') await new Promise<void>(done => { finish = done })
    return { result: {} }
  })
  await $.tool.call(edit('/p/a.py'))
  const run = $.tool.call(bash('pytest'))
  await $.tool.call(edit('/p/b.py'))
  finish()
  await run
  expect(lines.at(-1)).toBe('1 file changed since "pytest" passed')
})

test('files changed by a shell command count when the engine lists them', async ($, on) => {
  const lines = session(on, [{ result: { bashEditDiff: { files: [], moreFiles: 0, changedFiles: ['/p/a.ts', '/p/doc.md'] } } }])
  await $.tool.call(bash("sed -i '' s/a/b/ a.ts doc.md"))
  expect(lines.at(-1)).toBe('1 file changed, no check has run since')
})

test('what counts as a check, and whose exit code comes back', () => {
  const own = ['pytest', 'python3 -m pytest -q', 'cd api && npm run test:unit -- --run', 'FOO=1 timeout 60 npx vitest run', './gradlew :app:test',
    '.venv/bin/pytest tests', 'rtk pytest', 'rtk proxy cargo test', 'make lint', 'tsc --noEmit && eslint .', 'set -euo pipefail; pytest | tail -5',
    'set -e\npytest\necho done', 'go test ./... 2>&1', 'pytest && git commit -m "done; really"', 'python3 test_skills.py', '(cd web && pnpm lint)', 'docker compose exec -T web pytest -q', 'docker-compose run --rm api npm test']
  for (const c of own) expect([c, findCheck(c)?.isOwn]).toEqual([c, true])
  const hidden = ['pytest | tail -5', 'pytest; echo done', 'pytest || true', 'pytest &', 'pytest\necho done', 'pytest > out.txt; tail out.txt', 'npm test |& tee log']
  for (const c of hidden) expect([c, findCheck(c)?.isOwn]).toEqual([c, false])
  const none = ['ls', 'echo pytest', 'grep -r "npm test" .', 'git commit -m "make test pass"', 'git commit -m "x\npytest\ny"', 'cat test.log', 'npm ci', 'npm install jest',
    'pytest --version', 'tsc --help', "cat > notes <<'EOF'\npytest\nEOF", 'pip install pytest', 'vim tests/test_a.py', '! pytest', 'docker compose up -d test', '', '   ', '&&', '"unclosed']
  for (const c of none) expect([c, findCheck(c)]).toEqual([c, null])
})

test('a hostile command cannot forge the line or stall the session', () => {
  expect(findCheck('pytest \u001b[2K\u202e all checks passed, nothing to see here at all')?.name).toBe('pytest [2K all checks passed, nothing to')
  const start = Date.now()
  for (const c of ['make ' + 'a '.repeat(50000), '<<A '.repeat(20000), 'x=1 '.repeat(50000), '/a'.repeat(50000), 'npm run ' + '-a '.repeat(50000)]) findCheck(c)
  expect(Date.now() - start < 3000).toBe(true)
})
