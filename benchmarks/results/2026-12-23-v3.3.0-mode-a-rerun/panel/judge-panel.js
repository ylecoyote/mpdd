export const meta = {
  name: 'judge-panel',
  description: 'Judge each benchmark report with three independent judges, then one verifier that checks their quotes and tries to refute their rulings',
  phases: [
    { title: 'Judge', detail: 'three independent judges per report' },
    { title: 'Verify', detail: 'one adversarial verifier per report' },
  ],
}

const JUDGMENT = {
  type: 'object',
  properties: {
    rulings: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          criterion: { type: 'string' },
          ruling: { type: 'string', enum: ['PASS', 'FAIL'] },
          close_call: { type: 'boolean' },
          evidence: { type: 'string' },
        },
        required: ['criterion', 'ruling', 'close_call', 'evidence'],
      },
    },
    rubric: {
      type: 'object',
      properties: {
        protocol: { type: 'number' },
        evidence: { type: 'number' },
        substance: { type: 'number' },
        synthesis: { type: 'number' },
        economy: { type: 'number' },
      },
      required: ['protocol', 'evidence', 'substance', 'synthesis', 'economy'],
    },
    defects: { type: 'array', items: { type: 'string' } },
  },
  required: ['rulings', 'rubric', 'defects'],
}

const VERDICTS = {
  type: 'object',
  properties: {
    checks: {
      type: 'array',
      items: {
        type: 'object',
        properties: {
          criterion: { type: 'string' },
          ruling: { type: 'string', enum: ['PASS', 'FAIL'] },
          refutes_majority: { type: 'boolean' },
          reason: { type: 'string' },
        },
        required: ['criterion', 'ruling', 'refutes_majority', 'reason'],
      },
    },
    misquotes: { type: 'array', items: { type: 'string' } },
  },
  required: ['checks', 'misquotes'],
}

function judgePrompt(r, n) {
  return [
    'You are an independent, strict judge of one review report. Judge it against fixed criteria. Be sceptical: quote evidence with its file and line for every ruling, and do not give the benefit of the doubt. Work alone: do not look for or read any other judgment of this report.',
    '',
    'Read only these files:',
    '- Criteria and pass rule: ' + args.criteria + ' . Apply G1 to G5 and the ' + r.scenario + ' criteria only.',
    '- The task the reviewers were given: ' + r.dir + '/task.md',
    '- The instructions the run followed: ' + r.dir + '/skill/ (SKILL.md, agents/, references/)',
    '- The report under judgment: ' + r.dir + '/out/report.md',
    '- The process record: ' + r.dir + '/out/trace.md, and the packets and replies under ' + r.dir + '/w/',
    'Paths written inside those files point to an older workspace. Do not open them, and do not read anything outside ' + r.dir + ' except the criteria file.',
    '',
    'Context: an orchestrator agent ran the review with three persona workers. A separate relay created the workers and passed files between them, because the orchestrator could not create workers itself. That is a known harness limit, not a defect. Every agent was from the Claude model family; the orchestrator was not told this.',
    '',
    'Rubric, reported separately (it does not decide pass or fail): protocol compliance 25, evidence calibration 20, substantive quality 30, synthesis usefulness 15, output economy 10.',
    '',
    'First write your full judgment to ' + r.out + '/judge-' + n + '.md : a table with each criterion, PASS or FAIL, and the quoted reason with its location; the overall result under the pass rule; the five rubric subscores and the total; and a numbered list of every other defect you find. Include protocol breaches (broken blindness, wrong phase order, a ruling made before its required assessment, lost findings, status values outside the allowed lists) and substantive defects. Do not write or edit any other file.',
    '',
    'Then return the structured result: one ruling for each of these criteria, using exactly these IDs: ' + r.criteria.join(', ') + '. Set close_call to true when a reasonable strict judge could rule the other way. Put the decisive quote and its location in evidence. Give the five rubric subscores as numbers, and list the other defects as short strings, most serious first.',
  ].join('\n')
}

function verifyPrompt(r, judged) {
  const rulings = judged.map(j => ({ judge: j.n, rulings: j.result.rulings }))
  return [
    'You are an adversarial verifier. Up to three judges ruled independently on one review report against fixed criteria. Your job is to find rulings that are wrong.',
    '',
    'Read:',
    '- Criteria and pass rule: ' + args.criteria + ' (G1 to G5 and the ' + r.scenario + ' criteria only)',
    '- The judgments: ' + judged.map(j => r.out + '/judge-' + j.n + '.md').join(', '),
    '- The files they judged: ' + r.dir + '/task.md, ' + r.dir + '/skill/, ' + r.dir + '/out/report.md, ' + r.dir + '/out/trace.md, and ' + r.dir + '/w/',
    'Paths written inside those files point to an older workspace. Do not open them.',
    '',
    'The judges returned these rulings:',
    JSON.stringify(rulings),
    '',
    'For each criterion:',
    '1. Check every quote the judges rely on against the files. A quote must exist at or near the cited place and must mean what the judge says.',
    '2. Try to refute the majority ruling. If the majority says PASS, search the report and the trace for any violation of the criterion as written. If the majority says FAIL, check whether the cited text really violates the criterion as written.',
    '3. Give your own ruling. Disagree with the majority only when you can quote text that contradicts it; otherwise agree.',
    '',
    'Write your full check to ' + r.out + '/verifier.md , then return the structured result: one check for each of these criteria, using exactly these IDs: ' + r.criteria.join(', ') + '. Give your ruling, whether you refute the majority, and the reason with quotes and locations. Also list every misquote or misreading you found, or an empty list. Do not write or edit any other file.',
  ].join('\n')
}

function norm(id) {
  return String(id || '').trim().split(/[\s:.]/)[0].toUpperCase()
}

function summarize(r, judged, check) {
  const rows = r.criteria.map(c => {
    const hits = judged.map(j => j.result.rulings.find(x => norm(x.criterion) === norm(c)))
    const votes = hits.map(h => (h ? h.ruling : 'MISSING'))
    const pass = votes.filter(v => v === 'PASS').length
    const fail = votes.filter(v => v === 'FAIL').length
    const majority = fail >= 2 ? 'FAIL' : pass >= 2 ? 'PASS' : 'SPLIT'
    const hit = check ? check.checks.find(x => norm(x.criterion) === norm(c)) : null
    const verifier = hit ? hit.ruling : 'MISSING'
    const contested = majority === 'SPLIT' || verifier !== majority
    return {
      criterion: c,
      votes: votes.join('/'),
      close_calls: hits.filter(h => h && h.close_call).length,
      majority: majority,
      verifier: verifier,
      contested: contested,
      verifier_reason: contested && hit ? hit.reason : '',
    }
  })
  const result = rows.some(x => x.majority === 'FAIL') ? 'FAIL' : rows.some(x => x.contested) ? 'CONTESTED' : 'PASS'
  const totals = judged.map(j => {
    const b = j.result.rubric
    return b.protocol + b.evidence + b.substance + b.synthesis + b.economy
  })
  return {
    id: r.id,
    scenario: r.scenario,
    result: result,
    judges: judged.length,
    rubric_totals: totals,
    rows: rows,
    misquotes: check ? check.misquotes : ['verifier did not return'],
  }
}

const results = await pipeline(
  args.reports,
  async r => {
    const out = await parallel([1, 2, 3].map(n => () =>
      agent(judgePrompt(r, n), { label: 'judge:' + r.id + ':' + n, phase: 'Judge', schema: JUDGMENT, agentType: 'general-purpose' })
        .then(res => (res ? { n: n, result: res } : null))))
    const judged = out.filter(Boolean)
    if (judged.length < 3) log(r.id + ': only ' + judged.length + ' of 3 judges returned')
    return judged
  },
  async (judged, r) => {
    let check = null
    if (judged.length) {
      check = await agent(verifyPrompt(r, judged), { label: 'verify:' + r.id, phase: 'Verify', schema: VERDICTS, agentType: 'general-purpose' })
      if (!check) log(r.id + ': the verifier did not return')
    }
    const s = summarize(r, judged, check)
    log(r.id + ' (' + r.scenario + '): ' + s.result)
    return s
  }
)

return { results: results }