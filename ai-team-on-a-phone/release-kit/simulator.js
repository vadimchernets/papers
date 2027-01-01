// A small in-memory GitHub and Gmail. It models only the calls the scripts make.
const crypto = require('crypto'), vm = require('vm'), fs = require('fs');
const sha = s => crypto.createHash('sha1').update(s).digest('hex');
class GitHub {
  constructor(files) { this.o = {}; this.refs = {}; this.prs = []; this.n = 0;
    this.refs.main = this.commit(this.tree(files), [], 'initial'); }
  put(x) { const k = sha(JSON.stringify(x)); this.o[k] = x; return k; }
  commit(tree, parents, message) { return this.put({ tree, parents, message, n: this.n++ }); }
  tree(files) { const t = {};
    for (const [p, c] of Object.entries(files)) { const [h, ...r] = p.split('/');
      if (r.length) (t[h] = t[h] || {})[r.join('/')] = c; else t[h] = this.put({ blob: c }); }
    for (const k in t) if (typeof t[k] === 'object') t[k] = this.tree(t[k]);
    return this.put({ dir: t }); }
  flat(t, pre = '') { const out = {};
    for (const [k, s] of Object.entries(this.o[t].dir)) { const x = this.o[s];
      if (x.dir) Object.assign(out, this.flat(s, pre + k + '/')); else out[pre + k] = x.blob; } return out; }
  site(ref = 'main') { return this.flat(this.o[this.refs[ref]].tree); }
  history(s = this.refs.main) { const out = []; while (s) { out.push(s); s = this.o[s].parents[0]; } return out; }
  merge(pr) { const p = this.prs[pr - 1], head = this.refs[p.head];
    this.refs.main = this.commit(this.o[head].tree, [this.refs.main, head], 'merge'); }
  api(method, url, b) {
    const u = new URL(url), p = decodeURIComponent(u.pathname.replace(/^\/repos\/[^/]+\/[^/]+\//, '')), ok = (j, c = 200) => [c, j];
    const cj = s => ({ sha: s, commit: { tree: { sha: this.o[s].tree } }, parents: this.o[s].parents.map(q => ({ sha: q })) });
    let m;
    if (method === 'GET' && p === 'commits') { const dir = u.searchParams.get('path');
      if (!dir) return ok(this.history().slice(0, 2).map(cj));
      // like git log -- path: follow a parent with the same folder, list a commit that changed it
      const at = c => this.o[this.o[c].tree].dir[dir], out = []; let c = this.refs[u.searchParams.get('sha') || 'main'];
      while (c) { const ps = this.o[c].parents, same = ps.find(q => at(q) === at(c));
        if (!same && (ps.length || at(c))) out.push(c); c = same || ps[0]; }
      return ok(out.slice(0, +u.searchParams.get('per_page') || 30).map(cj)); }
    if (method === 'GET' && (m = /^commits\/(.+)$/.exec(p))) {
      const s = this.refs[m[1]] || Object.keys(this.o).find(k => k.startsWith(m[1]) && this.o[k].parents); return s ? ok(cj(s)) : ok({}, 404); }
    if (method === 'GET' && (m = /^git\/trees\/(.+)$/.exec(p))) return ok({ tree: Object.entries(this.o[m[1]].dir)
      .map(([path, s]) => ({ path, sha: s, type: this.o[s].dir ? 'tree' : 'blob' })) });
    if (p === 'git/blobs') return ok({ sha: this.put({ blob: Buffer.from(b.content, 'base64').toString() }) });
    if (p === 'git/trees') { let f = b.base_tree ? { ...this.o[b.base_tree].dir } : {};
      if (b.tree.every(e => !e.path.includes('/'))) { b.tree.forEach(e => f[e.path] = e.sha); return ok({ sha: this.put({ dir: f }) }); }
      const all = {}; b.tree.forEach(e => all[e.path] = this.o[e.sha].blob); return ok({ sha: this.tree(all) }); }
    if (p === 'git/commits') return ok({ sha: this.commit(b.tree, b.parents, b.message) });
    if (p === 'git/refs') { const r = b.ref.replace('refs/heads/', ''); if (this.refs[r]) return ok({}, 422); this.refs[r] = b.sha; return ok({}); }
    if ((m = /^git\/refs\/heads\/(.+)$/.exec(p))) { this.refs[m[1]] = b.sha; return ok({}); }
    if (p === 'pulls') { this.prs.push(b); return ok({ html_url: 'https://github.com/o/site/pull/' + this.prs.length }); }
    if ((m = /^contents\/(.+)$/.exec(p))) { const f = this.site();
      if (method === 'GET') return m[1] in f ? ok({ sha: 'x' }) : ok({}, 404);
      f[m[1]] = Buffer.from(b.content, 'base64').toString();
      this.refs.main = this.commit(this.tree(f), [this.refs.main], b.message); return ok({ commit: { sha: this.refs.main } }); }
    throw new Error('not simulated: ' + method + ' ' + p);
  }
}
function load(file, github, props, code) {
  const mail = [], sent = []; let locked = false;
  const bytes = x => [...Buffer.from(x)];
  const env = { console,
    LockService: { getScriptLock: () => ({ tryLock: () => !locked, releaseLock() {} }) },
    PropertiesService: { getScriptProperties: () => ({ getProperty: k => props[k] || null }) },
    Session: { getActiveUser: () => ({ getEmail: () => 'me@example.com' }) },
    MailApp: { sendEmail: (to, subject, text) => sent.push({ subject, text }) },
    GmailApp: { search: () => mail.filter(m => m.unread).map(m => ({ getMessages: () => [m], addLabel() {} })),
      getUserLabelByName: () => ({}), createLabel: () => ({}) },
    UrlFetchApp: { fetch: (url, o) => { const [c, j] = github.api(o.method, url, o.payload && JSON.parse(o.payload));
      return { getResponseCode: () => c, getContentText: () => JSON.stringify(j) }; } },
    Utilities: { Charset: { UTF_8: 1 }, DigestAlgorithm: { SHA_256: 1 }, newBlob: s => ({ getBytes: () => bytes(s) }),
      base64Encode: x => Buffer.from(x).toString('base64'),
      computeDigest: (a, x) => [...crypto.createHash('sha256').update(Buffer.from(x)).digest()].map(b => b > 127 ? b - 256 : b) } };
  vm.createContext(env); vm.runInContext(code || fs.readFileSync(file, 'utf8'), env);
  const send = (subject, files = {}, from = 'Me <me@example.com>', body = '') => mail.push({ unread: true, isUnread() { return this.unread; },
    markRead() { this.unread = false; }, getFrom: () => from, getSubject: () => subject, getPlainBody: () => body,
    reply: t => sent.push({ subject: 'Re: ' + subject, text: t }),
    getAttachments: () => Object.entries(files).map(([n, c]) => ({ getName: () => n, getBytes: () => bytes(c) })) });
  return { env, send, sent, lock: v => locked = v };
}
module.exports = { GitHub, load };
