/**
 * Phone Coding release kit: a letter to yourself becomes a release proposal on GitHub.
 *
 *   [RELEASE] repo                 files in attachments or === FILE: path === blocks
 *   [PUBLISH] repo                 the same; both words work
 *   [ROLLBACK] repo                propose the last release whose site differs from the current one
 *   [ROLLBACK] repo <commit sha>   propose the site as it was at that commit
 *
 * The script never publishes. It opens a pull request; the owner reads it and taps
 * Merge in GitHub. GitHub Pages serves the docs/ folder of the main branch.
 * One release is one commit that replaces docs/ as a whole.
 */
const SITE_DIR = 'docs';
const MAX_FILES = 200;

function processReleaseQueue() {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(1000)) return;           // another run is still working
  try {
    const cfg = getConfig_();
    const query = 'from:me to:me is:unread (subject:"[RELEASE]" OR subject:"[PUBLISH]" OR subject:"[ROLLBACK]")';
    for (const thread of GmailApp.search(query, 0, 10)) {
      for (const msg of thread.getMessages()) {
        if (!msg.isUnread()) continue;
        const m = /^\[(RELEASE|PUBLISH|ROLLBACK)\]\s+(\S+)(?:\s+([0-9a-f]{7,40}))?\s*$/
          .exec((msg.getSubject() || '').trim());
        if (!m) continue;
        msg.markRead();                      // one letter is tried once
        try {
          if (emailOf_(msg.getFrom()) !== cfg.email) throw new Error('Unexpected sender.');
          if (cfg.repos.indexOf(m[2]) < 0) throw new Error('Repository is not in ALLOWED_REPOS: ' + m[2]);
          const r = m[1] === 'ROLLBACK' ? proposeRollback_(cfg, m[2], m[3])
                                        : proposeRelease_(cfg, m[2], filesOf_(msg));
          report_(cfg, 'Proposal ready: ' + m[2], r);
        } catch (err) {
          report_(cfg, 'No proposal made: ' + m[2], 'Nothing was published.\n' + err.message);
        }
      }
    }
  } finally {
    lock.releaseLock();
  }
}

function filesOf_(msg) {
  const files = {};
  const add = (name, bytes) => {
    const path = safePath_(name);
    if (files[path]) throw new Error('Two files have the same path: ' + path);
    files[path] = bytes;
  };
  const block = /===\s*FILE:\s*([^\r\n=]+?)\s*===\r?\n([\s\S]*?)\r?\n===\s*END FILE\s*===/g;
  const body = msg.getPlainBody() || '';
  let m;
  while ((m = block.exec(body)) !== null) add(m[1], Utilities.newBlob(m[2]).getBytes());
  msg.getAttachments({ includeInlineImages: false }).forEach(a => add(a.getName(), a.getBytes()));
  const n = Object.keys(files).length;
  if (!files['index.html']) throw new Error('index.html is missing.');
  if (n > MAX_FILES) throw new Error('Too many files: ' + n);
  return files;
}

function proposeRelease_(cfg, repo, files) {
  const paths = Object.keys(files).sort();
  const manifest = paths.map(p => ({ path: p, sha256: sha256_(files[p]) }));
  const bundle = sha256_(Utilities.newBlob(JSON.stringify(manifest)).getBytes());
  const entries = paths.map(p => blobEntry_(cfg, repo, p, files[p]));
  const record = JSON.stringify({ bundle_sha256: bundle, files: manifest }, null, 2);
  entries.push(blobEntry_(cfg, repo, 'release.json', Utilities.newBlob(record).getBytes()));
  // No base_tree: files absent from this release disappear from the site.
  const site = gh_(cfg, 'POST', `/repos/${cfg.owner}/${repo}/git/trees`, { tree: entries });
  return openProposal_(cfg, repo, site.sha, 'release-' + bundle.slice(0, 12),
    'Release ' + bundle.slice(0, 12),
    manifest.map(f => `- ${f.path}  ${f.sha256.slice(0, 12)}`).join('\n'));
}

function proposeRollback_(cfg, repo, sha) {
  const head = headCommit_(cfg, repo);
  const target = sha || previousRelease_(cfg, repo, head);
  if (!target) throw new Error('There is no earlier release.');
  const commit = gh_(cfg, 'GET', `/repos/${cfg.owner}/${repo}/commits/${target}`);
  const site = siteTree_(cfg, repo, commit.commit.tree.sha);
  if (!site) throw new Error('That commit has no published site.');
  return openProposal_(cfg, repo, site, `rollback-${commit.sha.slice(0, 7)}-${head.sha.slice(0, 7)}`,
    'Roll back to ' + commit.sha.slice(0, 7), 'Restores the whole site folder from that commit.');
}

// Commits that changed only the README or other files are not releases. This walks back
// through the commits that touched the site folder, to the first one with a different site.
function previousRelease_(cfg, repo, head) {
  const current = siteTree_(cfg, repo, head.commit.tree.sha);
  const list = gh_(cfg, 'GET', `/repos/${cfg.owner}/${repo}/commits` +
    `?sha=${encodeURIComponent(cfg.branch)}&path=${SITE_DIR}&per_page=30`);
  for (const c of list) {
    const site = siteTree_(cfg, repo, c.commit.tree.sha);
    if (site && site !== current) return c.sha;
  }
  return null;
}

function openProposal_(cfg, repo, siteSha, branch, title, details) {
  const base = `/repos/${cfg.owner}/${repo}`;
  const head = headCommit_(cfg, repo);
  if (siteTree_(cfg, repo, head.commit.tree.sha) === siteSha) return 'The site already has exactly this version.';
  const tree = gh_(cfg, 'POST', `${base}/git/trees`, {
    base_tree: head.commit.tree.sha,
    tree: [{ path: SITE_DIR, mode: '040000', type: 'tree', sha: siteSha }]
  });
  const commit = gh_(cfg, 'POST', `${base}/git/commits`,
    { message: title, tree: tree.sha, parents: [head.sha] });
  const name = `${branch}-${head.sha.slice(0, 7)}`;
  const ref = gh_(cfg, 'POST', `${base}/git/refs`, { ref: 'refs/heads/' + name, sha: commit.sha }, [422]);
  if (!ref) return 'This version was already proposed. Open the pull requests of ' + repo + '.';
  const pr = gh_(cfg, 'POST', `${base}/pulls`, { title: title, head: name, base: cfg.branch, body: details });
  return `${title}\n\n${details}\n\nRead it and tap Merge to publish:\n${pr.html_url}\n\n` +
    'The live site changes only when you merge. After merging, open the live page on your phone.';
}

function headCommit_(cfg, repo) {
  return gh_(cfg, 'GET', `/repos/${cfg.owner}/${repo}/commits/${encodeURIComponent(cfg.branch)}`);
}

function siteTree_(cfg, repo, rootSha) {
  const root = gh_(cfg, 'GET', `/repos/${cfg.owner}/${repo}/git/trees/${rootSha}`);
  const e = root.tree.filter(x => x.path === SITE_DIR && x.type === 'tree')[0];
  return e ? e.sha : null;
}

function blobEntry_(cfg, repo, path, bytes) {
  const blob = gh_(cfg, 'POST', `/repos/${cfg.owner}/${repo}/git/blobs`,
    { content: Utilities.base64Encode(bytes), encoding: 'base64' });
  return { path: path, mode: '100644', type: 'blob', sha: blob.sha };
}

function gh_(cfg, method, path, body, tolerated) {
  const options = {
    method: method, muteHttpExceptions: true,
    headers: {
      Authorization: 'Bearer ' + cfg.token,
      Accept: 'application/vnd.github+json',
      'X-GitHub-Api-Version': '2022-11-28'
    }
  };
  if (body) { options.contentType = 'application/json'; options.payload = JSON.stringify(body); }
  const res = UrlFetchApp.fetch('https://api.github.com' + path, options);
  const code = res.getResponseCode();
  if (tolerated && tolerated.indexOf(code) >= 0) return null;
  if (code < 200 || code >= 300) throw new Error(`GitHub answered ${code} to ${method} ${path}`);
  return JSON.parse(res.getContentText() || '{}');
}

function getConfig_() {
  const p = PropertiesService.getScriptProperties();
  const need = k => { const v = p.getProperty(k); if (!v) throw new Error('Set script property ' + k); return v; };
  return {
    token: need('GITHUB_TOKEN'), owner: need('GITHUB_OWNER'),
    repos: need('ALLOWED_REPOS').split(',').map(s => s.trim()),
    email: need('OWNER_EMAIL').toLowerCase(), branch: p.getProperty('GITHUB_BRANCH') || 'main'
  };
}

function safePath_(raw) {
  const path = String(raw).trim().replace(/\\/g, '/').replace(/^\/+/, '');
  const ok = path && path.length < 200 && path !== 'release.json' &&
    path.split('/').every(s => /^[A-Za-z0-9_][A-Za-z0-9._ -]*$/.test(s));  // no dot-folders, no ..
  if (!ok) throw new Error('File path is not allowed: ' + raw);
  return path;
}

function sha256_(bytes) {
  return Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, bytes)
    .map(b => ('0' + (b & 255).toString(16)).slice(-2)).join('');
}

function emailOf_(from) {
  const m = /<([^>]+)>/.exec(String(from));
  return (m ? m[1] : String(from)).trim().toLowerCase();
}

// The subject uses none of the command words, so a report never starts another run.
function report_(cfg, subject, text) { MailApp.sendEmail(cfg.email, subject, text); }
