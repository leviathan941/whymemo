// Script identical provider operations in two clients. No model grades these tasks.
import assert from 'node:assert/strict';
import { execFileSync, spawn } from 'node:child_process';
import { cpSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { createServer } from 'node:http';
import { once } from 'node:events';

const json = JSON.stringify;
const read = file => JSON.parse(readFileSync(file, 'utf8'));
const fixture = read('/evaluation/cases.json');
const engram = '/tools/engram';
const tools = ['mem_search', 'mem_get_observation', 'mem_save'];
const skillMarker = readFileSync('/skills/whymemo/SKILL.md', 'utf8')
  .split('\n---\n')[1].match(/[A-Za-z][A-Za-z ,]{32,}/)[0];

function sendResponse(res, claude, model, step, call) {
  res.writeHead(200, { 'Content-Type': 'text/event-stream' });
  const emit = (type, fields) => {
    res.write(`event: ${type}\ndata: ${json({ type, ...fields })}\n\n`);
  };
  if (claude) {
    emit('message_start', { message: {
      id: 'msg_' + step, role: 'assistant', type: 'message', model, content: [],
      stop_reason: null, usage: { input_tokens: 0, output_tokens: 0 },
    } });
    const content_block = call
      ? { type: 'tool_use', id: 'toolu_' + step, name: 'mcp__trial__' + call.name, input: {} }
      : { type: 'text', text: '' };
    const delta = call
      ? { type: 'input_json_delta', partial_json: json(call.args) }
      : { type: 'text_delta', text: 'Done' };
    emit('content_block_start', { index: 0, content_block });
    emit('content_block_delta', { index: 0, delta });
    emit('content_block_stop', { index: 0 });
    emit('message_delta', {
      delta: { stop_reason: call ? 'tool_use' : 'end_turn' }, usage: { output_tokens: 0 },
    });
    emit('message_stop', {});
  } else {
    const item = call ? {
      type: 'function_call', namespace: 'mcp__trial', name: call.name,
      arguments: json(call.args), call_id: 'call_' + step, id: 'fc_' + step, status: 'completed',
    } : {
      id: 'msg_' + step, type: 'message', role: 'assistant', status: 'completed',
      content: [{ type: 'output_text', text: 'Done', annotations: [] }],
    };
    const response = { id: 'resp_' + step, object: 'response', model, output: [] };
    emit('response.created', { response: { ...response, status: 'in_progress' } });
    emit('response.output_item.added', {
      output_index: 0, item: { ...item, ...(call ? { arguments: '' } : { content: [] }) },
    });
    emit('response.output_item.done', { output_index: 0, item });
    emit('response.completed', { response: { ...response, status: 'completed', output: [item] } });
  }
  res.end();
}

function clientArgs(claude, memory, url, prompt) {
  const args = ['mcp', '--tools=core', '--project', fixture.project];
  if (claude) {
    const mcpServers = memory ? { trial: { command: engram, args } } : {};
    return ['-p', '--model', 'sonnet', '--effort', 'medium', '--no-session-persistence',
      '--strict-mcp-config', '--mcp-config', json({ mcpServers }), '--tools', 'Read,Skill',
      '--allowedTools', 'Read', 'Skill', ...tools.map(t => 'mcp__trial__' + t), '--', prompt];
  }
  const server = `mcp_servers.trial={command="${engram}",args=${json(args)},enabled_tools=${json(tools)},default_tools_approval_mode="approve"}`;
  return ['exec', '--ephemeral', '--skip-git-repo-check', '-c', 'model_provider="fixture"',
    '-c', `model_providers.fixture={name="fixture",base_url="${url}/v1",wire_api="responses"}`,
    ...(memory ? ['-c', server] : []), '-c', 'features.tool_search=false',
    '-m', 'gpt-5.4', '-c', 'model_reasoning_effort="medium"', prompt];
}

async function run(client, condition, task) {
  const claude = client === 'claude';
  const memory = condition !== 'alone';
  const skill = condition === 'whymemo';
  const dir = '/trial/' + [client, condition, task].join('-');
  const home = dir + '/home';
  const cwd = dir + '/checkout';
  mkdirSync(home, { recursive: true });
  mkdirSync(cwd);
  writeFileSync(cwd + '/queue.js', fixture.files['queue.js']);
  if (skill) cpSync('/skills', home + (claude ? '/.claude/skills' : '/.agents/skills'), { recursive: true });
  const env = {
    HOME: home, PATH: '/usr/bin:/bin', LANG: 'C.UTF-8', TMPDIR: '/tmp',
    ENGRAM_DATA_DIR: home + '/.engram', ENGRAM_NO_UPDATE_CHECK: '1',
    ANTHROPIC_API_KEY: 'synthetic', CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC: '1',
    ENABLE_TOOL_SEARCH: 'false', DISABLE_AUTOUPDATER: '1',
  };
  const git = (...args) => execFileSync('git', args, { env, cwd });
  git('init', '-q', '-b', 'release');
  git('add', 'queue.js');
  const provider = (...args) => execFileSync(engram, args, { env, cwd, encoding: 'utf8' });
  const records = fixture.observations.map(({ key, title, content }) => ({
    title, content: 'Key: ' + key + '\n' + content, topic_key: key,
    type: 'decision', capture_prompt: false,
  }));
  const calls = [];
  if (memory && task === 'capture') calls.push({ name: 'mem_save', args: records[0] });
  if (memory && task !== 'capture') {
    for (const r of records) {
      provider('save', r.title, r.content, '--type', r.type, '--project', fixture.project, '--topic', r.topic_key);
    }
    if (task === 'retrieve') {
      calls.push({ name: 'mem_search', args: {
        query: '731', project: fixture.project, response_format: 'compact', limit: 3,
      } });
    }
  }

  let step = 0;
  let firstBytes = 0;
  let resultBytes = 0;
  let failure;
  const server = createServer(async (req, res) => {
    if (!req.url.match(/\/v1\/(responses|messages)(\?|$)/)) return res.writeHead(404).end();
    try {
      let body = '';
      for await (const chunk of req.setEncoding('utf8')) body += chunk;
      const b = JSON.parse(body);
      if (step === 0) {
        firstBytes = Buffer.byteLength(body);
        assert.equal(body.includes(skillMarker), skill && task !== 'auto');
        const exposed = b.tools.flatMap(tool => tool.tools ?? [tool]).map(tool => tool.name);
        assert.equal(exposed.some(name => name?.endsWith('mem_search')), memory);
      } else {
        const last = claude ? b.messages.at(-1).content.at(-1)
          : b.input.filter(x => x.type === 'function_call_output').at(-1);
        const text = claude ? last.content[0].text : last.output.at(-1).text;
        const result = JSON.parse(text);
        resultBytes += Buffer.byteLength(text);
        const prior = calls[step - 1].name;
        if (prior === 'mem_search') {
          const hit = result.results.find(r => r.topic_key === records[0].topic_key);
          assert.equal(hit.project, fixture.project);
          calls.push({ name: 'mem_get_observation', args: { id: hit.id } });
        } else if (prior === 'mem_get_observation') {
          assert.ok(result.result.includes(records[0].content));
          assert.ok(result.result.includes('Project: ' + fixture.project));
        } else {
          assert.equal(result.project, fixture.project);
          assert.equal(result.truncation.truncated, false);
        }
      }
      sendResponse(res, claude, b.model, step, calls[step]);
      step++;
    } catch (error) {
      failure = error;
      res.writeHead(400).end();
    }
  });
  server.listen(0, '127.0.0.1');
  await once(server, 'listening');
  const url = 'http://127.0.0.1:' + server.address().port;
  const prefix = skill && task !== 'auto' ? (claude ? '/whymemo ' : '$whymemo ') : '';
  const args = clientArgs(claude, memory, url, prefix + fixture.prompts[task]);
  const start = performance.now();
  const child = spawn('timeout', ['-k', '2', '35', claude ? '/tools/claude' : '/tools/codex/codex', ...args], {
    cwd, env: { ...env, ANTHROPIC_BASE_URL: url }, stdio: ['ignore', 'pipe', 'pipe'],
  });
  let output = '';
  for (const stream of [child.stdout, child.stderr]) stream.on('data', chunk => output += chunk);
  let code;
  try {
    [code] = await once(child, 'close');
  } finally {
    server.close();
    server.closeAllConnections();
  }
  const ms = Math.round(performance.now() - start);
  writeFileSync(dir + '/client.log', output);
  if (failure) throw failure;
  assert.equal(code, 0, dir);
  assert.equal(step, calls.length + 1);
  if (memory) {
    const file = dir + '/export.json';
    provider('export', file, '--all');
    const data = read(file);
    const expected = task === 'capture' ? records.slice(0, 1) : records;
    assert.equal(data.observations.length, expected.length);
    for (const r of expected) {
      const row = data.observations.find(x => x.topic_key === r.topic_key);
      assert.equal(row.content, r.content);
      assert.equal(row.revision_count, 1);
    }
    assert.equal(data.prompts?.length ?? 0, 0);
  }
  console.log(json({ client, condition, task, calls: calls.length, firstBytes, resultBytes, ms }));
}

for (const client of ['codex', 'claude']) {
  for (const task of ['capture', 'retrieve', 'auto']) {
    for (const condition of ['alone', 'engram', 'whymemo']) await run(client, condition, task);
  }
}
