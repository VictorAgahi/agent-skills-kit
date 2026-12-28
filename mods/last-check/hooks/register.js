// last-check: a status line for the person, never text for the model. It says when code changed after the last
// check that passed, or that this check failed. No line: no known code change since a check passed, nothing more.
// It watches tool calls and sets its own status line. No file, process, network, model, prompt or store access.

const NOT_CODE = /\.(mdx?|txt|rst|adoc|csv|log|lock|png|jpe?g|gif|svg|webp|pdf)$|^(\/private)?\/(tmp|var\/folders)\/|[\\/]AppData[\\/]Local[\\/]Temp[\\/]/i

// What may stand before the real command: shell words, VAR=value, runners, a folder path.
const PREFIX = /^(?:[({]\s*|(?:do|then|else|time|command|exec|env|sudo|npx|bunx|uvx|pnpx)\s+|rtk\s+(?:(?:proxy|test|err)\s+)?|[A-Za-z_]\w*=\S*\s+|timeout\s+(?:-\S+\s+)*\d\S*\s+|(?:uv|poetry|pipenv|pdm|hatch)\s+run\s+|bundle\s+exec\s+|docker[\s-]compose\s+(?:exec|run)\s+(?:-\S+\s+)*\S+\s+|(?:pnpm|yarn)\s+(?:exec|dlx)\s+|python3?\s+-m\s+|(?:\.{0,2}|~|[\w.@-]+)?\/(?:[\w.@-]+\/)*(?=[\w.-]))/
const TASK = '[\\w:.-]*(?:test|check|lint|types?|build|verify|validate|\\bci)[\\w:.-]*'
const CHECK = new RegExp('^(?:' + [
  'pytest|py\\.test|tox|nox|unittest|vitest|jest|mocha|ava|rspec|phpunit|pest|ctest|bats',
  'tsc|vue-tsc|svelte-check|mypy|pyright|basedpyright|eslint|oxlint|flake8|pylint|rubocop|phpstan|shellcheck|actionlint|golangci-lint|tflint|ansible-lint',
  '(?:ruff|ty|biome) (?:check|ci|lint)|(?:playwright|bun|deno|claude plugin) test|cypress run|node --test',
  'go (?:test|vet|build)|cargo (?:test|nextest|check|clippy|build)|(?:swift|dotnet) (?:test|build)|(?:tofu|terraform) validate',
  '(?:make|just|task|rake|gradlew?|mvnw?) (?:\\S+ )*?' + TASK,
  '(?:npm|pnpm|yarn|bun) (?:run (?:-\\S+ )*' + TASK + '|test|lint|build|typecheck)',
  'python3? \\S*test\\S*\\.py',
].join('|') + ')(?=\\s|$)')
const NOT_A_RUN = /\s(--version|--help|-h|--collect-only|--co|--list|--listTests)(\s|$)/

/** The parts of a shell command, each with the operator that follows it. Quotes, redirections and heredocs stay whole. */
function parts(command) {
  const text = command.replace(/<<-?\s*(['"]?)(\w+)\1([^\n]*)\n[\s\S]*?\n[ \t]*\2(?=\n|$)/g, '$3')
  const out = []
  let part = '', quote = ''
  for (let i = 0; i < text.length; i++) {
    const c = text[i], two = text.slice(i, i + 2)
    if (c === '\\' && quote !== "'") { part += two; i++ }
    else if (quote) { part += c; if (c === quote) quote = '' }
    else if (c === '"' || c === "'") { part += c; quote = c }
    else if (two === '>&' || two === '&>') { part += two; i++ }
    else if (two === '&&' || two === '||' || two === '|&') { out.push([part, two === '|&' ? '|' : two]); part = ''; i++ }
    else if (';|&\n'.includes(c)) { out.push([part, c === '\n' ? ';' : c]); part = '' }
    else part += c
  }
  out.push([part, ''])
  return out.map(([p, op]) => [p.trim(), op]).filter(([p]) => p !== '')
}

/** The last check in a command, and whether the exit code of the whole command is the check's own. */
export function findCheck(command) {
  const all = parts(command)
  const stops = all.some(([p]) => /^set\s+-\w*e/.test(p)), pipefail = all.some(([p]) => /^set\s.*\bpipefail\b/.test(p))
  let found = null
  for (const [part, op] of all) {
    if (found && !(found.op === '&&' || (found.op === ';' && stops) || (found.op === '|' && pipefail))) found.isOwn = false
    if (found) found.op = op
    let name = part.replace(/[)}\s]+$/, '')
    for (let m = PREFIX.exec(name); m && m[0] !== ''; m = PREFIX.exec(name)) name = name.slice(m[0].length)
    if (CHECK.test(name.replace(/\s+/g, ' ')) && !NOT_A_RUN.test(name)) found = { name, op, isOwn: found ? found.isOwn : true }
  }
  if (found && (found.op === '&' || found.op === '|')) found.isOwn = false
  return found && { name: found.name.replace(/\s+\d?&?>.*$/s, '').replace(/[^\x21-\x7e]+/g, ' ').slice(0, 40).trim(), isOwn: found.isOwn }
}

export function register(on) {
  const edited = new Map() // file -> when it last changed; emptied by a check that passes
  let now = 0, last = null // the last check that said something: { name, state: 'passed' | 'failed' | 'hidden', code, at }
  const touch = path => { if (typeof path === 'string' && !NOT_CODE.test(path)) edited.set(path, ++now) }
  const files = n => `${n} file${n === 1 ? '' : 's'} changed`
  const line = () => {
    if (last?.state === 'failed') {
      const since = [...edited.values()].filter(at => at > last.at).length
      return `"${last.name}" failed (exit ${last.code})` + (since ? `, ${files(since)} since` : '')
    }
    if (edited.size === 0) return undefined
    if (last?.state === 'hidden') return `${files(edited.size)}, the exit code of "${last.name}" was hidden`
    return files(edited.size) + (last ? ` since "${last.name}" passed` : ', no check has run since')
  }

  on('tool.call', { tool: ['Edit', 'Write', 'NotebookEdit'] }, async ($, e, next) => {
    const ran = await next(e)
    if (ran.deny === undefined && !ran.isError) { touch(e.file_path ?? e.notebook_path); $.ui.status(line()) }
    return ran
  })

  on('tool.call', { tool: 'Bash' }, async ($, e, next) => {
    const check = findCheck(String(e.command ?? '')), at = ++now // an edit made while the check runs stays unchecked
    const ran = await next(e)
    if (ran.deny !== undefined) return ran
    const out = (!ran.isError && ran.result) || {}
    if (!check) for (const path of out.bashEditDiff?.changedFiles ?? []) touch(path)
    // Interrupted, timed out, sent to the background, or never started (126, 127): the check said nothing.
    const isDone = !e.run_in_background && !out.interrupted && !out.backgroundTaskId && out.timedOutAfterMs === undefined
    const code = ran.isError ? Number(/^Exit code (\d+)/.exec(ran.text ?? '')?.[1] ?? 127) : 0
    if (check && isDone && code !== 126 && code !== 127) {
      if (!check.isOwn) { if (last?.state !== 'failed') last = { name: check.name, state: 'hidden', at } }
      else if (code !== 0) last = { name: check.name, state: 'failed', code, at }
      else {
        for (const [path, when] of edited) if (when < at) edited.delete(path)
        last = { name: check.name, state: 'passed', at }
      }
    }
    $.ui.status(line())
    return ran
  })
}
