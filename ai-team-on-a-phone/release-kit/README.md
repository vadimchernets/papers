# Release kit: from a Gmail draft to a live page, with your own tap in between

You send yourself a letter with the finished files. A free Google Apps Script in your own account puts them on GitHub as a proposal (a pull request). You read it on your phone and tap **Merge**, and GitHub Pages publishes the site.

**Status.** All 21 tests pass against a simulated GitHub and Gmail (`node --test`, no packages needed). The kit has not yet been run against live accounts. Try it first on an empty repository.

## Set up once

1. Create a public GitHub repository, for example `my-site`, with a README.
2. Put a `docs` folder with any `index.html` in it. In Settings → Pages choose *Deploy from a branch*, `main`, `/docs`.
3. Create a fine-grained personal access token for this one repository with two permissions: *Contents: read and write* and *Pull requests: read and write*.
4. At script.google.com create a project, paste `Code.gs`, and add these script properties:
   - `GITHUB_TOKEN`: the token. Keep it only here, never in a draft or a chat.
   - `GITHUB_OWNER`: your GitHub name.
   - `ALLOWED_REPOS`: `my-site` (several names are separated by commas).
   - `OWNER_EMAIL`: the Gmail address you send from.
5. Add a time-driven trigger for `processReleaseQueue`. Every five minutes is enough. Consumer accounts get 90 minutes of trigger time a day.

A script editor is awkward on a small screen, so expect this part to be the slowest.

## Use

| Letter to yourself | Result |
|---|---|
| Subject `[RELEASE] my-site`, files attached | A proposal with the list of files and their checksums |
| Subject `[PUBLISH] my-site`, files attached | The same; both words work |
| Subject `[ROLLBACK] my-site` | A proposal to restore the last release whose site differs from the current one. Edits of the README in between are skipped and kept |
| Subject `[ROLLBACK] my-site 1a2b3c4` | A proposal to restore the site as it was at that commit |

`my-site` is the name of the repository, and `1a2b3c4` is the number of a commit. Write down the commit of every release you have checked: with the number you can return to any of them, and after one rollback the number takes you further back.

In a public repository a proposal can be read by anyone before you merge it, so attach only files that are ready for readers.

Instead of attachments, the letter can hold text blocks:

```
=== FILE: index.html ===
<!doctype html> ...
=== END FILE ===
```

Attachments have no folders, so a file in a subfolder needs a text block with its path. Prefer attachments for code, because mail programs may reflow long lines of text.

After you merge, open the live address on your phone. A merge shows that the files reached GitHub; only the open page shows that it works.

## Why the last tap is on GitHub

An assistant with permission to send mail can send you a letter from your own address. The sender check therefore cannot show that *you* approved a release. Here a letter can only make a proposal. Publishing needs a tap in another account, which the assistants in your mailbox do not hold. Do not give them the token or access to this GitHub account.

## Limits

- Static pages only: HTML, CSS, JavaScript, images.
- GitHub Pages sites may be up to 1 GB, with a soft limit of 100 GB of traffic a month, and the service is not meant for running an online business or shop.
- If two proposals are open at once, merge one, close the other and send its letter again.
- From 1 February 2027 Google requires AI agents to reach Workspace through its MCP servers or command line. This script is fixed code with no AI in it, and no Google statement about this exact case was found.
