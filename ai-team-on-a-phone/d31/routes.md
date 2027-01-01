# Who receives the next version?

Exercises for Section 8.8 of the paper. Table 24 has 18 kinds of products, and Table 25 gives the game a check of its own. The list below adds two more: a workbook, and a program of several files handed to a new maintainer. That makes 21 exercises you can run with your own team.

Each row asks what to send first, what to observe outside the editor and what to repeat after a change. Use synthetic records and test accounts. Record a distinct result for every audience.

| Product | First handoff | Evidence from the recipient | Correction and recovery |
|---|---|---|---|
| Website | Versioned files and assets to a preview host, then the approved address | A visitor opens the right version on another phone and completes the main action | Change one label, reopen the same address, restore the previous complete folder |
| Web game | Game bundle, controls and licensed assets to a playtest link | A player starts by touch, finishes a round and restarts without instructions | Update one level, check that a saved session still behaves as specified |
| Installed web app | Manifest, icons and an explicit offline requirement to a test origin | A tester adds it to the home screen, closes it and tries the agreed offline action | Reconnect and inspect the version after an update, including cached assets |
| Service with a database | Staging build, schema and two test roles to an isolated service | Each user can retrieve their own synthetic record, and the other user cannot read it | Revert the application in staging and reconcile records created after deployment |
| Android app | Signed build and notes to a closed test track | An invited tester installs the expected build, completes the task and reports its number | Update in place and check retained preferences, then rehearse a corrective build |
| iPhone app | Signed build to TestFlight, with a separate decision for public distribution | A tester installs and exercises the named build. Check store availability separately if requested | Send a corrected build and verify which build the tester used |
| Store or ordering service | Catalogue, terms, test contact and sandbox checkout to buyer and merchant | Both sides report the same item, quantity, order reference and test total | Cancel a test order and reconcile its status on both sides |
| Article or post | Copy, media, credits, links and revision date to the editor or site | A reader follows a cited source and identifies the edition from a fresh session | Correct a caption, preserve the permalink and record the revision |
| Book | Source, cover, contents and EPUB or PDF to a reader or publisher preview | A reader jumps to a named chapter on a phone and opens its last illustration | Correct one passage, re-export and test the contents and internal links |
| Course | Lesson and exercise to learners, key and grading guide to the teacher | A learner submits a response without access to the key. The teacher can score it | Replace a question and its key together without changing past submissions |
| Presentation | Editable slides, portable copy, credits and private notes to their respective audiences | A colleague opens the charts and last slide on a second screen without seeing private notes | Correct one chart in both exports and reconcile its value with the source |
| Research | Manuscript, data dictionary, redacted records, figures and checks to a versioned archive and the site | A reader reproduces an interval and locates the same version on both surfaces | Update a disputed claim, its input record, figure and change history together |
| Media | Master, channel export, rights record and appropriate captions or transcript to a restricted preview | A viewer checks credits and framing, or a listener checks playback and the transcript | Replace the export and confirm the captions and credits still match |
| Interactive 3D world | Scene, models, textures and touch controls to a browser preview | A visitor loads the scene on a phone and reaches a preset landmark without missing assets | Change one texture and check for stale files on a second device |
| CAD or printable model | Editable design, exchange file, units and one reference dimension to a specialist | The reviewer reopens the file and reports the dimension and discrepancies | Correct the units and issue a new file with the superseded revision marked |
| Building or vehicle concept | Drawings, assumptions and open questions to a qualified reviewer | The reviewer identifies the revision and returns a documented check with open questions | Revise the drawing and track the open questions to an answer |
| AI assistant or bot | Versioned instructions, allowed actions, limits and sample dialogues to a test group | A tester completes an allowed task, encounters a defined boundary and can stop the session | Revoke one simulated permission and repeat both tasks |
| Robot or device | Simulation, control specification and stop criteria to an engineering reviewer | The reviewer reproduces the simulated scenario and stopping behavior | Repeat the simulation after a change, then plan the first physical run with the engineer |
| Business proposal | A public description and a restricted budget, pitch and terms to a named partner | The partner reconciles a quoted price with the budget. Public visitors cannot see the budget | Revise the price across all approved copies and withdraw the superseded offer |
| Workbook | Editable sheet, input units and expected examples to a colleague | A colleague changes the inputs and recalculates both day and overnight examples without copying the displayed answer | Retest an invalid break and an ambiguous equal start and end. Request dates or clarification |
| Multi-file software | Fixed source revision, dependency lock, build instructions, fixtures and expected output to a new maintainer | A fresh checkout builds and passes the same tests without the original chat | Remove an obsolete asset, rebuild from scratch and restore the prior verified package |

## Record one recipient test

Use one line of [trial-log.csv](trial-log.csv) per planned recipient and revision. Set the deadline, task and access expectation before starting. For an excluded audience, a denied read is the desired outcome. For an intended reader, a denied read is a failure. Record an absent return as missing. Do not discard the row. Keep identities, private links and credentials outside the public record.

For one product, report how many assignments passed every required recipient check, divided by all assigned attempts. Also report the separate counts for each type of failure. A blocked attempt still consumes setup time. Report operator minutes per successful release as total active minutes across all attempts divided by successful releases. If none succeeds, give the time spent and mark the ratio undefined.
