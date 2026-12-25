# TheRicher v2 Handoff

Updated 2026-12-24. Earlier deployment and research detail below is historical.
Workspace C:/Users/Public/Documents/thericher-v2.
A=D:/thericher-v2/model-artifacts; M=D:/market_data.
History/contracts/debits: Git8b1db436/99af01f4 and immutable external APIs.
This is working memory for the engine/Paper loop, not another evidence registry.

## Dec25 02:28 KST Intraday Readback

- Exact `intraday-head-20261224T1728013475454Z` started at
  17:28:01.347545 UTC and ended at 17:28:14.039859 UTC, nonzero.
  The immutable invocation reader recomputed the bound start SHA256
  `182ed0b60ed704180677ad4f20b2649b65e51b63b88234b992809e6b7e3266ac`;
  terminal SHA256 `3012d9c16bc9de3e322e02f0194490961cd8021437f4998cd74f5aa8b394125d`.
  The exact same-run schedule receipt (SHA256
  `a75faa6511b847ee4ce31e47959d8da91e1d8f6e2fed411dafc4eb66608af109`)
  and its capture binding (SHA256
  `8d1c3f6ac450be5a1ed36465efc31a62eef4566f1cf85aa2224431aff2c06f46`)
  confirmed both QQQ and SPY rejected as `token_request_not_due`. No
  new bars, provider finality or decision-time availability established
  by this run. No replay or token reset.
- The scoped quiet-launch receipt `ccd280845cd34b20b4c27b38ec4d17a0.json`
  reported `worker_returned` at 17:28:14.457150 UTC (SHA256
  `563a58b11b811956b2e426ad7455fe38bf2620e74e741123ffb9191a00515eb4`).
  The separately validated 17:27:09.210225 UTC snapshot receipt was
  read-only and no-submit (SHA256
  `e1effd46b9ee22eb00e1073c12e92f7f446278156747fabc5342f0849711c7de`).
  This is timing corroboration, not exact token-writer identification.
  The live route was not observed; do not invoke the expired observer.
- The separate fixed20 result at `20261224T215001.944288Z/result.json`
  in the existing postclose runtime reported `COMPLETE` and 40 accepted
  queries (SHA256 `30f299e0bf1a90c4e11c2ae9924480b35d16b3059453353072bf34fbf90f42c1`).
  It has no terminal reference and does not qualify the future replay.
  The exact previously unclassified H20 actor was still present on
  Dec25 readback; no custody read, sell preparation or budget change.

## Dec24 Existing Paper And Data Readback

- The Dec24 14:50 UTC nightly Paper opportunity has returned. The existing
  source-safe reader validated its exact fresh launch to host binding and
  the exact container's reported absence after cleanup.
  Launch: `A/execution/nightly-typed-recovery-deployment-20261017-v1/scheduled-launch/20261224T145128276379Z.json`,
  SHA256 `a84a944f3a527962bd2cb76293701111b45afb16599423be1c4d0bfe90746e88`.
  Host: `A/execution/current-daily-portfolio-dispatch-v1/20261224T145128267414Z.json`,
  SHA256 `3ef9e157859ae4aa82a76316c67ea54ea2b09c1cd23fdf187a1303410b7ac938`.
  All 12 visits returned `pending/exact_cycle_advanced`; 63 GET starts and
  one token POST, with no new buy, sell or cancel POST starts. Zero daily
  market GETs. These are request-start counts, not fill or inventory evidence.
  Prior acknowledgement, owned positions, fees, settlement and net PnL remain
  unknown. The original shared basis, reservations and exits are unchanged.
  This validates the dispatch chain, not cryptographic Scheduler origin,
  relevant shared-bank writer exclusion, or H20 custody.
- The existing nightly Paper owner's Dec23 14:50 UTC opportunity produced a
  validated source/time-bound launch-to-host receipt, not a Scheduler-exit
  inference. Exact host `A/execution/current-daily-portfolio-dispatch-v1/20261223T145139696050Z.json`
  SHA256 `f7bca5f07b23667ecb48db0d9100e98774cf9c1359613c1334cf228e147725b3`;
  launch `A/execution/nightly-typed-recovery-deployment-20261017-v1/scheduled-launch/20261223T145139728035Z.json`
  SHA256 `105db337d28ca2c3dd6beb5c2335fc8e59435ff84a3b91caa7281a4405ca977d`.
  All 12 recorded visits returned `pending/exact_cycle_advanced`. There were
  72 GET starts and one token POST; no BUY/SELL/cancel POST starts in this run.
  This does not prove earlier order state, exact fills, owned inventory, fees,
  settlement or net PnL. Do not substitute orders or change the shared basis.
  Source check: the portfolio cycle returns `exact_leg_advanced` after a
  nonterminal leg invocation without projecting the native result. The daily
  session maps it to `exact_cycle_advanced`; neither label proves a transition.
  Do not cut reconciliation visits based on it. For a successor diagnostic,
  use the already-returned allowlisted native phase/reason (no additional
  broker query) and update its exact receipt reader in the same release.
  The tracked successor now projects retained intent/control, unresolved
  submission, direct acknowledgement, exact order-link recovery, rejection
  and cancellation/expiry work as bounded pending reasons. It does not
  change visit pacing, state, risk or wire requests. Original frozen AST
  extraction accepted all ten successor reasons, including the legacy label.
  The installed Oct17 profile is unchanged. The pinned worker, host validator
  and reader profile must qualify together on the deployed source tree; do
  not overlay unrelated custody changes or assume old parsers can roll back
  after newer `plan_quote`/stock-owner records have been written.
  Separate diagnostic-only Docker candidate built from the exact installed
  Oct17 image, applying only the three production-file changes from 11076f61
  to its frozen source. All 474 source members matched the base plus those
  three changes; seven invented phase/reason cases and all ten categorical
  receipts passed the host and offline validators. Both entry points were
  inert by default with network disabled and no private mounts. Exact
  `A/execution/nightly-pending-visit-diagnostic-20261224-v1/INERT-RESULT.json`
  SHA256 `3ad4b05e8d990ff632b5b6b2ecdfd8aa3fdca1991ac74772b65322f261ddcb9b`.
  This is a build candidate, not an installed release. Still bind the exact
  quiet launcher/reader profile and confirm relevant owner closure and
  private format compatibility before any migration. Original task unchanged.
  The matching credential-free host snapshot is now under that package's
  `public-source`. The original frozen driver's source validation accepted
  all 474 members and produced the exact 472-member worker source map.
  `HOST-SOURCE-READBACK.json` SHA256
  `0a117294497f9a3d7f01371274f7a38318249cd055221afec55324ba27b4c4ae`;
  `source-inventory.json` file SHA256
  `d16cfb3e479e40fbaa22c51f15911aadfef358b305dd17f7ccf784d376b3127b`.
  The readback did not load the launcher, private settings or broker client.
  The same package's `cutover-preflight/SOURCE-PROFILE-RESULT.json`
  SHA256 `c83fb00252091c1f460cfd088ca57c1412ab266d923268cef9e26f960cdad51a`
  binds the staged driver and quiet launcher to the candidate image.
  The original independent reader's full source check verified that profile
  and its ten pending categories. There is no runtime authority, deployment
  record or installed action at this path. The historical reader continues
  to use its original immutable profile.
  `cutover-preflight/ACTION-ONLY-READBACK.json` SHA256
  `00042be4240608e6fe37de10ff1f1cbcc7f39608e6b4efc55e5a9fedf6e76257`
  matched the actual registered definition to its frozen rollback and recorded
  the API7 ACL digest. The offline change replaces exactly one launcher path
  in the existing action's arguments; four triggers and every other field
  remain unchanged. Reversal restores the original bytes. No definition was
  registered. Zero Scheduler instances at the check do not prove current
  original-process/descendant/container or shared-writer closure. The exact
  installed Oct17 and candidate sources also passed a side-by-side invented
  pending-submit restart: the same unresolved result, one stub reconciliation,
  no submit/cancel, and identical persisted pointer, budget and journal bytes.
  Only the diagnostic changed to `pending_submit_unresolved`.
  `A/execution/nightly-pending-visit-diagnostic-20261224-v1/restart-parity/RESULT.json`
  SHA256 `3749e908edd6d867980e2c4898b54d06f1b3ece149f9d3773a2283afeebadc7f`.
  This reduces rollback uncertainty from the delta, not from existing shared
  custody records that may already be incompatible with Oct17.
  Accounting capability: the pinned [official KIS workbook](https://apiportal.koreainvestment.com/files/download/apiCollection/API_COLLECTION)
  marks overseas period profit and settlement-date balance as unsupported
  for virtual accounts. Its separate Paper order/fill history is supported,
  but the order-number request filter is not; continue exact local matching
  of returned records. Public evidence only, no credential or account API:
  `A/execution/nightly-pending-visit-diagnostic-20261224-v1/PAPER-ACCOUNTING-PUBLIC-CAPABILITY.json`,
  SHA256 `4cf48991f4b3b5b7b4aa1640d2aa0b2a18433814d9a90f0c496a273481391f2d`.
  Do not send a real TR ID or its guessed Paper equivalent. Exact gross
  fill cashflow and explicitly modeled costs remain separate from booked fees,
  settled cash and net PnL. To close the latter require documented Paper
  accounting evidence that can be joined to the owned fills; no claim that
  those two real-only endpoints can supply it.
  Optional cost comparison with the H3 assumption:
  `A/execution/nightly-pending-visit-diagnostic-20261224-v1/modeled_cost_readout.py`,
  SHA256 `66715f88d91bba71eb1b90d36220dc2529fd9ee2cde4dd0e58ec94d89b578b13`.
  It projects a 25 bp-per-side modeled sign from one positively attributed,
  closed-flat owner with exact buy/sell totals, not an open or pending owner.
  Eight invented cases and Ruff passed, including a sign flip and exact
  break-even. Not hooked to the scheduler or private custody; charged fees,
  settled cash and booked net PnL stay unknown. KIS [HTS export help](https://securities.koreainvestment.com/pro_help/7451.html)
  describes transaction exports in general, not support for the virtual
  overseas account. Confirm availability and exact order join before using
  any operator-supplied statement; never ingest a real-account export.
  The now-consumed Dec24 owned opportunity was 14:50 UTC (23:50 KST),
  within the [NYSE Dec24 early-close session](https://www.nyse.com/trade/hours-calendars).
  Use the existing `read_owned_dispatch.py` with that exact UTC lower bound
  after the window. No manual invocation or schedule edit.
- Existing fixed20 postclose Data reported Dec23 complete (80 accepted GETs,
  one token POST, no retries, PG and GOOGL each 390 RTH labels). Public result
  `A/infra/current-rth-executable-spelling-recovery-20261020-v1/release-r1/runtime/runs/20261223T215014.644291Z/result.json`,
  SHA256 `252c739131b29e1925eab228e11501267a4ac52a39b0246e78ad1939d87b86e3`.
  Counts do not prove daily OHLC parity. The Oct16 PG row failed minute-to-
  daily parity despite 390 labels, while GOOGL matched. See
  `A/data/current20-oct16-d1-minute-consistency-20261017-v1/RESULTS.json`.
  The old/current same-anchor PG MODP1 comparison changed OHLC in 100/100
  shared rows without changing volume. The separate fresh/current same-anchor
  PG comparison matched 100/100. This is one revision witness, not a measured
  distribution of typical revisions or evidence of current-day finality.
  `A/data/current-kis-daily-adjustment-basis-20261102-v1/MEASURED-WITNESSES.json`
  SHA256 `535c6f22c1b9cccc5bcaf725bad100c448d9b67f28143c551b7bec0b16a2483c`.
  A DEV-only reread using the exact historical parser found all 99 adjacent
  PG simple close returns differed, but none by 1 bp or more, none changed
  sign, and all paired rounding intervals overlapped.
  `A/data/current-kis-daily-adjustment-basis-20261102-v1-pg-return-sensitivity-dev-v1/RESULT.json`
  SHA256 `2b1633e115804ce6f05dba8667fad07635d35612eaf0a86a8374909291539dbd`.
  Separately, the existing Oct16 minute-to-daily receipt had 20 comparable
  routes; of the three matching on close, two failed at least one O/H/L
  field, both exactly and at the receipt's representational tolerance.
  This counts retained flags only. Neither result qualifies full H123
  features, other dates, provider finality or execution targets.
  The still-installed fixed20 owner and its pinned calendar resolve Dec24
  to 210 regular labels and Dec28 to 390; this is planning, not capture.
  The exact Dec23 fixed20 runtime result has no terminal reference. Its
  source can also report cold COMPLETE without publishing a new terminal,
  so timestamps and matching coverage do not establish the run-to-data join.
  Uninstalled `A/data/fixed20-terminal-ref-candidate-20261225-v1/consumer/consumer.py`
  SHA256 `574b751867536fce6a124377010638bbad59d02f8715775bfe91e18ee3ced4e0`
  returns exact terminal path, size and digest only from fresh publication
  after terminal/state readback and a final lease check. The existing runtime
  result writer carries the reference; cold results do not claim one.
  Five invented tests passed (including interruption, drift and lease loss);
  candidate `--run` is deliberately inert and installed source is unchanged.
  A future qualified release still needs exact appointment, process/exit and
  runtime-result binding before following the terminal to accepted pages.
  This enables a future same-source measurement, not provider finality,
  exact official opening prices or a substitute for the January MODP1 input.
  The r2 source-only sibling's `runtime-pins.json` SHA256 is
  `5853618fac770c9d55ffd7dc5bc2b501465e624500ed564f00e0d45204a030b3`.
  Independent readback matched all 37 members. It pins the actual Docker
  executable and Linux named-pipe endpoint for the existing metadata query,
  rejects selector overrides before dispatch, and binds the PowerShell
  image. Native PowerShell tests used inert fakes; no installed action
  changed and operational `--run` remains blocked. The installed old Job
  uses the Windows job-memory limit, not kill-on-close, and its metadata
  child can resolve a Docker grandchild by PATH. Preserve positive old
  owner/descendant closure as a separate requirement before migration.
  Dec24 machine readback: the Dec23 retained fixed20 parent and its visible
  direct children were absent, not proof of detached-child closure. Fixed20
  still owns 21:50 UTC; both fixed20 and intraday head allow catch-up, and
  the head Task limit is 90 minutes. Do not infer exclusion from next-due
  times. The fixed20 capsule has a cross-OS atomic token-start guard, but
  its GET pacing uses the shared legacy native lock. Keep relevant-owner
  checks; disjoint proven nonwriters need not be quiet. No action changed.
  Claude scope challenge:
  `A/data/fixed20-terminal-ref-candidate-20261225-r2-v1/CLAUDE-WRITER-SCOPE-20261224.json`
  SHA256 `b672303d809ac339de28ec8c7e40d59165caf83c22c414670ee27213e67d8841`.
  Separate Dec29-31 short-swing research uses native fixed20 marks:
  `A/research/fixed20-as-observed-swing-20261229-v1/adapter.py`
  (SHA256 `ca3987e26f018f18a1e8dd289cce8c9e5e4227bc3c8d8817810e11ff918b0aad`).
  Native calendar plans returned 20 routes and 390 labels on all three dates.
  The invented native Grid replay and five refusals passed, including a
  cold result, a crossed signal terminal and a late publication. Actual
  r2 producer, independent closure for each result and authenticated
  pre-open publication remain unbound. No inputs or outcomes opened.
  `agents/engine-research.md` freezes the marks, costs and comparisons.
  Separate NAS100+SPY daily owner is source-blocked: its installed
  `A/data/current-native-daily100-spy-context-runtime-preparation-20261029-v1/technical-r1/SOURCE.json`
  SHA256 `61a9e50887aa88a47ee8de6cfd6ed3f4570143e2a53505f632914676347c4011`
  still pins the pre-H3 `kis_market_data.py` and `kis_paper_data_capture.py`
  at workspace paths. The two current SDK changes are opt-in `rsym` checks;
  the NAS100+SPY owner leaves them off. For Dec24 and Dec28, all 101 query
  documents and keys and the session/cursor contract matched the original
  in a credential-free comparison. Do not patch the consumed source or
  install from a hash refresh alone. Preserve the 06:40 KST trigger and
  original request/cursor limits; reconcile actual prior owner and competing
  collector state before migration. Pair QQQ/SPY is not a substitute.
  Inert sister overlay `technical-r2/SOURCE-OVERLAY.json` alongside that
  release, SHA256 `e6ffba0ee94625931e82c652211c606c4ab191a98bb397ba68d68b3aca000961`,
  joins both replacements to the exact parent. All 75 effective pins
  matched; altered parent and SDK pins refused. It is not a launch input.
  Future activation must account for a same-date consumed/pending cursor
  under the older predecessor NAS100 root, not only the technical-r1 root.
  An interrupted publication can also leave the stock pointer without its
  accepted-SPY context binding; do not call that fully verified or replay it.
  Claude advisory: `technical-r2/CLAUDE-VERDICT.json`, SHA256
  `b750dd2a55ac33057e0931cfcfc084499b74fb7d0e0dc68cf4dac9c7ce33d1be`.
  Uninstalled `technical-r2/SOURCE.json`, SHA256
  `6e044349908b25b245c6f7fe7541a8d8dab8a83fe2174d624f2d54c451d84701`,
  verified 79 pins. It keeps actual evidence under technical-r1 and native
  fixtures under technical-r2. Supervisor and direct worker refused actual
  mode before runtime/config I/O. An isolated invented same-date unclear
  closure and held-lease case did not launch, overwrite or resume. This
  does not discharge either cross-root or accepted-SPY publication issue.
  Separate uninstalled `technical-r3/SOURCE.json` SHA256
  `e5574a55c6284507b7660b942ddf2456d2ab1f9f62e255009811fb1f2baf29d4`
  verified 80 pins and refuses actual activation. Same-date readback now
  withholds combined success if accepted-SPY context is missing or binds a
  different stock manifest. Five invented supervisor cases covered absent,
  stale and wrong-body binding, valid no-API verification, and partial
  no-retry. No child, provider or replay; input hashes stable and scratch
  removed. R4 addresses the remaining JSON type/duplicate-key issue below;
  predecessor and overlapping collector closure are still unproven. Claude
  advisory `CLAUDE-SPY-RESTART-VERDICT-20261224.json`, SHA256
  `34b2d053241f9c3bac7f323549efcc9d299eaad5e19df1a0940b5697b0f47e7d`.
  The separate `technical-r4/SOURCE.json` SHA256
  `67c10fa1d61caa0c7a0c67194fd1ba57e0a3e5478686cdee82cc0fc53b98d088`
  supersedes r3 for that JSON check only, with all 81 source pins verified.
  Duplicate keys, boolean/integer type mismatch, NaN and overflow refused;
  a correctly indented historical binding passed without a replay or input
  write. Actual launch remains refused and both original data roots are
  unchanged. This does not establish predecessor or collector closure.
  Uninstalled `technical-r5/SOURCE.json` SHA256
  `08a769547da2abb73f087fcfbd28ebed33504b4451c753edce260180e96c663a`
  verified 82 pins. The writer now holds the existing publication lease
  and verifies the immutable stock manifest plus any accepted-SPY binding
  before advancing either pointer. Invented interruption before the first
  pointer retained the original; interruption between pointers left a
  complete top-level pointer and no refetch on same-date readback. The dated
  secondary can lag; this is not a transaction over two files. A correct
  historical indented binding was reused byte-for-byte. Actual entry still
  refuses before config or runtime I/O; no owner, schedule or data roots changed.
  The predecessor was registered, then replaced before its next scheduled
  run. Exact transition `A/infra/daily100-spy-context-action-upgrade-preparation-20261029-v1/PARENT-FRESH-PROOF-01.json`
  SHA256 `45861d84ea48672f5f6d5d480c66419cefcfac31744f3af4e984bc396dc87850`
  records scoped closure at the Oct29 switch, not a never-registered
  assertion or current collector exclusion. It did not inspect dated
  predecessor cursors. Current Scheduler still points to technical-r1
  source `61a9e508...` with the unchanged 06:40 KST next slot. A new
  repin needs fresh exact owner closure and the original scoped gates;
  preserve any unknown predecessor debit.
  The installed intraday-head and daily routes name the same timing root
  under the configured Compose default, but use different collector leases.
  No retained head container proved its actual bound mount. A mountless,
  network-disabled inspection of the previous head image confirmed
  legacy token locking only, unlike the workspace atomic directory guard.
  Evidence under `A/data/intraday-head-token-guard-overlay-20261224-v1`:
  `INSTALLED-IMAGE-SOURCE.json` SHA256
  `a5c0e510f436030bb4aa9b180814fdd72583e01d4434e7c048edf707053d1801`.
  The image overlay adds only exact Git `5bcf002e` token guard bytes.
  The inert test preserved the collector bytes and then-original tag,
  refused a held guard without removing it, and verified the 300-second
  mark. `CANDIDATE-TOKEN-GUARD-RESULT.json` SHA256
  `f1b4d0709c5b0e912944193aa8da70a711ef6ec938c9eb844a726314d4c2f613`.
  Windows and Docker also shared an isolated D: fixture: the live Windows
  guard blocked the Docker claim, and Windows honored the later Docker
  mark. `CROSS-RUNTIME-TOKEN-PROOF.json` SHA256
  `f3a4060a5501fa7ba62167949bcefa5b4de7814cb6fad4e8aafcc798d6dc0bf4`.
  Deployed only the `thericher-v2-kis-paper-intraday-head` image alias after
  exact prior quiet-owner return, Docker destroy and current scoped closure.
  The independent historical Windows PID/birth was not retained. Task
  definition, ACL, rollback image and 00:29 KST next slot were read back;
  no task or collector was invoked. `PRODUCTION-ALIAS-READBACK.json`
  SHA256 `9de12a26e721e41bedfc62d746e700ebc33733554ef7d5deb9e25eceb3a3edcf`.
  Serial 270 passed; fresh parallel `r-1b2473a5` 21,799 passed/26 known
  Windows-link skips, eight worker roots checked, exact child and lease
  removed. Ruff and default/research/accounting Compose passed. The
  existing 23:50 KST Paper owner
  was not changed. Rollback (only with current closure) is the exact previous
  digest retained at `localhost/thericher-v2/intraday-head-token-overlay-base:20261224-v1`.
  The Dec24 15:29 UTC head run used the expected overlay image. The scoped
  live observation joined the exact started receipt to the capture container;
  it does not prove Scheduler origin or the host mount-source identity.
  `A/data/intraday-head-live-overlay-observation-20261224-v1/ACTUAL-LIVE-RESULT.json`
  SHA256 `8938d82f5585e6cd53d6e2c4b8f625836b6eeed399b7ac49ceb89f0008a998c4`.
  Validated same-run terminal/capture recovery rejected both QQQ and SPY
  with `token_request_not_due`. The stable 15:27:04 UTC token-start mark
  makes the 300-second collector interval due at 15:32:04, after the terminal.
  A marker-present read-only observer success at 15:27:09 was independently
  validated; timing corroborates contention, but the timing file has no
  writer identity. Only the exact receipts prove the recorded outcome.
  The existing 16:27 UTC observer also returned `complete` and read-only,
  no submit capability, at 16:27:08.979268. The exact offline reader
  validated its bridge binding; the stable shared timing mark was
  16:27:03.796638. `A/execution/kis-paper-snapshot-observer/20261224T162708979268Z-7b2fb94c-8c70-42a3-a72f-b54371efa19a-complete.json`
  SHA256 `e32fed53971fbf2cff9133b267e333636069bf67cf1227e940369f774aedb159`.
  This is marker-present provenance under an assumed-honest host, not
  writer identity or cryptographic Scheduler origin (Operational logging
  disabled); it does not predict the next slot.
  `ACTUAL-RECOVERY-FACTS.json` in the same directory, SHA256
  `9ba5d27110ab10b3bdee394590aed754ec650327557c982c41a7c6ea1082e1ea`.
  No replay, lock reset, provider finality, decision-time availability, or
  useful bar publication was established. A collector-scoped 60-second
  candidate with a short wait for a known due time is under review for the
  next owned opportunity, not deployed. Keep the observer, old defaults,
  shared atomic mark and other owners unchanged.
  The collector-only component
  `A/data/head-session-one-shot-token-gate-20261225-v1/head_token_gate.py`
  (SHA256 `c90f46cb73a6d05662f69d4a2f36cd5ce3f4499375c2e730d401a197f411b49d`)
  keeps both locks, refuses busy or missing/null timing state, waits at most
  once for a known due time (requested sleep at most 15 seconds), and permits
  only one claim attempt across both targets. Native transport tests passed
  21 invented cases, including admission loss, failed POST with no retry,
  and bearer reuse on success. The pinned deployed image also passed
  `linux_lock_smoke.py` SHA256
  `b7608f0fa65f9c48af0f252b8eb7f47b086658082b67af402cac663e4d75c7ec`
  on invented state, network-none and RO root, with contention refused,
  exact three-second wait, one claim and the owned container absent.
  This is not a deployable collector image. The installed launcher passes
  a schedule run ID, not a protected live owner callback or absolute
  deadline. Bind both at the native token effect in a qualified release;
  no implicit admission, manual replay or changed observer coverage.
  The consumed 15:29 UTC capture has a matched quiet-child return and one
  matching capture-service lifecycle with the container absent on readback.
  `ACTUAL-CLOSURE-FACTS.json` in the live observation directory,
  SHA256 `67339fa8e152297e7d9208d05cd627592164b13151dcd83f0683e59350d973b3`.
  This does not prove the entire native tree, daemon continuity or bank
  admission. The linked head action is not capture-only: collection success
  can enter prospective QQQ preview and the SPY `--execute --cancel-after-submit`
  profile. Preserve existing exits and dispatch scope. Do not release the
  calibration as a harmless alias change; validate it in a fresh bounded
  capture-only owner, with no account credentials, bank mounts or Paper
  dispatcher and positive exclusion of the original collector. Keep its
  output out of the existing Paper decision path, but preserve the live
  shared token/request timing root. Claude's categorical challenge and
  reversal condition are in `CALIBRATION-REVIEW.json` beside that observation,
  SHA256 `05c3af9914972baa00793c5350aac0295f059dc1256da977f9a849b72b822f97`.
  The existing head capture acquires Linux `flock` on `.backfill.lock`
  before collecting. An invented file on the pinned Docker head image
  proved that a writable directory bind and a read-only file-only bind
  contended on the same lock across containers, and acquisition returned
  after holder exit. `A/data/head-calibration-shared-cache-lock-20261225-v1/RESULT.json`
  SHA256 `e0ca3e7a019a96f7846025bea00692e6e62b8eee8efaa8494b8a3ffb131d8374`.
  A calibration may use this existing lock without mounting market rows
  only after binding the live, unchanged lock object and the same Linux
  backend. This is not Windows/Docker interoperability, original owner
  closure, or exclusion of any other collector, bank writer or observer.
  A real metadata-only Docker probe at Dec24 16:19 UTC bound the ordinary
  Windows `intraday-head/v1/.backfill.lock` leaf, not its containing cache,
  to one native Linux read-only file mount on the pinned endpoint/image.
  Host file identity and endpoint ID were stable across the probe; the
  container was removed and read back absent. No lock or payload read.
  `A/data/head-calibration-shared-cache-lock-20261225-v1/ACTUAL-MOUNT-METADATA.json`
  SHA256 `967c732314e561e311330f55b7ebe2bc90044f9122819170a5996a004af68694`.
  This qualifies the real file-only probe shape, not the existing owner's
  live mount, daemon boot epoch or a lock held through capture effects.
  A second actual metadata probe verified that a read-only bind of the
  real v1 directory and the separate read-only bind of its lock file
  resolved to the same Linux device/inode and timestamps. Removed probe
  confirmed absent; no payload read, lock acquisition or provider call.
  `A/data/head-calibration-shared-cache-lock-20261225-v1/ACTUAL-MOUNT-ALIAS.json`
  SHA256 `154a5c3905c9081a0506f6eb43f3a75923f12604776806efcffa544ceb983499`.
  Actual existing owner mount, exclusion and effect-time cutoff stay unbound.
  The source-only observer for the existing Dec24 17:28 UTC slot is
  `A/data/intraday-head-mount-attestation-20261224-v1/observe.py`
  SHA256 `783018f8123fe6c8675eae668f2ed013d36f41f456ff4dba7a83959b9c4865bf`.
  It uses the existing categorical started receipt and brackets read-only
  Docker mount metadata against exact live owner/endpoint and ordinary
  Windows lock identity. It refuses outside 17:28:00-17:29:00 UTC; no
  manual Task, collector launch, guest exec or polling. Source validated,
  not invoked. Even a match is route configuration plus a prior shape probe,
  not live guest inode proof, held ownership, or permission to capture.
  Claude favored the isolated attach protocol with live authority per ACK;
  keep independent Job and exact daemon-side closure requirements.
  `A/data/head-calibration-shared-cache-lock-20261225-v1/CLAUDE-DUPLEX-SCOPE-20261224.json`
  SHA256 `935146c9868f1853fb0e01d4e42cc4d1d72ca000964223c3a58aa34585cd8fbd`.
  The Data-only host exchange
  `A/data/head-capture-only-owner-channel-20261224-v1/host_exchange.py`
  (SHA256 `2ad1197938dfcf52c4d5bec393bd2ed9c5452f414a6160fdceac1042b79743cc`)
  serves an existing exact attach, checks the host policy before every
  ACK and sends no account packet. Invented OS pipes passed normal
  exchange and refused host loss and premature EOF. The exact owned
  launcher, live caller/lease and independent daemon closure are still
  required. No KIS, container or task was started by that pipe check.
  Its Data-only guest counterpart
  `A/data/head-capture-only-guest-channel-20261224-v1/guest_channel.py`
  (SHA256 `462c1192dab3d8379e4de15aaadbdafd149a8446e53d767185f7e0333abf6707`)
  matches the native receipt digest and withholds terminal on an invented
  last-effect denial. The native Docker fixture also passed six ACKs,
  exact fixture PID 1/CID, a held invented Linux lock and guest removal.
  `A/data/head-capture-only-guest-channel-20261224-v1/NATIVE-ATTACH-RESULT.json`
  SHA256 `6b8117316010a7067edc31bcb47936e47a72b1e0864fbee81eea3150024a7661`.
  Network disabled, no market or custody mounts. The fixture does not
  qualify the actual legacy route, production Job or capture admission.
  The capture-only native callable
  `A/data/head-capture-only-callable-20261225-v1/capture_only.py` SHA256
  `e0fd7db78694ba9dde9e4d496caed890ba3dc8eaa15aa7edac81b20410ed8f0a`
  accepts an independently held appointment, fresh quarantine root and the
  existing shared timing root. It uses the one-shot gate for one QQQ and
  one SPY page and rechecks ownership and deadline immediately before HTTP
  open. No dotenv fallback, head schedule binding, runtime projection or
  Paper dispatcher. Ten invented-HTTP cases passed, including refusal when
  admission changes after pacing. It has no CLI or operational default.
  Its sibling `locked_capture.py` (SHA256
  `2aba2d9aef564bb3ff9272a5f219307bd09208598cd1a0ce00cd44f0e3955901`)
  holds the original lock read-only across capture. Fourteen adapter cases
  passed. A network-disabled run on the pinned head image, with an invented
  file and explicit `/app/src` import root, refused native contention, held
  the lock through two capture callbacks, and released it on return. The
  callbacks were invented; bind the actual host lock to the guest mount on
  the same backend, and prove live owner exclusion and cutoff before
  config or HTTP. No install or real capture has occurred.
  Token exclusion does not exclude GETs from an authenticated collector.
  The future 06:40 replacement still needs an effect-time check
  of the actual 06:20 collector return, detached closure and no eligible
  catch-up; unknown means defer without config load, provider call, timing
  reset or replay. The installed daily source does not perform that check.
  Source review confirmed that terminal readback plus a current census
  cannot exclude a newly eligible head catch-up. Reuse one protected
  host-side `FoundationOwner` before either scheduled collector loads config,
  in addition to each existing cache lease. Do not wrap the launch in its
  unconditional context-manager cleanup: if detached child closure is
  unknown, keep the lease. Native invented proof
  `A/data/shared-collector-lease-native-preflight-20261224-v1/NATIVE-FIXTURE-RESULT.json`
  SHA256 `49289cf014d3851394534e799da5c7e511ef004c4cf4897ce7018f374411423c`
  saw an independent contender refuse, normal release without a child,
  and claim retention after killing an owned fixture holder while its
  labeled container remained alive. Child closure did not auto-reclaim.
  Scratch closed; network, custody and provider were not used.
  Claude verdict in that package, SHA256
  `26cb0b447041c91235fdc389cba5ccda3f72789902555c5478eeb1fa63d4f8a9`.
  The same package's `check_compose_closure.ps1` (SHA256
  `e185088a62a7b136918908c11cd76ae4325dd28ea5043ec6046231636da2313d`)
  exercised the head runner's Compose `run --rm --no-deps --pull never`
  form with a unique `--name` and invocation `--label`. The inert service
  used the pinned image with `/bin/true`, no mounts and network disabled.
  `COMPOSE-CLOSURE-FIXTURE.json` SHA256
  `e0bb4c22713a2748b238d3061952ee53a269e0a6a51084da4552084e8cbf5ab1`
  reports a single matching container ID across create/start/die/destroy,
  with matching daemon ID and no residual label match. This demonstrates
  normal Compose lifecycle observability, not daemon continuity or closure
  of any installed action. Missing or ambiguous events cannot release the
  shared lease. In the current head source the binding belongs on the
  `session-capture` call, not output readers.
  Staged `head_capture_lease.py` SHA256
  `c2fcc4b60df9a3880ee8683a40f4e0706b4aac229e50ec62017a54e372a03b7f`
  claims the host lease before Compose starts, records owner and actual CLI
  PID/creation time, and keeps stdout on the existing payload path. Release
  needs the exact container lifecycle and an independent native descendant
  closure callback. `HEAD-CAPTURE-NATIVE-FIXTURE.json` SHA256
  `bffca92e13052459cff57176da3604301fdf3b83284d46998a991f487b8c4f73`
  demonstrates release with invented admission, and retention with missing
  events or withheld descendant admission, using actual inert Compose runs.
  Adopted staged source: `host-job-r3/RESULT.json` SHA256
  `45931e045cf682c28fe090f10c68c7a17335a4e54626b301ee831023d23a70e5`.
  The isolated Data supervisor starts the Compose CLI in a non-breakaway Job, forwards
  only the selected stdio handles, and requires both an empty Job and the
  exact daemon closure before releasing the shared lease. Inert Compose
  preserved its invented stdout; missing events and an injected nonclean
  Job result both kept the lease. This is not admission of the installed
  action.
  The in-place r2 variant failed four frozen H3 digest checks in full run
  `r-e7777d64`; it was never committed. Restored exact tracked code and tests
  from the previously verified tree, confirmed no non-doc diff, and passed
  84 targeted tests including all four H3 digest cases. Do not refresh the
  legacy H3 digest to admit the Data supervisor.
  Claude's staged-only verdict is `host-job-r2/CLAUDE-VERDICT.json` in the
  same package. Focused `host-job-r2/FAULTS.json` SHA256
  `e04e37e470355f3d3c2f4bf67aed689d54f5ebb88fc1917ba5088e7caab5f3de`
  confirms selected duplicate handles closed on injected launch failure,
  native Job breakaway was denied and mismatched container identity was refused.
  Bind both candidates to `M/us_equities/kis_paper_private/collection-control-v1/collector-lifetime-v1`.
  The absent directory was prepared empty under held Windows ancestor
  handles and its protected DACL read back; no owner marker was created.
  `host-job-r2/SHARED-ROOT.json` SHA256
  `cdfcf0f6beb1fb86632f7299350fe217032d35adc30e15306e4b93b2768bcd73`.
  Bind both actual actions to the measured directory identity before cutover.
  Do not repurpose the Job witness as broker or daemon evidence.
  NAS100 `technical-r6/SOURCE.json` SHA256
  `7fe1662b53fd500251edb7dc919bcbe6e65b61b5c373822382ec78da530a9154`
  now joins the quiet launcher's actual child handle PID/creation time to
  `WORKER-OWNER` before reading `WORKER-RESULT`. An invented direct child
  passed; a grandchild claim and wrong birth both withheld. All 84 source
  pins verified and production entries remain inert. This is a staged
  identity join, not shared-lease adoption or a new collector deployment.
  Successor `technical-r7/SOURCE.json` SHA256
  `d1294048815675fa1f49c654b251363f21162514671368ea66c83894242bca1f`
  verified all 88 pins and holds the common lease before attempt creation.
  The worker checks it before loading config. In native invented runs an
  existing claim refused before config, a direct clean Job path released the
  claim, and a leftover descendant withheld publication/release after Job
  containment. Actual paired definitions and activation are still absent.
  `head-route-r2/RESULT.json` in the same shared-lease package, SHA256
  `b47fef678dbc1a903fc5fa73ef7eba8924248b3bb580469ffceca574bb933286`,
  now connects the staged head schedule's exact `session-capture` arguments
  to its Compose/Job guard and existing PowerShell terminal parser. A held
  lease refused before loading even invented Paper app config; metadata
  checks received no Paper values. An inert native run returned exact scoped
  output; missing closure, wrong run, empty success and unguarded Compose
  were refused. No installed schedule was altered. The next concrete step
  is pinning the protected caller for this exact route and r7 to the same
  measured root and comparing the actual definitions before paired cutover.
  `head-host-r1/RESULT.json` SHA256
  `81ecb071d28ed71a3fd0e96d2ec21c438b9a9afc0887dead4fba4bc1409e9071`
  records both existing registered definitions, API7 ACLs and action digests.
  Both are enabled with no reported Scheduler instance; head has four
  triggers and daily has one, still bound to `technical-r1`. This is not
  detached-owner closure. Rebind the existing actions, not new tasks.
  The head scope held and matched the actual protected shared directory;
  the route also passed on the installed Windows PowerShell executable.
  The staged host adapter supplies only the market-data app pair after lock
  acquisition. Its verify mode read no private config. The final protected
  action/source join and exact relevant writer closure are still needed.
  The `head-host-r1/ACTION-ARGS-ROUNDTRIP.json` native parser rehearsal,
  SHA256 `43f148ea349ed0646b6c70ae12f796bc40dc186f06c47cd097583620a5f97082`,
  changed only `Exec/Arguments` in memory for both exact definitions and
  restored both originals byte-for-byte in canonical form. It rechecked the
  registered XML and API7 ACLs unchanged. The inert fixture was never
  registered; real successor arguments and activation are not qualified.
  `head-profile-scope-r1/RESULT.json` SHA256
  `781d8efce5d99f6d04b2320973822f7241ec2e67e815fdd14703a3f3f98eabae`
  separates the existing post-capture helpers: six network-disabled services
  take no Paper values; the two existing prospective Paper services require
  exact scoped admission and no command override before loading their four
  Paper values. Explicit `.env.example` replaces implicit dotenv in both.
  Native PowerShell accepted the proper callback and refused a wrong service.
  No actual helper was executed; the protected callbacks remain uninstalled.
  Daily `technical-r8/SOURCE.json` SHA256
  `90123211a6a7aad0a6783fe0e8cac0de27edbd25649942cdc42db466d74a5c8a`
  checked 92 pins, the same prepared root identity, and exact 06:40 action,
  source, live process/birth and session binding on invented inputs. The
  r8 rejects the installed r1 binding and unbound production CLI; no
  Scheduler reader or production worker handoff is enrolled.
  Daily `technical-r9/SOURCE.json` SHA256
  `d88a3ab2290d578e559bc8b3c7a8388e55e0457e01e6af0a3c99c7c1f2c44dad5`
  extends the staged worker handoff: record the actual suspended Job child's
  PID/birth against `RUN-CONFIG`, action, source and leased attempt before
  resume. The bound native child reached the invented loader; another live
  child with identical parent, args and config withheld before that loader.
  All 95 pins verified, and the frozen H3 Job source remains unchanged.
  `head-assembly-r2/RESULT.json` SHA256
  `126d25eb2b852a6a1a829cbbf16652d0eb53533b91f02e1396a8ec577d70a1eb`
  verifies the whole staged head script on Windows PowerShell. An unclosed
  capture returned 22 with zero prospective callbacks; exact inert Compose
  closed with zero and two mocked prospective callbacks. Both immutable
  invocation terminal markers joined through the unchanged repository reader.
  Explicit `uv --no-env-file` also covers invocation diagnostics. Use a
  short external receipt root; deeply nested fixture roots did not write.
  Neither this owner callback nor r9 is enrolled in a real action.
  Daily `technical-r10/SOURCE.json` SHA256
  `9e3e5011bf0ad91fb38a17b035e942cd2e96239808f83df2e40e9a59ebfef516`
  adds the staged `protected_main` entry and a native pre-resume first-minute
  cutoff. Invented admission passed; an exact suspended child held past
  cutoff did not run, and late/unbound workers refused before config. All
  96 pins verified; the deployed daily action is still r1.
  Shared `paired-owner-readback-r1/RESULT.json` SHA256
  `6e12ad17af96936ff36af1fdeeefcfecb626ba079cdc8e9c5b51e854fa1538a7`
  pins the read-only Scheduler probe and joins exact definition/ACL and
  EnginePID/instance readback to current process image, argv and birth. The
  actual idle registrations refused a foreign PID; the positive self-join
  used invented Scheduler facts and a real direct CPython process. An argv
  alias was not accepted as the physical image. Reuse the retained native
  direct-pythonw EnginePID fixture, not an inference from Ready or task name.
  Wire the actual direct callers and protected profiles into both actions
  before cutover; nothing was registered or started.
  `paired-release-r1/RESULT.json` SHA256
  `01ad8d3b20a28f5292e16057b97ffc88b42da30f743ae5f25d5e8a8351274e23`
  checks both installed registrations through read-only COM and separately
  tests the paired enrollment reader on a protected native fixture. The
  actual old pair, either partial rebind, root drift and definition drift
  all refuse. The separate installation record can be written only after
  both intended registrations read back; neither Task action must contain
  the record's own digest. This record never grants runtime process or
  collector admission, and no production enrollment was written.
  `head-protected-owner-r1/RESULT.json` SHA256
  `c590d2c5cfb46c655ff513ae3816f74335203ed3c43f8b80e8482df01d6778a4`
  combines the shared directory, paired enrollment and stable caller with
  the exact four existing head slots and 90-minute outer limit. Real root
  checks were read-only and owner/registration were invented. Partial pair,
  late start and reuse of a returned callback refused. The scoped Claude
  verdict is `withhold_deployment` at `head-protected-owner-r1/CLAUDE-VERDICT.json`
  SHA256 `908d7e114a2b00b2e88582dfd7d159bde6a99bc19155580ce99153a7ff73701a`:
  unknown termination could hold both collectors. Separate lifetime locks
  would permit the cross-collector overlap this change fixes. Keep one
  paired exclusion and finish exact positive recovery before cutover; do
  not reclaim by elapsed time or block independent research/Paper work.
  `head-lease-recovery-r1/RESULT.json` SHA256
  `c2d6282689e5b5b19cdf034e56bef894dbb946028a6f71fc34d0fdf39e71bc8a`
  verifies one recoverable gap: after a durable owner-bound close and before
  lease release. An inert native Job and Docker run retained the marker on
  purpose; a separate read confirmed both original process identities gone,
  matching daemon/CID/nonce absence and stable marker/attempt bytes.
  Missing/ambiguous evidence, live actor or remaining container withheld.
  The reader cannot remove a lease. A pre-close crash without positive
  retained evidence remains unresolved, not an age-based recovery.
  Daily `technical-r11/SOURCE.json` SHA256
  `6e5da4a774f889cfc98b5abbdad222ee65e5f115494d6fea5758c9f7a2a9952a`
  joins the native direct owner to the prebound 06:40 slot/session for
  `protected_main`; 103 pins verified. Wrong slot/as-of/action/PID/birth and
  instance drift refused in the native/synthetic check. The direct image is
  the versioned CPython `pythonw.exe`, not the unversioned junction.
  Daily `technical-r12/SOURCE.json` SHA256
  `6dd91e4e512443ecd9fb5078c6ee6a086e9f5585284f25bb64921279ff53f857`
  wires the staged direct CLI to the protected daily authority, exact owner
  profile and shared pair record. All 114 pins verified. Old r1 action,
  absent enrollment, old pair and daily-only rebind refused before owner or
  config access. The required sidecars were not provisioned; no Task started
  and no action changed. Head direct wiring and actual paired enrollment
  remain separate prerequisites.
  Daily `technical-r13/SOURCE.json` SHA256
  `1e0e49fc5a47f1ad1f7a9319957ead4cffa8cd8d5d2bcd651797234a2ee23fcd`
  adds the staged durable post-Job close join while the shared lease is held.
  Its read-only classifier needs the exact worker and supervisor absent, the
  exact source and marker, and both date leases absent. Invented interrupted
  normal release qualified; missing or drifting evidence retained the claim.
  r12 lacks that durable join and remains `KEEP_UNKNOWN` on recovery.
  Head `head-direct-cli-r1/SOURCE.json` SHA256
  `dfee521a919c51be2e3fa53ede38aeabe7976310f1605d444a5b158ec8050db3`
  now assembles the direct bootstrap, independent authority/profile and pair
  pins, two scoped PowerShell pipe requests, guarded capture and the existing
  named profiles. It uses an explicit base Compose file and pinned capture
  image. `head-direct-cli-r1/RESULT.json` SHA256
  `bf498982a99db52f16b904f920232db9f94f72bcaab327aef77fb756b959574a`
  verifies all 605 source pins via cold import, wrong-capture and pipe sequence
  refusal, native PowerShell with nine invented profiles, immutable invocation
  join, and real direct refusal (22) without enrollment. No provider call,
  protected sidecar, task registration, or positive scheduled effect was
  exercised. Next prepare exact paired Exec values/rollback against the
  original readback and establish positive relevant-writer closure before any
  action-only migration. Do not deploy one collector without the other.
  `head-direct-cli-r2/SOURCE.json` SHA256
  `8d1519c71dc8a04dab8bda260e47b1bc36403e2581da750d615d9dcda8f6d11f`
  replaces the single-slot authority fixture with all four existing head
  slots on one finite KST pilot day. Incomplete/late authority refused;
  all 605 pins cold-imported and the inert native pipe still passed.
  `paired-action-preparation-20261228-v1/RESULT.json` SHA256
  `f249518194368c28ebb2001e28ec995618cbca31a0a59c228453e9493b3fe57b`
  binds an inert Dec29 KST draft: head 00:29/02:28/04:24/06:20, daily
  06:40 for Dec28 session. The native Parser accepted both exact proposed
  Exec triples and restored the original actions in memory without changing
  other definition fields. Actual registered definitions/ACLs remained
  unchanged. No enrolled profile or production authority was written.
  Before actual migration bind positive prior-owner closure and a named
  restore of the original actions after the finite pilot; one-day authority
  must not quietly leave recurring collectors inactive on expiry.
  `paired-action-preparation-20261228-v1/restore-r1/RESULT.json` SHA256
  `4fc56fd12291b729f5d1f075be937d56fb9eb6bf2e1fe5ee077732904a392bf0`
  tests action-only restore sequencing on the exact baseline/pilot shapes.
  An interrupted first write is unknown and is not retried. A later qualified
  read after an exact mixed state restores only the remaining member. Wrong
  ACL, near-due clock or missing closure refuse before writes. The two actual
  original definitions passed native `TASK_VALIDATE_ONLY` and matched the
  registry/ACL afterward. No native registration was changed; the actual
  protected restore owner and fresh relevant-writer closure remain unbound.
  Neither production action joins this lease yet. Before adoption bind the
  protected shared root, exact actions, holder PID/birth, launched child and
  daemon CID/nonce. Keep the two existing cache and timing roots and no
  age-based recovery.
- Planning only: `A/data/h3-modp1-basis-calibration-20261229-v1/PREBIND.json`
  SHA256 `a04951f68ec6b28b9ee4940a13b2d6e2293be3a85c615aa8521fa68b0f527ac7`.
  It reuses the exact existing Dec29 21:50 UTC minute owner, and predeclares
  four same-anchor MODP1 daily GETs for PG/GOOGL across two cutoffs, with no
  retry. The frozen minute owner's native planner independently resolved the
  Dec29 regular session and 390 labels. No new data request or installation.
  A match can only show same-session agreement and no revision observed
  through the tested cutoff. No January admission, slot substitution or old
  H3 target read. Only prepare the two daily visits with fresh scoped owners.
  The pure `comparison.py` in that package (SHA256
  `81510bf6aa0d1a693d7dfe651fdc50370540a4b24ab77ca4c28a41404f75c587`)
  passed six invented cases: exact match, drift, missing/duplicate minute,
  invalid decimal and missing route. It uses exact native OHLC fields and
  requires all 390 regular labels per route. Its caller must independently
  bind exact sources, cutoffs and closure. First proposed visit overlaps the
  existing 06:20 KST intraday-head task's allowed run window (not proven
  concurrent). Establish scoped availability under the existing gate before
  dispatch; do not move the prebound cutoff or retry a missed measurement.
  `capture_adapter.py` in the same package (SHA256
  `d7481f6e08f5d0c1ff97698e2716d38e52720aaf2f27b49d4c93a17bbe4098b3`)
  reuses the native Data session with two GETs, one token POST, no retries
  per visit and the existing 300-second token gate. Synthetic native request
  and token deferral passed; independent checks matched the exact prebind
  and rejected both out-of-window clocks and both unready-owner cases
  before reaching the loader. It has no standalone launch path. The
  protected launcher, scoped availability and closure remain unqualified.
  The past Dec3 and existing fixed20 launch patterns are reusable references,
  but their pinned tasks cannot authenticate this separate caller. Bind a
  fresh exact quiet launcher and actual shared collector exclusion during the
  prebound windows, including detached workers. A Ready state or a token
  cooldown alone cannot establish that exclusion.
  The first visit overlaps the Dec30 06:20 KST head slot, not the staged
  Dec29 KST shared-lease pilot. The installed head's issuance gate does not
  exclude GETs from a client already holding a token. Do not reuse the pilot
  or the Dec29 21:50 UTC minute owner's authority for either daily visit.
  Without an exact caller and positive collector exclusion through native
  release at both fixed visits, leave the comparison unmeasured.

## Dec24 H20 Reconciliation

- The original Nov2 entry stopped at `manual_lineage_unbound` before native
  control. The original 15:35 UTC reader retained `CONTROL/NO_NATIVE_CONTROL`.
  The exact public `A/execution/current-h20-reader-parent-completion-20261101-v1/actual-once/RESULT.json`
  still hashes to `6def447e9bd1c1cee0f6d6caa8af61c50a32dbe8964041b207c34c09a2fdef0c`,
  matching the historical attestation. The pinned public envelope reader
  withheld at its result-to-source check; that is not a financial result.
  A separate source-safe recheck matched the inner runtime-r4 source and
  `CLOSED.json` links, but the publisher pin
  `ac733e04446057f0e9a0558e1431e2be2971acd70298ef9a99fd0f54c9fcf8ae`
  matched none of the retained parent source manifests in the three
  original reader roots. Do not substitute the current manifest for those
  bytes. An expanded exact-digest check of 11 public manifest candidates
  across eight H20 roots also found no match. The historical attempt,
  acceptance, fill, inventory and terminal
  fields remain unknown; this read did not open custody.
- Dec1 exit and readout still have no recorded Scheduler start. No project
  Scheduler instance was reported running and Docker listed only the web
  service at inspection. Neither observation proves relevant writer closure.
  No fresh custody or broker holdings read was admitted. Submit, acceptance,
  fill and current owned residual remain unknown. Preserve the original duty,
  reservations and shared basis. Do not prepare a sell without positive
  exact original entry/fill/owned-residual linkage under current admission.
- A fresh read can reuse the `transport-r2/metadata_binding.py` census from
  `A/execution/current-h20-after-entry-read-worker-preparation-20261031-v1`
  and `scripts/run_h20_phase_reader_guest.py`. Reuse the current mount
  classification and five-phase observation logic, not the expired Dec1
  caller, which requires the missing Dec1 start/return. Bind an actual new
  caller to the original H20 identity and exclude relevant writers and
  writable aliases across a stable network-disabled/RO capture. The generic
  Full17 census is diagnostic only; it cannot admit this capture. No current
  H20 caller is qualified yet.
  A separate current COM read matched the original exit Task's registered XML,
  definition XML and API7 ACL pins, with zero exact hidden-inclusive running
  instances and no recorded start. This does not attest detached actors.
  The pinned offline binding's exact Docker volume still exists (local
  driver); no container referenced it by that name in the current metadata
  sample. Writable aliases or native actors were not ruled out. No custody
  payload was opened and no result changed.
- Current H20 metadata-only diagnostic:
  `A/execution/h20-current-admission-probe-20261224-v1/r2/DIAGNOSTIC.json`
  withheld during source checks. Of 1,091 pinned host members checked,
  only `C:/Program Files/PowerShell/7/pwsh.exe` differed: installed 7.6.11,
  valid Microsoft Authenticode signature, SHA256
  `d654a4b483453f5dde56c8529100387e3996023dce1c4b414156fdc0cc44b734`.
  The standalone diagnostic changed only that pin in memory; the historical
  release, task and admission rules are unchanged. `r3/PUBLIC.json` SHA256
  `d03120cd18cfb3c62fc5ccf17b751d48d8ad4985087347fa874e7b07890c8a97`
  withheld in the scoped custody-actor classifier, not source validation.
  Four actors were unclassified; one still matched current birth and command
  digest at readback. This is not proof of a writer. Qualify actual capability
  or wait for verified closure and recheck; do not exempt an image name or
  rerun the expired task. No container creation, private reads or broker calls.
  `run_current_h20_read()` now binds a new bounded attempt to the original
  guest and custody profile without the impossible Dec1 time/start check.
  It pins and locks the measured PowerShell replacement, preserves the
  five native censuses, and creates a one-use marker only after independent
  current admission. A real pinned-source preflight refused an unknown owner
  before writing a marker or launching Docker. The matched outstanding actor
  is a signed crash handler, not evidence of writes; its token did not
  establish AppContainer isolation. The separate protected host callback and positive current
  writer exclusion remain required before an actual read.
  At the Dec24 13:24 UTC resume, the exact prior CIM creation-time and
  command digest still matched one live unresolved actor. No custody read
  was admitted; the other unavailable PIDs do not prove writer exclusion.
- Claude advisory: withhold without actual write exclusion.
  `A/execution/h20-current-admission-probe-20261224-v1/CLAUDE-WRITER-EXCLUSION.json`
  SHA256 `b3065ee7a07809b20228e91e68e40ce75e70eb6356462a4663bbd7c08d6ea365`.
  A separate process identity alone does not isolate the original custody.
  Either positively close the unresolved actor and hold the qualified
  writer boundary, or establish effective write denial over the original
  objects and aliases throughout capture. Do not migrate custody or change
  its ACLs merely to read it; neither alternative has been admitted.
- Data and Engine Research reviewed separate future inputs. Dec21 was part
  of the old block, not a new comparison. A successor candidate is a fresh
  Jan5-Jan8, 2027 fixed-half H3 cohort, descriptive only, with unchanged
  models and equal weight at the same funded gross plus cash, 25 bp/side,
  net growth, sampled drawdown and turnover. The Dec24 precommit in
  `agents/engine-research.md` freezes dates, windows, source pins, universe
  and missing-input behavior. Both calendars and native request shapes
  checked. The Jan5 score bridge and Jan8 marks/replay entry points are now
  implemented and tested on invented inputs. The existing pinned checkpoint
  bytes produced one synthetic CPU forward per head. Jan4 native capture to
  READY, Jan5 single pre-open seal/readback, and Jan8 native target custody
  now join through one exact session-basis digest. Invented handoffs passed;
  actual host/owner bindings, independent closure and positive MODP1
  regular-session evidence are still needed. No task, fit, actual forecast
  or target read was performed.
  The next host binding can reuse the Nov27 Data bootstrap and Nov30 forecast
  owner chain with the Dec9 direct `pythonw` and exact process checks. Use
  fresh January roots, clocks and manifests. See
  `A/research/h3-jan5-fixed-half-host-prebind-20270105-v1/JAN5-HOST-PREBIND.json`
  SHA256 `b3100d67504c4a8169cdcf9712e44e535d8095872ba39a9a111fe4111474f6a7`
  for the metadata-only Jan5 forecast access list, source/model pins and
  exact forecast clocks. It contains no runtime authority, placeholder
  admission or scheduler installation. Bind the actual Jan4 READY/source,
  session basis and independent owner closure before reading input.
  `owner-closure-stage-v1/invented-once/RESULT.json` under that prebind root,
  SHA256 `fb9573d9520a961d56df5118e9a9a5e244bd434a6874d7f52252a86eb7f4a405`,
  verified a direct Windows process handle/image/birth/argv and zero exit
  joined to the exact source and seal. The unchanged reader admitted 17
  invented scores. Wrong identity, source, seal, late/nonzero exit and
  republish withheld. The clock was mapped for the invented fixture; there
  was no actual forecast, isolation admission or schedule. Next bind the
  actual host and Jan4 producer closure; no new fit is needed.
  The staged Jan4 producer now has its own host witness:
  `A/research/h3-jan4-producer-host-witness-20270104-v1/invented-once/RESULT.json`
  SHA256 `b2ea4c4f4bc6b6d70be3f3ee886a0b9f7a8213556a6c8acb861b1c71060ef8de`.
  The real H123 publisher produced invented READY, and the unchanged Jan5
  reader accepted 17 rows through exact process/result/READY binding. Clock
  mapping was fixture-only; wrong argv, result, basis or READY, late/nonzero exit,
  and duplicate closure withheld. The actual regular-session basis and
  collector/owner admission remain unobserved. No protected input or fit.
  `A/data/h3-jan4-h123-input-binding-20270104-v1/source_adapter.py`, SHA256
  `3e6b9b0267238ae40ef15f7fa47fae6ce4e26fd46fd5cd69ab0f546fdd179831`,
  binds the exact January feature/parser source without model libraries. The
  real writer/reader accepted 17 invented rows and refused an incomplete
  prefix. A Dec29/30 agreement can only qualify that same-anchor measurement;
  it cannot supply Jan4's actual session basis or cutoff evidence.
  The tracked Jan4 attachment
  binds basis and source to its READY and returned result digest. Jan5 now
  joins that digest with a separate exact successful owner closure before
  producing forecast pins. Both production roles require the same pinned H123
  parser bytes. The native protected launcher and actual basis
  evidence are not installed or claimed by this code.
  January transport now has a bounded native Docker proof:
  `A/research/h3-jan5-docker-transport-digest-20261225-v1/once-r2/RESULT.json`,
  SHA256 `e2e351a828cdde389d1aad763f0ba11de6e904cf81859018abfe4ad7d9045470`.
  One local pipe event request covered one invented CID from create through
  destroy; its server birth stayed held. Exit and restart counts were zero,
  the returned digest matched the exact staged seal, and independent
  readback found the CID absent. This is local endpoint continuity, not
  proof of a Linux daemon boot epoch. No Jan4 inputs or models were opened.
  Reuse this path for the Jan5 host binding instead of repeating the failed
  direct Windows isolation probe. Actual Jan4 closure, exact RO guest input
  and model mapping, January-specific seal binding and protected host
  ownership are still required; no runtime or schedule was installed.
  The January attachment now binds the native Jan4 owner closure and READY
  to four exact read-only input leaves and the pinned parser without rewriting
  Windows receipts. It verifies the held seal digest without releasing
  scores; after release the original Jan5 reader accepted 17 invented rows
  and the fixture refused ten crossed, incomplete or early cases.
  `A/research/h3-jan5-exact-input-map-seal-20270105-v1/metadata-once/RESULT.json`
  SHA256 `5726f10e84602356fbb887df9f2eea8f922e9db5584d70ac079b08f1f11c5a76`.
  No numeric input payload, model or target was opened. The attachment is not
  a protected host launcher. The existing fixed20 Jan4 minute capture is
  due at 21:50 UTC, too late for Jan4 READY by 21:45 and not the required
  MODP1 prefix. Do not use it as a substitute for scoped Jan4 owner and
  regular-session basis evidence.
  The Jan4 attachment demands independently qualified basis/finality
  before config load; deriving it from that same capture is circular.
  No currently staged source can supply that evidence in the approved
  window. Keep the frozen cohort unmeasured unless the dependency changes.
  The inert Jan5 host cross-check
  `A/research/h3-jan5-protected-host-binding-20270105-v1/host_binding.py`
  (SHA256 `d6069d33cfef1e4722ab82a2470f7653de2417d513ae702e25b37dfd0ab8f754`)
  joins proposed native identity, exact read-only mounts and the Jan4 result.
  The 574-member source bundle matched its pins; two invented checks and
  16 refusal cases passed. This does not produce a protected launch grant.
  Claude: conditional for a distinctly named, as-observed future research
  comparison; not a substitute or Paper input. Require a pre-open seal,
  compatible payoff basis, and aligned baseline, cash, cost and missingness.
  No date or deployment for that alternative is assigned.
  `A/research/h3-jan5-fixed-half-host-prebind-20270105-v1/CLAUDE-OBSERVED-BASIS-20261224.json`
  SHA256 `466efb1c09a83b2e16601cd7552ed13200a9458206456fdbf2a31b8f0e65ecb2`.

## Dec14 Runtime Readback

- Nov27 captured: the exact `ATTEMPT`, `READY` and `OWNER-CLOSED` metadata
  chain passed against source `4420f9c6`. Attempt started 18:30:25 UTC; READY
  and owner closure were retained at 18:31:07 UTC. This is not a payload
  validation, forecast or Scheduler-origin proof.
- Nov30 forecast, Dec3 Data and its separate LSTM point have no recorded
  Scheduler start and no qualified output at their exact paths. Dec3 target
  prebind matched; no target was read. The untouched five-slot block is below
  its four-slot minimum even if its two remaining slots qualify.
- H20 Dec1 exit and readout have no recorded start. Its pinned reader
  returned `UNKNOWN_MISSING_PUBLICATION_EVIDENCE`. The original SPY duty
  is unresolved; this supplies no new fill, holdings or accounting fact.
- R6 entry has a Dec4 14:31 UTC Scheduler start and exit code 22. The pinned
  startup reader returned `no_linked_receipt` for both phases, and the
  observer reader returned `unknown`. Dec9 exit has no recorded start.
  The source maps multiple failures to 22; its current interpreter pin,
  installed action arguments, source ACL and all 124 member hashes match.
  These present-day matches do not identify the historical failure stage.
  No verified submit, fill, observer restoration or budget change.
- Windows kernel shutdown/start and event-log stop/start records bracket
  Nov30 11:50 through Dec4 13:16 UTC and Dec7 04:31 through Dec14 13:10 UTC.
  The unrecorded opportunities fall inside those gaps; records corroborate
  downtime, not every exact Scheduler decision. Operational Scheduler
  logging remains disabled. No missed Task was started or reinstalled.

First reconcile H20's original scope under positive relevant-writer closure,
then act only on an exact owned residual or pending identity if proved.
R6 cannot stand in for H20 or release F9. Preserve all unknowns and the
original tenth. See NEXT_CODEX_GOAL.md for the active scope.

## Nov23 Partial Reset

**Nov26 actual R6 deployment.** Under
`A/execution/h3-dec4-dec9-native-release-20261126-v1/candidate-r6`:
SOURCE `56236601fd2e151b99093c66c6f7256fd2b70494b0f839b7993787c9fb9556a1`;
RELEASE `4df7ec2b864b5ea7cf6eface160067bf7d628c6df179397cec4a684b252d4c3b`;
ANCHOR `6232d318016660ff9f666b793ebfcb36ffa6d0ce04219fdebd8bbfca1d05ceb9`.
The create-only installer consumed its exact attempt and enabled owned exit
before entry. Independent `INSTALL-READBACK.json` SHA256
`5f6104f9d27392d2dde648f55c75e2e56f316fd12faf62818f985905eac64464`
matched both XML surfaces and ACL, enabled Ready, never run, and no hidden
instances. Dec4 entry 14:31 UTC (23:31 KST); Dec9 exit 14:30 UTC (23:30 KST).
This supersedes earlier non-installation notes below. No Task manual start,
credential read, broker call, submit, fill or inventory change by installation.
Original bank/basis/F9/exit duties unchanged; retain current runtime checks.
Liveness, independent observer restore, KIS outcomes and PnL not yet observed.

Current claimant amendment was only `console_host.sha256`. Windows
validated the exact replacement Microsoft's OS catalog signature; unchanged
selector rejected wrong arguments, children and wrong hash. 31 actual
rows matched that existing selector in the read-only sample. Do not exempt
other actors by process name or infer effect-time custody from this sample.
`writer/CLAIMS-BINDING.json` SHA256
`2b60cc04a7a8e474046a3640ff2e05a899c5fc1923732b6879ed56cdf183f9af`.
R6 startup reader `read_r6_startup.py` in the release parent, SHA256
`66347d695922f9ff6edf3ffc95ef606461419a268179e04f269cf87158d275c0`,
uses exact installed source/release/plan, phase clock and CLAIM-linked bytes.
It reads no private BankLeg contents, touches no locks, and projects only
state/categorical reason. Unknown or unclaimed is not a no-order claim.
Both installed phases currently read `not_due`. Ten invented tests and
Ruff passed; Claude mixed-scope-replay/redaction challenge in
`STARTUP-READER-CLAUDE-VERDICT.json`. Financial joins remain separate.
The sibling `read_r6_observer_receipt.py` SHA256
`d875f56621d779c3f3dfe26c729835373801aec298961f3864ad9d6abc1a7781`
joins the same phase's handoff to disable and restore marker snapshots.
Ten further invented tests cover exact prefixes, missing links, cross-run
substitution, state drift and changes during reads. Both actual phases
report not_due. A restoration recorded in markers is not independent bank
closure, current task state, or a financial event.
The D-only financial fixture
`A/execution/h3-dec4-financial-readout-inert-20261126-v1/fixture.py` found a
real offline attribution gap: the installed host compares capsule stdout
and retained summary in memory, but its normal closure receipts do not bind
that digest. A substituted summary can still pass the guest parser.
Do not use RAW-PRODUCER alone or mutate the installed R6 to backfill proof.
An exact owned intent/fill/native ledger join is separate from that summary;
fees, settlement, current broker holdings and net PnL remain unobserved.
Successor tracked host code now stores the accepted stdout digest and exit
zero in the exact normal Job/capsule receipt. The reader joins the same
closed visit's source/basis/policy/input, binding, spec and retained bytes.
An older two-member receipt has no acceptance witness. Structurally valid
but substituted retained bytes, crossed binding and cross-run replay are
refused. This proves transport witnessed by the assumed-honest protected
host only, not a cryptographic broker/OS claim or a fill. The installed R6
source remains unchanged. Claude challenge:
`A/execution/h3-dec4-financial-readout-inert-20261126-v1/HOST-WITNESS-CLAUDE-VERDICT.json`.
Verification: 79 focused, 12/12 workers with 21,707 collected,
21,681 passed, 26 known link skips, helper exit zero and its own
`r-944e51d8` child/lease absent. Ruff and four Compose configurations passed.
Separately, `A/execution/h3-dec4-native-ledger-inert-20261126-v1/fixture.py`
proved a read-only exact account/basis/policy/input-to-request/plan/intent
join against two invented terminal native fills and owned lots. Crossed
source, request or intent rejected; no locks or before/after mutations.
The installed format can prove exact cohort fills without the new host
witness once its actual writer closes and a network-disabled RO custody
reader qualifies. It cannot prove which host launch first sent the request.
Two additional synthetic D-only fixtures match one native invocation per
scheduled phase under `A/execution/h3-dec4-native-ledger-inert-20261126-v1`.
`roundtrip_pnl_once.py` SHA256
`6d5d4525cdcbc6585568ca41188744ee87438f2ac75ec31eca4dea2f5641dfd9`
joins closed owned entry/exit fills
and rejects crossed accounting input; synthetic gross was zero and net under
modeled 25 bp per side was negative. `roundtrip_pending_once.py` SHA256
`b400073b7ec3245461e175114b2b2eb5d325973094e3b16fcdc71919426c6dca`
recovers an
unknown entry once at exit without a substitute submit or reservation release.
Both preserved the original shared basis/F9 fixture. Broker fees, settlement
and measured net PnL remain unknown. Claude's synthetic-only challenge
identified exact broker history after restart as the falsifier of a stale or
wrong local attribution; no runtime claim follows from the fixture.
The separate `roundtrip_pending_cold.py` SHA256
`2583d4ad854d5cb6396e11f61307be663c3296d64168e86931e2d1ca9ec039f7`
passed with two Python processes and a fresh invented client at exit.
It joined the persisted pending and bank bytes across processes and
completed one recovery visit with no substitute submit or cancel. It did
not positively resolve the simulated unknown, exercise the scheduled host,
or read actual broker history.
`exit_recovery_boundary.py` SHA256
`3ea213c763f8f3e7e0d4b4e9440c1eab632faa5def994e04c284f15dafeb1fbfd`
proved the other branch on invented data: the first exit visit bound an
acknowledged buy's exact delayed full fill and cleared the pending marker,
but stopped with a positive owned lot and no sell. At the old open+5
boundary the native path refused a new sell; at a later eligible open it
closed that same lot from the unchanged retained input. No successor task
was installed. For an actual occurrence leave the obligation open until
an exact owned exit is qualified and reconciled; never replay the consumed
phase or treat missing/crossed evidence as permission for a new sell.
The installed R6 census module and the tracked module matched SHA256
`16dc93649d549121971fd95c91d558adee8caa26233191ec959b29eed8ed76a6`.
The read-only input sampling in `measure_r6_census_inputs.py` SHA256
`f5aeeaface680f08cb39fa6015cfbefbdb06c170c06c7ca4388a45ced803c27f`
measured 1.898/1.600/1.638 s for pinned source/claims, host census and
stable Docker membership under the native eight-second budget. This
did not run the writer decision, monitor special case, observer, owned
Job/container joins or guest acknowledgement; no end-to-end or effect
admission latency claim. No source or Task changed.

Dec3 shared read-only capture owner is installed, Ready, zero instances,
next 2026-12-03 21:30 UTC (Dec4 06:30 KST). Task:
`thericher-h3-dec3-modp1-owner-20261203-v1`, quiet one-shot, no catch-up.
Source `878615272a71b035f61438d3242163c50f548350842409e6bc64dd6415b861bf`
and independent prebind
`40e4ae04030c4aa855d6434ff694beedf7cd2761b54d6599eefc360a8a7baf27`
under A/data/h3-dec3-modp1-owner-20261203-v1. No run existed. It can
produce Dec4 input and separate Nov30 target metadata, not a point or order.
Earlier Nov27 and Nov30 task times/Ready state were independently unchanged.

The separate Dec4 point task `thericher-h3-dec4-lstm-point-20261204-v1`
is installed, Ready on source-v3, zero instances, next Dec3 21:47 UTC
(Dec4 06:47 KST). The original source
`62fced2058e405f286e10de4e138d39eabb2d9fba6b33cb2baa91361171a7cdb`
is historical. The native fixture passed
registration/readback/cleanup; the pinned executable denied early launch
without a run. It uses the exact synchronous Dec3 program, receipt-bound
original PID exit and input digests under an assumed-honest host, not proof
of Scheduler origin (Operational logging disabled). It has no credentials,
targets or financial authority. No actual point or forward yet; Paper pair
installation remains separate. Claude conditional verdict: same root,
`CLAUDE-VERDICT.json`.

The tracked bank phase input callback now checks exact point completion,
linked Dec3 closure/READY/attempt bytes and the dated source before retaining
the NET25 proposal. On exit it uses only the exact previously retained
reference. The callback does not supply Scheduler/financial admission or
replace the original observer, bank, or pending-request gates. The
installed R6 dispatch and protected point-v3 callback now match the exact
Dec3 source, point control path and ACL. The live early metadata bind passed;
the early proof callback refused before attempting the digest read. Evidence:
`A/execution/h3-dec4-native-ledger-inert-20261126-v1/check_installed_r6_point_handoff.py`
SHA256 `bd9dfa0051acb012b466e66e44ce29dff74b65e17c078a33fbf87f22f6101966`.
No result was opened and no due-time proof or financial admission is implied.
Claude categorical review:
A/research/h3-dec4-lstm-point-20261204-v1/PAPER-INTAKE-CLAUDE-VERDICT.json.

The protected pair readback now uses the same local Scheduler connection for
the exact registered definition and two hidden-inclusive instance samples.
The new active-instance probe matched a real inert direct-base-pythonw
action; the fixture was removed after closure. It does not prove the
financial caller's process image/birth or authority. The tracked point
supervisor now requires a zero exit of the exact child and empty Windows
Job, and same-attempt receipt/digest checks before publishing joined proof.
The supervised point launcher is installed on that same future task. Source
`8df70d7421139ac26b2cf10ee5af231f60b3c346a502eb29d0edb5ca93096205`
under A/research/h3-dec4-lstm-point-20261204-v1/source-v3.
`SUPERVISED-POINT-PREPARED-V3.json` in that parent binds the direct versioned
CPython 3.14.3 and protected source/control ACL pins, SHA256
`b1992c0d40c42d3678785a10d493a8aa761b9caa1a67721bf6f528c04f1a6c24`.
The generic Python base alias was reparse-backed; the resolved versioned
binary and complete source tree passed native checks. V2 is withheld and
retained: the actual immutable Dec3 writer lacks the anticipated helper.
V3 only reuses its exact source verifier and independently checks the
receipt, original attempt PID/birth and positive process absence.
An early direct
launch refused with no control writes. Paper entry now requires the
supervised receipt reader and authenticated completion pin. The real bank
caller still needs its full-definition Scheduler provider/risk wiring;
the new Windows process reader itself checks image, argv and birth.
Independent COM readback confirms Ready, never run, identical trigger, PT8M
cap, principal and API7 ACL. Initial disabled readback withheld on Scheduler
XML ACL canonicalization. Exact re-derivation from the original XML with
its unchanged effective ACL verified the installed disabled action, then
an enable-only path resumed it; no registration replay. Rollback, verdict
and receipt: same parent, `DEC4-POINT-V3-MIGRATION/INDEPENDENT-RESULT.json`,
SHA256 `e5984d777dd1737cff72b61359958d8916ea04188b8c7e83d0c30af215531ecc`.
No point result or Paper pair is evidenced.

The actual pinned Python-to-PowerShell Scheduler probe matched two XML
surfaces, ACL7 and action hash around one direct hidden inert instance;
the fixture and scratch were removed. The PowerShell action hash also
matched Python's codec. The protected installer now exposes runtime
profile fields derived from its drafts, not from post-install task
discovery. A separate trigger-fired direct pythonw fixture attested its
own PID/birth and active instance with the same pinned subprocess probe.
Source and categorical Claude verdict are under
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z;
`VERIFY-NATIVE-SELF-OWNER.ps1` SHA256
`9754f5ab371bfc97af15beb05d3bea510cbd050973fa97cd84c9eb2b1a41291f`.
Remaining: freeze these exact profiles in the named Paper
launcher and bind existing writer/observer and financial checks.
This readback is not account/effect permission or runtime deployment.

The Dec4/Dec9 tracked pair now consumes one `RELEASE.json` containing
two static non-financial phase grants. In `SOURCE.json`, the
`restore_native.<phase>.pins` fields independently bind that phase's
observer plan, restore daemon and writer guard. Both exact phase bindings
passed together offline; the exit still passed with an invalid entry
observer pin. The actual pair is not packaged or installed.
In its new external release root
`A/execution/h3-dec4-dec9-native-release-20261126-v1`,
`NATIVE-DRAFT-SMOKE.json` SHA256
`b1c4e836b9799a374e1f696bdb30157b0b25529a01a59fac73c258a7657f61dd`
documents unregistered native drafts from an invented typed plan.
The builder retains UTC strings during JSON input; otherwise PowerShell's
date coercion changes the ABI. Both action hashes matched, wrong plan
hash and crossed action evidence were refused. No tasks were registered.
The tracked Windows bank launcher now derives the check/action/window
interface from the same protected install plan, not a caller's arbitrary
source adapter. It reopens exact source/launcher and direct interpreter
bytes and compares the phase command to the native owner expectation.
Outer plan and profile anchoring still belongs to the protected bootstrap.
The focused tests refused changed bytes and crossed phase actions.
Claude challenge: same release root, `SCHEDULE-SOURCE-CLAUDE-VERDICT.json`.
The external adapter now binds the authenticated plan and selected profile to
the existing native provider. Both actual local unregistered COM drafts
passed. Wrong plan, crossed/missing selected profile and command drift with
a recomputed profile digest were refused; exit did not read the missing
entry profile. Same root, `NATIVE-PLAN-PROVIDER-SMOKE.json` SHA256
`bec8c49b83e1bbbe265477a489eb15c69d1eab9a524ddebb06339719980da870`.
It proves the static input join, not registration, live Scheduler provenance
or writer admission. Actual release/bootstrap still needs the protected binding.
The bank entry now derives its evidence root, observer lease, writer guard
and restore executable from the same selected frozen phase as the normal
restore child. It refuses disagreement with the install plan's exact action
or runtime image pin. Exit accepts no point-preparation callback at all.
The focused fixtures exercised both phases and a rejected crossed command
and interpreter pin; no native task, credentials or capsule was activated.
Claude challenge: `NATIVE-PARENT-BINDING-CLAUDE-VERDICT.json` in the same root.
The external `dec4-native-paper-packet.py` SHA256
`0c3c997745b1cba940390999ba168ce9ac639df968d4139edff2827749f11e6b`
binds an already owned Paper-only config callback to the same account digest.
The real guest parser accepted the invented five-field packet. Binding did
not read config; wrong account, invalid/oversize fields and re-read refused.
It does not select a config path or grant a new read or effect authority.
The source boundary candidate is under
`A/execution/h3-dec4-dec9-source-bootstrap-20261126-v1/source_bootstrap.py`,
SHA256 `9806569c93eed5dd9aa9a4b82f240e979d8e44af184723496acb319516192a76`.
The direct base `pythonw -I -S -B` smoke passed 11 cases twice. It checks
the real early clock, selected phase/release, source/member digests and
source ACL before importing project code. It returns verified bytes and a
provider descriptor, not a callable already authorized to execute.
The release root's `dec4-verified-bank-dispatch.py` now joins that descriptor,
source-pinned full profile shape, entry-only point and deferred Paper packet
to the tracked bank call. Native drafts reached an inert bank edge for both
legs; exit had no point member. Changing ACL even with a recomputed profile
hash was refused against the pre-source shape. Both XML surfaces and the
effective ACL are bound; only the cyclic source/release strings in the
exact action and registration source are normalized.
The actual bank/restore modules imported on direct no-site Windows Python
from the D: copy, without the registry-backed timezone module. 56 copied
native images matched their hashes; three UTC calendar cases passed. One
additional signed Defender image matched its single exact path and hash.
This is not namespace protection or installed startup. Evidence:
`A/execution/h3-dec4-dec9-native-release-20261126-v1/PAPER-CALLER-COMPONENT-SMOKE.json`,
SHA256 `2d1b67b2ba86f3779f0af27505f0ac65043ddfdfd37c781362ad48440c09c9bf`.
The same root has the assembled outer `run_h3_dec4_bank_pair_r2.py`,
SHA256 `9b96a817c59780d447ca7728657575888c0ca1081631cedf5392aeb6014a55d8`.
Direct base `pythonw -I -S -B` refused both early phases (20). Five inert
assertions checked phase-local exit, deferred config, missing startup
member and operational status mapping. Exit zero is not a fill.
The source member `scripts/dec4_bank_runtime.py` (protected dependency
admission, exact profile anchor and owned deferred loader) is not bound.
Neither financial task was registered, invoked or closed by this work.
The standalone anchor reader in the same root, `dec4_schedule_anchor.py`
SHA256 `0dfbcbd26a20bb3fa3716f8841dcf89fd8f5da2ec6bfcf1ad6a850817934277d`,
read invented pin rows from one real ACL-protected directory and refused
four mismatches. It does not query Scheduler or authenticate the profile
payload by itself; the existing provider and pre-source shape do that.
The r3 outer in the same root, `run_h3_dec4_bank_pair_r3.py` SHA256
`f033f3e48ca6703181c9b73c7fe66c46143d83d837329d10e02b252c20396f74`,
now supplies the verified prelude to `dec4_bank_runtime.py` SHA256
`26b6411dfabac9ef770a223836953a6c0238f106b93a1fa2f860afaede22590c`.
The actual Windows lock held all 3,405 dependency files read-only; same-size
tamper, extras, write/rename and an existing writer withheld. The pinned
bank/restore import under those locks observed 56 copied native images and
three UTC calendar cases. The composed inert exit exercised the real
dependency/anchor path and imported 111 pinned project modules; config,
network and the financial dispatcher were not used. Direct r3 Pythonw
still denied both early phases. Neither package source nor task is frozen
and installed yet. Select the actual source/runtime closure and real
owner/release pins before qualifying the independent native installer.
The same root's `dec4_source_closure.py` (SHA256
`fd44f4ecd4b490b9af1349eab7c76b2d04a2511ca9183823be4ac922f8576420`)
selects 112 frozen Git members including the restore entry from `8409ace2`.
The composed startup imported 111 project modules using only that subset.
The first standalone restore import used the full zone database as a
timezone search path, without adding the third-party module path. A
production-shaped r3 staging test then found the hidden `Asia/Seoul`
dependency alongside `America/New_York`. The tracked restore now requires
and rechecks both exact zone files. A separate test imports the actual
restore binding in no-site Python with only those two files.
Verification: 7 focused tests; full parallel run created 12/12 workers
and collected 21,700 tests (21,674 passed, 26 known Windows-link skips),
helper exit zero and current temp child/lease removed. Ruff and default,
research, accounting and monitor Compose configurations passed.
Under the same root, `candidate-r4/PROGRAM.json` SHA256
`96afa1c047a0098a0ffcc60322e52ae6d560a3097fe7b82db7d9f1c59d9b7555`
reopened 124 exact files under the actual protected candidate directory.
`candidate-r4/PRE-SOURCE-PROFILE-CARDS.json` SHA256
`65e73ce6bf74e9f9953e3963d8c0016aaa3f6883e14a30d6d2ccbc245cae6cd2`
matched both native COM draft profiles on that path across different shape
placeholder pins. No SOURCE/RELEASE, registration or financial execution.
An independent metadata join found the original bank gate is outside the
new-package path restriction, but its original scope, keyed directory and
host lock match. Bind that exact original gate without creating/migrating
it. Live writer, observer, account, policy and capsule admission remain
separate from these draft profiles.
Claude categorical challenge:
`A/execution/h3-dec4-dec9-native-release-20261126-v1/ORIGINAL-GATE-CLAUDE-VERDICT.json`.
R6 now binds the original historical bank, basis and account to the
provisioned lock. The running bank and normal restore both require the
source-pinned directory/lock identity, including the actual opened handle,
and cannot recreate a missing lock. Synthetic replacement at open refused.
The first full run caught a stale Dec4 capsule-adapter hash; only the current
Dec4 bridge was repinned, not the frozen R8 Job/daemon. The subsequent
139 focused checks passed (1 known Windows-link skip).
Fresh full verification created 12/12 workers and collected 21,707:
21,681 passed and 26 known Windows-link skips. Helper exit zero and its own
`r-558cabfa` child/lease were removed. Ruff and four credential-free Compose
configurations passed. The interrupted older run is not test authority.
In the same release root, `candidate-r6/PROGRAM.json`
`fea3ec4507ff164f5be03666450fee381288ce492a7cb75f5942fc76a7a99373`
and `PRE-SOURCE-PROFILE-CARDS.json`
`0d2490122d98ccca7018694b514d684a66093c386ee4a71686e5211069778e74`
verified 124 protected files and both native drafts. The projected
`ORIGINAL-GATE-BINDING.json`
`cba7cfd56e0743a81fc57c8a54b8177529b2f5d3b1d57c7b94aa41881a5a79cd`
passed the actual read-only binding on the original metadata, no lock taken.
Both observer plans staged; the exact observer was enabled and idle only
at the read (`OBSERVER-STATIC.json`, no mutation). Daemon metadata was verified
using an empty Docker configuration. Dedicated local Paper bridge
`thericher-dec4-h3-paper-v1` was created and read back with zero endpoints,
loopback publication default and inter-container communication off.
No ports published or remote transit tested. `CAPSULE-STATIC.json`,
`f5389dce17247f00d9a9606001006513d38c545b8a1fa7a19e018e53acc0b242`,
binds five exact original mounts and the inertly tested image/worker to
dated `POLICY.json` `6d9d10da313243128fdf9201caea5dfa91972a1c726e16f545103624f0bc36b1`.
The static capsule passed real path/role checks; writer/monitor and runtime
admission remain pending. There is still no SOURCE/RELEASE or financial task.
The same release root's `assemble_dec4_release_inputs.py` verified the
eight exact staged inputs, ACLs, 124 source members, launcher/dependency
pins and installed point handoff metadata without reading the future point.
Its read-only result `4294971f70e227bd34488f5f685df2aee59c207fd324a07b06f9f71a033ba84f`
explicitly withheld SOURCE/RELEASE because writer scope is not yet bound.
`Install-Dec4R6FuturePair.ps1` SHA256
`72e96978e421462d7fd0bf96aca3e93882581adb9f1efb7ba622b9101d3e93bf`
binds exact source/release/profile anchor and invokes the existing create-only
installer only in explicit install mode. Dry fixture readback passed, two
changed pins refused, and real unsealed inputs refused before opening COM.
Two fake-Scheduler races inserted a competing name after absence checks;
neither decoy was changed/enabled and any surviving partner stayed disabled.
Claude challenge: `INSTALL-RACE-CLAUDE-VERDICT.json`. No real registration.
The existing monitor image `be48f29e2750c8ef2c9fcc5d16d984bea35e90e353bcd02a1f195f9d2f6321af`
matched its pinned source and exact loopback/control-only configuration.
Do not use the capsule image as the monitor pin. Earlier R8 and H20 host
samples had unmatched actors; neither grants ownership or excludes diagnostic
ancestors. R6 still needs inherited protected/sensitive scope and exact
writer rules, including the generated capsule output root and retained input.
The protected inherited scope is now recovered in
`candidate-r6/writer/WRITER-STATIC.json` SHA256
`48304f2684a1aff80d0faebc043f8e5c6fac6af807949c06d36ef5992d874d7c`:
five inherited sensitive roots, nine protected roots including capsule and
retained workspaces, exact monitor pin and 11 non-own financial deny selectors.
This is membership scope, not current host grants. `bind_dec4_restore_rows.py`
and `prepare_dec4_final_plan.py` compose both actual-path roles into the
tracked parent/restore constructors and real unregistered COM definitions.
Both shapes matched the pre-source cards with computed source/release
digests. Historical claims were test input only; nothing was written to
SOURCE/RELEASE/ANCHOR or registered. Exact current claimant authority is
the remaining static input; runtime owner and custody checks remain.
The tracked bank coordinator publishes the original input reference before
entry dispatch and restores it on exit without a point callback, including
after a fresh process start. It joins exact original BankLeg identity/owner,
positive operational capsule closure, source, release, bank, basis and policy;
aborted or unknown closure is not a substitute for that record. It verifies
the original input bytes and rechecks both durable references at admission.
The retained-input/reference parent must be named in the writer census scope.
This depends on the real protected parent; it proves neither fill nor recovery
of a held intent. Claude challenge: `ENTRY-REFERENCE-CLAUDE-VERDICT.json`.
The same release root has `dec4-point-supervisor-handoff.py` SHA256
`a1ccd7de2c5eadeffb3047e7e033deba5d03c87fcae43bfecefa6d6f35995dac`.
It binds the actual installed v3 source and control ACL, then refuses before
the point hard stop without opening the handoff. Its invented read passed
and rejected missing, pending, changed-identity and malformed digests.
Use the separate `POINT-SUPERVISOR-DIGEST` with the existing causal reader;
it is not a forecast or a way to infer completion from the payload.

The named Dec4/Dec9 normal path now composes the scheduled BankLeg,
supervised-input adapter and existing capsule. It creates one source-owned
workspace per leg, with exact native entry or digest-only exit frame, pinned
guest binding, read-only admission mount and fresh result mount. A local
staging rejection before dispatch closes the known untouched leg without
refunding the consumed phase. Admission-file drift or preexisting output
after dispatch selection withholds the effect and preserves unknown.
The actual Dec4 census/observer policy, independent hard stop/recovery
and launch/exit profile release are not installed. Reuse R8's guard
and observer ordering with fresh pins, not old lineage or Nov9 windows.
Claude categorical review: A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
`CAPSULE-LAUNCHER-CLAUDE-VERDICT.json`.

Every guest owner request now renews source/window/owner and runs the writer
check on the same active visit, original CID/spec and recorded attach birth.
The host rechecks the leg, attach identity and deadline before acknowledging.
The actual census must detect additional actors even within that CID and
complete the end-to-end guest acknowledgement within its 13-second limit.
The exact observer was enabled with no hidden active instance at sample time;
the Dec4/Dec9 pair was absent. Neither fact proves effect-time admission.
Claude verdict: same A evidence root, `GUEST-ADMISSION-CLAUDE-VERDICT.json`,
SHA256 `1cbb121800b82e5ac65895064f74b6e79f4333699c2ab66433a8dd3f03db013c`.

The normal-path launcher now arms a separate quiet cutoff watcher after
the exact scheduled BankLeg is acquired and before observer/effect admission.
Only a restricted inherited handle to the actual root and an arm event cross
the boundary; the child verifies the root PID/birth and never reopens by PID.
Live checks bracket approval callbacks, with both UTC and monotonic cutoff.
The census receives the actual watchdog PID/birth and launched argv hash;
it still must independently match that actor and classify remaining writers.
Real direct Pythonw tests passed normal exit, cutoff termination, wrong-birth
refusal and watcher death. A separate inert test with the pinned R8 attach
Job also closed its recorded child when the root died. This proves neither
Scheduler behavior with a watcher descendant nor a complete launch/restore.
The legacy Job's suspended create-to-assignment sequence is not atomic;
do not claim an unassigned suspended child cannot remain on interruption.
Root termination cannot supply the separate daemon/native closure proof.
Claude verdict: same A evidence root, `ROOT-WATCHDOG-CLAUDE-VERDICT.json`,
SHA256 `2724d205ade809669d5d33a2a02a0c4ea47bdfc84b8c8d54d83c2dceed8046b2`.

The two observer policy plans now pin exact task definition/ACL, phase
clocks, source and separate roots. The original current metadata matched in
five read-only hidden-inclusive samples (COM 39--77 ms; not census latency).
The tracked quiet PowerShell bridge now emits the exact request-bound reply.
The real observer was read only; the clean subprocess/typed parser passed
in 0.590 s (actual pre-window clock was denied). Its native Enabled-only
primitive disabled/restored one dormant inert task with exact original
XML/ACL7, unchanged last run and confirmed removal. State/last run and
hidden-inclusive samples are checked before and after the switch. This is
not observer process closure: an action can detach, and a race on disable
holds the attempt. Keep mutation private until a durable same-leg owner
and independent native restore decision are wired. Evidence/Claude verdict:
same A evidence root, `OBSERVER-TRANSITION-NATIVE-SAMPLE.json`, SHA256
`049d240d8eb795208bdfdd404cccf40abbce2ba8627929506549f4ce5562ebd5`.

The exact writer guard can perform daemon metadata reads during guest
admission without replacing the acknowledged attach. The capsule matches
the recorded live child, not the most recently launched Job; extra unjoined
Jobs deny the request. The native actor join distinguishes raw vs parsed
command digests and withholds a same-CID extra or unknown process inventory.
The actual current source-qualified inventory/sampler still must supply those
rows and prove its effect-time budget.
In an isolated no-mount Docker fixture, native `top` saw one process before
and two with a second same-CID inert process, then exact cleanup. That is
a real reject signal, not exact namespace PID/birth. Evidence at the same
root, `DOCKER-SAME-CID-INVENTORY-SAMPLE.json` (SHA256
`b39e30ee136205ab364bbaaaa57c4112fa59c01c6904c8efccb60eac353dc6e1`).
The real inert Docker attach spawned `conhost.exe` under the original flag,
including after guest readiness. Only the new Dec4 attach now adds Windows
DETACHED_PROCESS (pipe handles retained). A pinned native Job mock-capsule
round trip passed both directions and 16 single-member samples, with exact
child join/daemon removal. Never classify an arbitrary console host as owned.

The named launcher now takes the exact source-pinned observer lease. It
stages phase input before writing an exclusive disable attempt tied to the
live BankLeg; a publishable result requires unchanged task activity and
the exact disabled definition. Readback and writer admission are rechecked
before effects. Missing results classify read-only, never repeat a switch.
Restore uses the original normal `CLOSED` record, original PID/birth absence,
same bank gate and separate native closure. The independent restore worker
and abnormal physical-recovery handoff are not installed. Claude challenged
the pre-disable/start race; the postcheck rejects any activity drift.
The protected native package read the real task and refused a pre-window
mutation before a native marker. Evidence at the same A root,
`observer-lease-native-cdeaf9db/NATIVE-LEASE-SMOKE.json`, SHA256
`bc755e37da2c1459f5a9ce5a505f2b6c1c0a33bf0981aee16242bfc0c9066bff`.

Every guest acknowledgement now brackets `docker top` by exact selected
daemon inspect samples for the acknowledged CID. Inert runs reject a same-CID
extra process or restart and confirm cleanup. The sampler transmits only
the daemon PID/start epoch/count to the current writer guard; it does not
prove exact Linux namespace birth. Treat the independent guest sample below
as a separate observation; the actual cross-owner census is still needed.

The Dec4/9 owner pipe now challenges the pinned guest before reading any
credential packet, and requires another positive owner check before the
guest can parse it. Compare the guest's PID 1, kernel birth and raw NUL argv
digest to the fixed command and same repeated guest facts; compare the
Docker PID/epoch independently across acknowledgements (not equal to Linux
ticks). TTY, reused stdin, logging, extra processes and late replies deny.
The real Windows Job/Docker network-none invented two-ACK round trip closed
the exact capsule. A evidence root as above, `guest-v2-native-396604a0/SMOKE.json`,
SHA256 `8c186dafa2607298b8365344c9034e87e589f895ab413cc91a929a6d9769053f`.
This is stream/owner binding under a trusted local daemon, not proof against
privileged peers or continuous process exclusivity. No real credentials sent.

The protected startup slot now retains the exact original restore owner
before observer disable, separate from STARTED/DISABLED/bank CLOSED; the
normal restore coordinator joins the independently retained digest and live
original/capsule closure under relevant-writer exclusion. The real inert
Windows fixture exercised startup handoff through restore in separate
processes, without changing the operating observer or broker:
A/execution/synthetic-observer-round-trip-dfe1877958a3/SMOKE.json, SHA256
`19be7b05d6d9e49de7d9af2f42c55b0785ac0fb2d484a76249153459257e1e70`.
Still bind the actual bounded external restore owner; do not reuse the
normal restoration route for an abnormal held claim.
Normal restore now calls the source-pinned, read-only daemon check while the
existing bank gate is held, before and after the attempted observer mutation.
It requires the exact local engine ID twice, absence of the old full CID
including stopped containers, and absence of a different CID with the same
visit/source labels. The actual Windows/Docker probe rejected both forms of
presence with an inert, no-mount container; passed after exact removal
(228 ms). This proves neither the independent Windows owner/Job lifecycle
nor exclusion of foreign writers. Live observer and Paper tasks unchanged.
Claude verdict (withhold without full native owner closure) is
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/RESTORE-CLAUDE-VERDICT-20261126.json,
SHA256 `073bff8edce02ada212ca49c14793a257f110bb638e896a5effc80b5602558a9`.
The scheduled action currently discards the restore startup handoff digest.
Pass it to one bounded restore-only child before disable, without changing
the direct Scheduler root PID or reusing the hard-stop child. Its restricted
root handle and exact retained Job-join proof must distinguish a normal
exit from cutoff. An inert direct-pythonw Scheduler trigger kept EnginePID
equal to the root; its separate child observed the exact root's exit using
only a synchronize/query handle, without requesting breakaway or opening a
console. Exact task and scratch cleanup were verified.
Evidence: A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
RESTORE-CHILD-NATIVE-b2a55ac7.json, SHA256
`91c217044fb420c2b5a15f5c0d469f27e1a11d3ff1e07ecc2334e572fa34e32b`.
Actual Job-join receipts, cutoff behavior and the bounded Enabled-only
mutation are still unqualified; the fixture did not touch the real observer.
An isolated Windows process probe separately confirmed the same query-only
handle can distinguish normal exit 0 from the cutoff code 20.
The tracked launcher now actually passes the retained digest to one pinned,
quiet child over its narrow startup contract and requires acknowledgement
before observer disable. Beyond null stdio, only the exact root's
query/synchronize handle and acknowledgement event are inherited. The writer census
joins this live child by its exact birth, root parent, pinned image and argv.
The source-pinned child entry still needs real closure and exclusion inputs
and the protected observer writer deadline. Nothing is installed by this change.
The tracked startup/acknowledgement code then passed in a native inert
direct-pythonw Scheduler fixture, with the root EnginePID unchanged and the
child observing exact normal exit. Task/scratch absence was rechecked.
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
TRACKED-RESTORE-PROCESS-NATIVE-faeed691.json, SHA256
`ef8af6cb64af32e8098cab6954038c7898227635f0ce1505c57a394d497405b8`.
This does not exercise native observer mutation or financial admission.
The capsule adapter now retains the original native Job/container closure
receipt only after `Visit.close` accepts it and the exchange returns normally.
Restore replays the exact durable record transition read-only, then rechecks
the same receipt under the bank gate. Cleanup after failed exchange cannot
publish a normal receipt. The native bounded observer write rejects after
the leg hard time plus 30 seconds, independently of the Python check; the
separate exact manual restore path retains its existing clock semantics.
An actual PowerShell invocation with a mock COM endpoint refused expired
restore before creating a native-attempt marker and reached only the mock
in the unexpired control. No real observer or bank was touched.
The tracked adapter also retained and re-read the receipt with a real
Windows Job, network-none/no-mount inert Docker capsule, and disposable
bank; exact container absence was confirmed after cleanup. Evidence:
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
NORMAL-JOB-RECEIPT-NATIVE-20261126.json, SHA256
`24a162ba18753dbbadb8269963379121607616395d2fb494da3bc5fe2353d655`.
Independent Claude review withheld the mutation until the protected child
attests the actual loaded dependency closure, not only its entry script,
and the writer exclusion holds through the mutation. Verdict:
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
RESTORE-STARTUP-CLAUDE-VERDICT-20261126.json, SHA256
`2ea6fe73eabad5d3cca92348c589b6d194692679574b17f313015d79421329a1`.
The tracked no-site restore child now verifies the exact source manifest and
protected root ACL, loads project imports from the verified in-memory bytes,
and refuses unlisted project modules. It joins the original handoff/PID/birth
before arming and rechecks the source under the held restore guard. A native
isolated Pythonw fixture ran the tracked bootstrap to a mock binding and
refused an extra module; no observer/broker effect. The actual protected
release's exact native binding and unbound-writer exclusion remain to be built.
The actual coordinator's 93 project imports also loaded through the
same snapshot loader with Python site disabled. Evidence:
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
RESTORE-BOOTSTRAP-NATIVE-20261126.json, SHA256
`13aa532eb1dc0d859c7f72927b47f04b302ef0f781d37fcf9042ee4b634e69e4`.
At the Nov26 native status sample the two old R8 tasks had no future time;
the pending point task was Ready with a future time, and both Dec4/Dec9
financial tasks were absent. This is status, not writer-exclusion or install proof.
The concrete restore binding now checks the original bank gate and exact
phase release, constructs the bounded transport, checks two known retired
authorities before ack, then checks their full native readback and current
writer census inside the original bank gate. Native read-only Scheduler
probe admitted a disposable disabled definition and rejected wrong ACL;
the fixture was never enabled and was removed. Evidence:
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
RESTORE-RETIREMENT-NATIVE-20261126.json, SHA256
`0bd5c01212e3fb0b7551db8969bf7067d8080139627b6d925ad5e647395399a8`.
The two exhausted R8 definitions are now disabled. Both complete native
readbacks matched the old parent adoption before mutation; no future clock,
demand/catch-up/repeat or hidden instance was found. Exact enabled backup and
disabled roster are under
`A/execution/h3-dec4-dec9-native-release-20261126-v1/r8-definition-retirement`.
`RETIRED-ROSTER.json` SHA256
`ef508fbcee0bc323730b194b4c3eb63f0312dfb51693379996b971eda9382a3b`
passed the independent tracked retirement reader. That proves disabled
definitions, not detached-process/container closure, original custody or
bank admission. The installed Dec1 H20 exit and reader remain Ready.
The pinned H20 compatibility reader reports the entry's attempt, acceptance,
fill and terminal fields; an exit fill only changes its inventory projection.
Before Dec1 qualify a separate exit-specific categorical readout against
the exact exit callback and contract. Scheduled start is not sell authority:
the host window begins 14:25 UTC, the financial window begins 14:30 UTC.
Existing join roots: A/execution/current-h20-reader-parent-completion-20261101-v1/
BINDING.json and A/execution/current-h20-exact-outcome-reader-readiness-20261031-v1/
runtime-r4/reader.py. No H20 outcome/custody was opened in this audit.
The tracked phase readout now reuses the pinned R4 input/replay checks
but separates entry and exit attempt, acceptance, fill and terminal.
An entry fill with no linked exit leaves the exit unknown; an orphan
exit control rejects the whole projection. Native network-none/all-RO
Docker exercised the new guest's full synthetic admission with empty
invented custody, and correctly reported an unknown exit. Evidence:
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
H20-PHASE-GUEST-NATIVE-20261126.json, SHA256
`b95f5499b0d56d1752d2a4afc1d3d081704a7edb6b88120e7c71560e10153a3e`.
Freeze the new reader guest and exact after-event host/output profile
before private use; the old host's entry-only result ABI is not that
profile. No previous reader token was reused and no order ran.
The real native lot-interference check rejected an invented different
SPY cohort's exit and withheld both phase outcomes. Claude challenge:
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
H20-PHASE-CLAUDE-VERDICT-20261126.json, SHA256
`d5ff06585362397854673af1b94af9a6a132f89d0c9f28799b78c523c9181b4e`.
The production task and custody are unchanged.

The Dec1 phase host adapter now checks the six exact read-only mount targets,
separate phase DTO, pinned envelope checks and independently retained native
result digest. Tests rejected replay, stale clocks and replaced result bytes.
The installed read window is Dec1 14:41-14:43 UTC for starting, hard stop
14:46 UTC. Original owned exit remains Ready Dec1 14:25 UTC.
The tracked transport adapter now composes the exact r2 metadata/Docker
sources and r3 bounded Windows Job transport, retains the five fresh
admissions and refuses partial closure. Focused invented joints passed.
Finish the protected one-shot entry, exact exit/custody admission, fresh
claims and actual joined native smoke. The publication adapter now joins
the exact closed/result bytes and commits a digest in a separate protected
directory; no actual publication. V2 now returns only the gross PnL sign
from the native-validated, distinct, positive matched terminal fills of a
closed-flat pair. Missing, conflicting or noncurrent fill amounts are
unknown; never persist fill amounts in this public envelope. Even a
reconciled flat lot does not establish fees, booked settlement or net PnL.
The next private accounting join needs separately evidenced fees and booked
cash tied to both exact fills. Existing V1 evidence is retained unchanged.
The transport now requires the original Dec1 start, operational closure
and return bound to the exact release/round/phase and window. It validates
the original BankLeg closure and joins the observer restore to the exact
closure bytes. The protected caller still must supply fresh Scheduler and
outer PID absence plus qualified custody claims. This is neither OS-origin
proof nor evidence of an order effect.
Fresh actual Scheduler readback corrected the outer lineage: the Ready
Dec1 exit currently uses lineage repair Source `a62fd1c5` and operational
release `6a9cff97`, not the historical direct action. The adoption code
calls the unchanged financial Source `c42867fa` / release `a4a7ceb1`;
the exact output roots, clocks and original bank scope match. Its
read-only exact definition/API7/PID probe is staged at
`READ-EXACT-EXIT-PROFILE.ps1` in the V2 code root. Pre-event metadata
passed and a premature positive absence request was refused. Full digests:
`EXIT-PROFILE-READBACK.json` in that root. Bind that pinned probe as the
outer callback of the future reader; no change to the original Task.
The tracked transport now calls that exact outer probe itself, using
write/delete-denying Windows handles on both pinned PowerShell and script.
Native pre-event readback passed through the Python call; it is not
after-event PID closure or current custody evidence. Still bind the final
reader source/claims and independently protected scheduler/read profile.
The monitor-era claims were verified to reach both the Python and native
headroom inputs. Adding the exact repaired H20 launcher path denied an
invented writer in the unmodified scoped classifier. An independent
metadata-only Docker read matched the current web bootstrap and physical
volume rule; changed-bootstrap and changed-mount fixtures were rejected.
`CENSUS-INPUT-RESULT.json` and its verifier in the V2 code root retain
the pins. Bind the typed web overlay into all five fresh admissions;
this probe does not attest full current custody or authorize a read.
The transport now installs those exact metadata-only wrappers into each
fresh admission, checks both claim consumers and preserves the original
and repaired writer deny paths. Physical volume queries go through the
same native Job/deadline. V2 `DEC1-BINDING-CANDIDATE.json` SHA256
`876d701e905550d156bdb0f9a36a96b66d109a4411416a4365e7d4af65bacff3`
passed inert assembly; only reader/SDK mounts and relevant read metadata
changed. A protected import-only caller now joins one immutable profile,
once-only claim, transport and publication. Direct Scheduler owner/source
binding and joined native rehearsal remain; no live census or private read.
The code-only host package at the same root's `host-code/SOURCE.json`,
SHA256 `2fe4a19f656ebe12271272a8ea00726a897561b3870ffb9e8491e447f3edb138`,
verified all 566 members and imported from direct CPython `-I -S -B` after
pinning the declared three-file TZPATH; the early path refused without
reading a profile. Retained `HOST-CODE-VERIFIED.json` records the first
cause, code ACL and pins. No activation or protected Scheduler release.
The hidden direct caller and protected output roots are now staged. Its
native `HOST-BOOTSTRAP-SMOKE.json` SHA256
`0c4390e2c969eb998a438c7fa22766c94285bcc1e5af8dc72c935f07def24865`
records import success, wrong-hash/early-run/invalid-mode refusal and no
claim or publication. The original exit is still Ready and the reader Task
is absent. A trigger-fired synthetic task exercised that exact verifier
twice, rejected a wrong profile hash and matched an independent EnginePID
and instance GUID. Its first fixture lacked the declared timezone files;
reusing the existing pinned TZPATH fixed that fixture. Both temporary tasks
and scratch roots were removed. `HOST-NATIVE-SCHEDULER-COMPONENT-SMOKE.json`
SHA256 `847dc33f598422c2f832432ee0aa9dce3d519ab964fe27c0a0f633a750400efa`.
That component fixture did not invoke transport/publication. A separate
trigger-fired fixture passed the actual entry, five-phase transport
orchestration, publication and protected-digest reader together; its
broker/custody/Docker edges were invented. Duplicate attempts and modified
result bytes were refused. `HOST-JOINED-SYNTHETIC-PUBLICATION.json` SHA256
`3e82c1f951bb0f3a58cc9534043819b1826faebc5135ba31f4263dc54d09c0bb`.
Both the fixture Task and scratch are absent. Claude's challenge distinguishes
installation from start-time source checks and the absolute child deadline.
The independent `protected-host/TASK-INTENT.json` SHA256
`7305347d7ac702b47d9baeb3886c59190fc62849b3065b9bd77044e4d3d48b9a`
binds the exact argv, action digest and future start/stop. Its action and
clock matched the actual bootstrap's Python codec.
`thericher-h20-dec1-readonly-outcome-20261201-v2` is now Ready for
Dec1 14:41 UTC, never run, zero instances. Full expected XML in both native
views, API7 ACL and hidden-inclusive emptiness matched independently.
Windows inserted principal/action attributes on first registration; the
same disabled definition was verified against an explicit draft and
enabled without re-registering. The original exit was unchanged.
`READ-ONLY-TASK-INSTALLED.json` SHA256
`24b8ae229930d39a1ebb2d30c040a0c67ddbc2f2dcf872aac415c68d7bc681b5`.
Verify the exact runtime publication after its owned window; there is no
private read yet. After Dec1 14:46 UTC, the credential-free
`read-installed-publication.py` at the same root verifies the installed
release and protected publication digest before reporting only categories.
SHA256 `f0c95eba52dd90441cccf874f91348d83b35b6a227463b8f7fd0bd4077880617`.
The actual early call refused with no result read; invented missing,
malformed and tampered markers/results also refused.
The startup conditional verdict is retained
in this receipt: this attests startup on the assumed-honest host, not
pre-bootstrap loader integrity or resistance to host tampering.
The same frozen no-site code also assembled the exact candidate, including
the typed wrapper, without a live census. Three isolated web metadata
checks took 0.723-0.828 s end to end; not full phase/custody timing.
Claude conditional verdict at the same root's `WEB-PHASE-CLAUDE-VERDICT.json`:
one metadata latch cannot substitute for all five fresh admissions; the
protected once-only claim stays outside the measured custody.
Claude's `EXIT-LINEAGE-CLAUDE-VERDICT.json` requires fresh writer identity
and custody census, not just disappearance of one controller PID.
V2 code is staged under A/execution/h20-dec1-phase-v2-code-20261126-v1.
Its exact 1057-member guest source pin
`1caa137e525fbfa45867e020132ea01c0705ad140f3a3b56f49a519a6dc6219f`
passed the two-admission network-none/all-RO empty-custody Docker fixture.
`INVENTED-GUEST-RESULT.json` SHA256
`ec2c97b118ccd5e24ce21353508e5fcdc46ebb69e3452d78c4729633def4ad9b`.
Synthetic custody/volume removed; no operational host admission or read.
The reader and SDK root ACL pins are in `CODE-ACL.json`, same external root.
Claude conditional verdict: `CLAUDE-VERDICT.json` at the same external root.
V2 uses the native cumulative totals and retained exact lot check, never
single execution fragments. It does not include distributions or cash events.
KIS's [official coverage table](https://github.com/koreainvestment/open-trading-api/blob/main/legacy/README.md)
marks overseas order fills/current balance as Paper, but not its period
PnL, daily transaction or settlement-basis balance. The official
[settlement sample](https://github.com/koreainvestment/open-trading-api/blob/main/examples_llm/overseas_stock/inquire_paymt_stdr_balance/inquire_paymt_stdr_balance.py)
does not provide a demo route. Do not infer exact fee/booked cash from
orderable funds or switch to live. Paper fee/settlement source not established.
Historical pre-install Claude verdict:
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
H20-PHASE-HOST-CLAUDE-VERDICT-20261126.json (8d041f9d97b59da0edbc4badf7aaa1804aa28fdc29b3642dd235069ee135355b).

The tracked Dec9 Scheduler probe also matched its own PID, actual
registered action/ACL and current instance in a native direct-Pythonw
inert task. Only the fixture used a synthetic task name; it was removed.
This was not the Dec9 action, full native process/custody proof, or
permission to dispatch. Evidence:
A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
DEC9-SCHEDULER-PROBE-NATIVE-20261126.json, SHA256
`a58598539cdf63ea680cce13b2f7350b95149808f9fbd5c90f9f6489313c8cd1`.
It now brackets the exact native Scheduler query with real process
image, argv and creation FILETIME samples. The tested venv pythonw shim
redirects to a child and cannot serve as the direct task identity.
Use a protected direct launcher and retain exact source, profile, prebind
and capture ACLs before activation. No real Dec9 collector was started.
Independent Claude review withheld release pending actual gate acquisition
by the exact authorized writers (including mixed-OS and demand-start paths).
Verdict A/synthetic-evidence-h3-scheduler-instance-20261125T194947Z/
RESTORE-WRITER-SCOPE-CLAUDE-VERDICT-20261126.json, SHA256
`05044301c3869ad6f8bf6abf024aa21fdf943f8fa4310afa853049d09da2d4bd`.
The Dec4 point task is Ready on v3 at Dec3 21:47 UTC, one action and no
catch-up. The independent readback above proves installation only. Both
financial task names remain separate; this change did not create them.

The named launcher now requires the concrete Dec4 scoped writer census.
It retains the old pinned metadata tools and classifier, not old release
authority; binds the profile to the existing bank/gate and its writable
mount roots; and uses one fresh snapshot per writer boundary. Running
Docker membership brackets projected inspect and Windows actor capture;
only the pinned visit can identify an own CID. Owned actor handles and
bind identities are rechecked, including Docker Desktop drive aliases.
The actual read-only producer sampled this host and daemon in 1.817 s.
Historical claims refused `unknown_custody_capability`; this is not current
role qualification or end-to-end effect latency. See A evidence root above,
`writer-census-native-8e744006/SMOKE.json`. The newer count-only probe at
A/execution/h3-dec4-dec9-native-release-20261126-v1/NATIVEWRITERCANDIDATES20261126.json
(SHA256 `350cfe2d4e7cd68ad9497341904cd4ceedfc9e19f9778c264b8b06e49f83bbd3`)
completed in 1.809 s. One running container matched a projected rule; all
four host candidates were unmatched, three in the observed diagnostic
ancestor chain and one outside it. The diagnostic does not exclude any
candidate, attest physical mount capability or admit financial effects.
Claude's categorical challenge is `WRITER-DIAGNOSTIC-CLAUDE-VERDICT.json`
beside it. Bind the actual launcher/Job lineage and qualify other current
actors with the scoped classifier before protecting the release and restore
profile. No scheduled definitions or private custody changed.
The direct no-site `pythonw` native root/watchdog join passed using the pinned
CIM collector and exact process handles. It returned only the two expected
actors and refused a 100 ns native birth mismatch. Collection plus join took
2.011 s; this excludes live Scheduler, Docker and effect-time admission.
Same root, `INERTNATIVEROOTWATCHR2.json`, SHA256
`05e1aa81a0fb28f5edfd4b971d29870ba0c1504afab363fa9c280499da671ee2`.
R1 refused without the explicit no-site timezone dependency. Use the derived
post-install profile with an independently protected anchor, not a hash cycle
through the source/action; Claude verdict `PAIR-PROFILE-CLAUDE-VERDICT.json`.
The live Compose `web` role and prior Paper worker share the exact emergency
named volume. The worker's existing readers open a writable lock even on
read; an inert current-image named volume proved a read-only remount refuses
that lock. Preserve it as one source-attested control-only overlap, not a
private-custody exemption: unrelated writable mounts, broker credentials,
ledger, reservations and token-state may not enter that role or volume.
Claude favored this narrow classification over changing every native reader.
Evidence: `native-emergency-lock-ce57d4b8/SMOKE.json` at the same A root,
SHA256 `8de5e11bccc24572fe9c9b5ffaa2e3cb6f5a86cdcffd242d3b5b840abde4315c`.
The tracked classifier now handles that role when named by an exact image and
bank-bound profile. Only the matched local loopback dashboard is removed from
the private classifier; other actors and its volume remain subject to the
existing rules. Docker's redacted projection and default-local control/telemetry
layout matched the live web container. Native image inspection with no network
or mounts found current server/emergency bytes but older operations/view
members (Git 045882cd and 6af88d2c) and no newer read-only server. This is not a
source-qualified current dashboard release or effect admission. Build/attest
the selected dashboard image and the actual bank-backed profile before using
the option; no web restart, Paper task installation or order was performed.
Built a replacement candidate from Git 819cb458: `thericher-v2-web:dec4-review-819cb458`,
image `sha256:8fb0963b6987985492b2f16edadc2dcaad2bded18fa8e956f579af2b0916f23d`.
Seven exact dashboard/control members and both CLI parser imports passed in
the no-network/no-mount image. Six invented loopback HTTP checks also passed
in the isolated read-only candidate: health, unknown input, valid input, HEAD,
POST refusal and foreign Host refusal. It is not installed on the host port.
The existing local 8787 health route returned 200. Two Docker backing reads
with a disposable bank plus the real monitor mounts agreed in a 427 ms
partial probe; the disposable bank was removed. This was not the real bank,
full writer census, or a timed credential exchange.
Offline Claude challenge identified local-driver bind aliasing as the strongest
counterexample; the source checks non-aliased default-local backing again after
classification and refuses drift. Docker refused the declared bind-alias
volume in a disposable, unmounted negative probe; cleanup was verified.

Nov30 first-slot technical repair (installed, not executed): the frozen SELF file is
a training bundle with model/optimizer/RNG namespaces, not a bare state
dict. The shared loader now restores only exact model tensors from the
verified bytes. Both original CPU callbacks passed on 17 invented inputs
from the new frozen source, and early native launch did not create a run.
Repair source `f37981f4d4cd232be6f5382749fd5c50a14195e93e87f535d6286aec57244a44`
under A/research/h3-nov30-fixed-half-forecast-20261130-v1/source-v2.
`MIGRATE-NOV30-SOURCE.ps1` in that parent, SHA256
`b2cb4b1c3b89ac41ac9f402539d9c7c696da7dbd2afd59005d1a403753cae1d6`,
passed validate-only, then updated the same unrun task. The first-slot
reader now accepts only source-v2. The frozen producer,
real parser and both original CPU checkpoints sealed invented features;
the native reader accepted the resulting closure and projected 17 names
from invented original pages. The old pin is rejected. Independent native
readback at Nov26 00:46 UTC found one Ready original task on source-v2,
unchanged ACL, non-action fields, principal and Nov30 14:12 UTC opportunity,
no instance, no run root. The original XML and ACL are retained beside
`NOV30-SOURCE-MIGRATION/INDEPENDENT-RESULT.json` in the same parent,
SHA256 `6cd785b7d2e81cb1cc6ba414b5f82ce4e74a759c8d57ce21ae9888cfb4fc28e8`.
The reader copy inside the frozen producer tree still pins v1. Use the
separately pinned corrected reader for block-end. Do not replay migration,
edit the frozen producer tree or create a duplicate. Neither actual forecast
nor target was read.

The tracked Dec4 fixed-half CPU launcher now verifies its independent source
tree and the exact synchronous Dec3 writer before invoking the existing seal
core. It binds the receipt digest to positively absent writer PID, and
rejects a late or changed host result. Named protected host, hard process
tree bound, independently retained exit/seal digest and real joined native
smoke are still needed; CLI is disabled. No Dec4 forecast was launched.
The code-only source now verifies all 561 members and the independently
pinned Dec3 source at A/research/h3-dec4-fixed-half-forecast-20261204-v1/source,
SHA256 `30b37958da1b7412e2e07ddaea36f7b067147c3e52d0c657135b5415fde14953`.
`SOURCE-VERIFIED.json` in the parent records the actual protected root ACL
pin and missing host. No payloads, run or task.
The separate Job bridge now binds the pinned runner's digest to its exact
child PID/birth and admits the receipt only after a zero exit and empty
Windows Job before cutoff. Invented native failures were withheld. The
protected actual host and independent digest retention are still missing.
The Windows Job inherits the caller's token. Env scrubbing and Job lifetime
alone do not block outbound connections or unrelated files. The next
native isolation probe must exercise a real restricted token, read-only
inputs, isolated writable return and independent receipt retention.

Follow-on: the native NET25 pending repair verifies the original cohort and
request under the existing policy lock without reserve, submit or cancel.
The wire filter refuses order endpoints, permits only qualified Paper
account/identity reads and one token attempt. Invented partial/cancellable
order stayed pending; an already canonical terminal plan resumed the
journal write with no wire. No actual broker or financial custody touched.
The recovery guest now binds the exact original pending request and physical
receipt under a separate bounded window. It projects terminal proof only
after a durable prepared-proof callback and native readback. The finalizer
requires the exact proof, independently joined guest closure, and original
claim before closing the operational lock. The tracked host handoff verifies
the retained proof and independently pinned Job/container closure, then
publishes before finalizing under the bank gate. The actual supervisor still
needs to produce that joined evidence and durable proof. No original lock
was cleared.

The fixed-half first-slot target reader can validate the exact Nov30/Dec3
capture and forecast closure after Dec28 21:00 UTC. It projects typed marks
from the original native pages, without scoring. Its host isolation, readout
caller and other block slots are not deployed; no target opened.

Follow-on: supervised abort recovery closed the exact acknowledged
container in a native isolated Windows/Docker run while leaving the original
BankLeg bytes and financial reservation untouched. Unknown create, missing
Job identity and missing original container stay held. A separately scoped
native reconciliation-only guest is still required; do not route the old
reserve/submit/cancel recovery API merely to inspect. The one existing Dec3
capture now has a metadata-only target hook before H123 publication; the
synthetic combined proof passed and no actual target task was installed.

Nov27 early-close Data owner is installed once and Ready, with zero
instances and next 2026-11-27 18:30 UTC (Nov28 03:30 KST). Task:
`thericher-h3-nov27-modp1-owner-20261127-v1`. Source manifest
`4420f9c63ac74c480aa381ad0510eae8df5a42fd0d6f83cfa8d9724154c12f53`
at A/data/h3-nov27-modp1-owner-20261127-v1/source/SOURCE.json.
Quiet pythonw; no demand, catch-up or repetition. No run directory existed
on readback. This capture has no broker order authority.

Nov30 forecast owner is independently installed and Ready, with zero
instances and next 2026-11-30 14:12 UTC (23:12 KST). Task:
`thericher-h3-nov30-fixed-half-forecast-20261130-v1`. Source manifest
`6cef92fda598c0f1f9aada60ca7a49b80ce50bb8f8b323129cc2db3144629c24`
at A/research/h3-nov30-fixed-half-forecast-20261130-v1/source/SOURCE.json.
It reads only the exact finalized Nov27 input plus pinned model files;
successful consumption requires the forecast run's OWNER-CLOSED receipt
with the exact seal digest. No forecast run existed on readback.

Follow-on: the pinned Dec4 capsule adapter exercised the exact BankLeg,
Windows Job and network-none Docker path for a successful response and
for a stalled child. Both proved exact daemon absence. The production
launcher and mount/owner/observer checks remain. The tracked outer host
watchdog proved that interrupting the original owner can leave the exact
synthetic Docker container running and its bank claim unchanged. The
fixture container was removed; no production claim was touched. Exact
post-crash daemon and bank reconciliation is still required.
The Nov30 loader verified all seven original model/FIT/code members without
a forward. The dated forecast caller now joins the Nov27 owner, attempt,
READY and input digests before the seal; missing input is not a no-signal.

Follow-on: the Dec4 host byte exchange now drives an already-owned child;
ordered owner replies, final EOF and exact receipt readback passed with the
pinned Windows Job helper and an inert network-none Docker container. Exact
fixture removal passed. The named host CapsuleVisit, time supervisor and
Scheduler owner are not yet bound. The tracked Nov27 data producer uses the
same capture/READY implementation as Dec3; tests exercised its early close,
wrong response identity and publication cutoff. No actual capture, fit or order.

Follow-on: Dec4 host receipt verification now accepts only exact duplex and
retained bytes, zero exit and matching phase/source/input/policy. The
historical pinned Windows Job helper joined an inert blocked pipe tree; this
does not prove the new launcher's absolute deadline or daemon closure. An
isolated no-network Docker fixture was still running after its attach Job
joined; the exact owned container was removed and absence verified.
Separately, the existing MODP1 capture and H123 READY format passed an
invented Nov27 18:00 UTC early-close to Nov30 pre-open input smoke. No actual
capture, forecast, fit, installation or broker execution.

Follow-on: the Dec4/9 protected task plan and the Linux NET25 guest executable
are tracked. The no-network Docker test parsed both Windows-generated frames;
the actual executable refused early execution and retained byte-identical
categorical output. No private mounts or credentials. Claude challenged
post-effect failures being mistaken for no effect; faults retain financial
unknown, and the native transport rechecks admission at the request boundary.
Host launcher/source, writer/observer guard and timed containment still need
an integrated proof. The named pair is not installed.

Follow-on: the dated scheduled coordinator uses the existing BankLeg and a
single durable capsule visit. It restores caller-pinned entry bytes inside
the lease, then frames the exact NET25 guest cohort; Dec9 sends no proposal
body. Invented Windows process ownership/closure and canonical frame tests
passed; unknown reservation remains held. Read-only, network-none Linux/amd64
image `4bb201b5` parsed the Windows-host entry/exit bytes and the real guest
denied access before custody. This was not a qualified financial capsule.
Actual named source, launcher, writer/observer guards and capsule remain to
bind. No trade or install.

Follow-on: Dec4 point V2 measures input verification and inference completion
separately. Its verified DATA/READY/POINT binds to exact native NET25 bytes;
an invented NYS target passed native encode/decode and stopped at the real
guest's denied owner callback before any custody/client access. The same
entry input restored from an immutable owner reference with POINT absent.
One separately scoped invented CPU smoke also ran the exact pinned LSTM,
V2 POINT, NET25 encoding, and byte-identical restore without POINT end to end.
No actual order or scheduled owner. The fixed H3 study has a pure block
reducer; no forecast/target admitted or scored in this turn.

Follow-on: native inert future pair passed all six ordered readbacks using
the tracked protected profile derived before registration. Exact ACL7,
local-offset trigger serialization, export/default omissions and both XML
surfaces passed. A pair without independently authored SecurityDescriptor
in both drafts lost that XML field on the second task and correctly failed.
No manual run or live action; all inert tasks removed and verified absent.
The named Paper pair and runtime PID/birth proof are still pending. The Dec3
DATA and Dec4 POINT entry APIs now share exact roots/pins through an owned
DATA receipt; no scheduled acquisition or model point was run.

Follow-on: fresh-pair readback now requires independent complete `ExportXml`
and `DefinitionXml` pins for all six phase/stage combinations. Mock fixtures
with distinct native/export forms passed and mismatches were denied. Actual
inert disabled probes identified nine omitted export defaults and two native
registration additions (`URI` and `SecurityDescriptor`). Unprotected DACL
grew from three to six ACEs; protected DACL retained the three authored ACEs
in order with owner/group unchanged, while descriptor flags differed. The
probes were never enabled or run and were verified absent after cleanup.
No trading or Data task installed; the new exact native expectations/caller
and runtime proof are still needed for the named candidate pair.
Throughput review: the historical model-free INTC manual baseline has a native
handoff but no current qualified caller or fresh window; R8 is expired and
the SPY recurring task is a separate owner. No already-qualified faster pair
found. Preserve the Dec1 H20 exit as an existing duty, not a new entry slot.

Follow-on: dated Dec3 capture-to-H123 producer and Dec4 one-forward shadow
publisher/reader are tracked. An invented input passed the pinned LSTM CPU
forward and exact retained 18-row weight encoding. No new fit, real market
input or Paper point. Native TASK_VALIDATE_ONLY accepted an inert future
definition and the invented name remained absent. Historical R8 read-only
COM inspection showed two native XML surfaces differ structurally. Confirmed
on one fresh, inert disabled fixture: nine leaf-path differences, both Source
and Description exact, shared XML/API guard passed, zero instances, ACL7 text
not equal to input SDDL. No enable/run. Removed only that exact fixture and
verified absence. Named executable runtimes still pending. Use independently
pinned native surface/ACL expectations, not runtime normalization by guess.

Follow-on: capture closure and exact H123 input files are joined by a last
READY record; the reader checks the pinned source/date/digest and validates
the same byte buffers used for model inputs. Full invented host proof passed
with Source72's pinned feature and parser, no model run. The fresh ownership
and point publication are not installed. Separate frozen target projection
does not read predictions or create an evaluation result. Installer readback
was verified with mocked native XML/ACL7 and instance surfaces, not a real pair.

Nov26: desktop long goal is active, with one milestone in NEXT_CODEX_GOAL.
GOAL_SCRIPT now specifies repeatable Paper execution and independent net-edge
research, using scoped Claude CLI and parallel disjoint lanes. Claude supplied
the first draft of the fresh H3 capture worker; parent corrected storage and
custody assumptions and verified against the actual native capture parser.
No real capture or order ran. Dec3 post-close owner and publisher still unbound.
The future-pair installer core passed mocked partial-mutation refusal tests.
The Windows in-memory definition and absent-name query found the real
`FileNotFoundException` mapping for HRESULT 0x80070002; support it without
weakening unknown-target refusal. No task registration or execution in the probe.

Nov25: shared native task constructor/readback checks the same frozen phase
and stage across registration XML and Scheduler API shape (mocked). Exact
historical Nov9/12 definitions had no next run; no new definition installed.
Strict requested-vs-returned daily identity is enabled for H3 only, with
legacy query keys unchanged. The tracked writer passed a full invented panel
through the hash-matched original H123 feature and parser. Fresh owner/custody,
native canonical XML/ACL/instance/PID verification and a fresh point are still
required for actual use. No new model run or broker effect.

Follow-on: the existing dashboard source now leads with today's observed
order evidence, project inventory and saved control requests. Past execution
details remain expandable; short account tables fit a narrow viewport. On
six synthetic state/viewport combinations, all three controls fit above the
fold, keyboard focus reached each, and axe-core found zero automated WCAG
A/AA violations. Its only inconclusive check was the decorative refresh glyph,
measured separately at 5.95:1. Candidate local image
`thericher-v2-web:operator-overview-20261123` (4745ec7b) built; existing 8787
still runs be48. Do not change image identity under a frozen owner contract
without qualifying the exact new actor or positively closing relevant owners.

Paper successor registration and scheduled preflight are tested components,
not a deployable pair. Per-launch diagnostics no longer consume the legitimate
slot. A returned owner proof and current start window precede a single exclusive
claim; an interrupted claim stays consumed. Prove the actual installer-to-owner
handoff in the successor; neither the claim nor the diagnostic is admission.
Follow-on: the tracked native binding passed an offline smoke through the
hash-matched R8 `scheduled.py` and `controller/owner.py` with invented metadata.
Wrong coordinator PID did not claim; valid proof returned the same guard for
rechecks. Independent in-memory XML readback proved exit-first enablement and
rejection of missing Source, wrong Description and disabled exit. The actual
successor launcher/installer and native OS checks are not yet packaged.
Dec4/Dec9 remains a candidate only; exact Dec3 post-close OHLC60/19-name
input and fresh publisher are absent. The native MODP1 panel smoke passed for
the full date grid; historical Nov6 first-page full19 coverage is confirmed,
not a guarantee of Dec3. Use the actual strict source/custody/response identity
checks before qualifying the successor producer.
No replacement Task or broker effect.

Nov9 entry ran and closed without timeout, with an unavailable host terminal
before `owner.prove()` reached the attempt marker. The startup file records
`ValueError` at `scheduled.py:25`; the underlying denial string was not kept.
Actual registered XML lacks runtime-required RegistrationInfo.Source and has
different Description. The owner comparison keeps both fields. Treat this as
a demonstrated install/runtime mismatch, not a proven first failing guard.
Terminal bc0bfc96 and child closure f54578a7 in R8 runtime receipts preserve
the attempt. No new order/fill/holding or reservation conclusion follows.

Nov12 exit and Nov13 W25 capture never ran. Kernel-General System events
208796/208797 place both due windows between Nov11 21:19 KST shutdown and
Nov14 22:42 KST boot; Task Scheduler Operational logging was unavailable.
Neither task had wake or catch-up enabled. No definitions changed, replay,
new KIS call or private custody access in this diagnosis.

Nov9 fixed-half research: CLOSED_UNMEASURED, locked target not admitted;
retain original pre-open seal b4478e07; no alternative target or result of zero.
Next five planned H3 intervals and requirements are in RUNBOOK. Neither the
new tracked startup helper nor that forecast calendar is a deployed worker.
Nov23 verification supersedes the historical suite below: 8/8 workers,
20,336 items, 20,310 passed / 26 Windows symlink skips / 35 warnings,
421.44 seconds, guarded helper exit 0. Focused new tests 21 passed.

## Company Reality

coexistent-native-paper-execution-runtime-v1 is UNFINISHED. No newly qualified
exact owned acceptance/fill/current inventory/terminal reconciliation/net PnL
follows from tests, installation, unbound history rows or research profits.
No operator decision currently blocks ready private work. AGENTS.md owns authority.

Preserve ONE original initial virtual-cash B/10, F9 UNKNOWN-HELD, all original
pending identities/reservations/costs/losses/exits. No profit refill, foreign
adoption, substitute unknown request or release from absent holdings/orders.
Never read/route KIS_LIVE_* or expose secret/raw private financial values.

## Installed Opportunity

R8 SOURCE29ccc is ACTUALLY installed on the SAME original two tasks. Parent
preflight Nov7UTC02:58:31 proved original30bb owned programs/CIDs/attempts=0;
one bounded batch updated and enabled EXIT before ENTRY. Final independent
complete XML/API7 ACL readback at02:58:40: both enabled, zero instances.
Nine owned Jobs closed; no Task.Run, KIS, credentials or private payload reads.
Same clocks, Source72 point, model, original bank/B10/F9 and identities/exits.
Result f88ac16fc0f278f8a3203acb82c7104f112548c23b1ba6b232b471b2e82988bf:
A/execution/current-nov9-r8-parent-migration-20261107-v1/RESULT.json.
Original30bb installation/adoption48df stays historical. Never replay either
installer or the consumed migration batch. No due-time admission or fill yet.

| Exact owned task | UTC clock |
| --- | --- |
| thericher-net25-lstm-h3-nov9-entry-20261109-v1 | Nov9 14:31..<14:35/hard14:37 |
| thericher-net25-lstm-h3-nov9-owned-exit-20261112-v1 | Nov12 14:30..<14:35/hard14:37 |

Quiet pythonw/no demand/catchup/repetition. Source72eb95e32abfdc96bb7e72c1628177a51633fbf5da74c74be5f77d35bcdbd4d5
ACTUALLY published Nov6UTC21:47:03.960191:17known/4positive_H3, savedbest10
LSTM60+IND8/oneforward/0training. Parent reader21:48:46 PASS/zero payloadreads.
POINT4a602d3bf4db4e800a8ee82edd8c06650f93702464f046f777f8d8e91511b7a5,
CLOCKS1f36092d990de563cc4899156a9487da97b5e6c9487b7ff4c9c5632006bf0555.
PUBLISHED_SHADOW_NOT_YET_VALID; valid ONLY Nov9UTC14:25..<14:35. Bound Data0f9/
PLAN47f1 READY/seals/closure were validated by publisher, not independent
provider-finality/PIT/OS-origin proof. No stale retag/placeholder/retrain.

R8 public result reader8742d364/26 checks (RUNBOOK) after each phase hard end.
Old7f506317 was 30bb-only. New reader is operational, not private custody or
OS-origin proof; no receipt or incomplete chain remains unknown.
Nov9UTC11:36 Scheduler status: both enabled/Ready and never run, no KIS call.
Original entry remains due Nov9UTC14:31, public read after14:37. Any positive
financial claim must bind the exact original request and attributed fill;
fresh broker holdings need a separate scoped same-account read. Existing
decoder's old `publisher` spelling does not accept the R8 `publication`
producer; do not reuse its consumed execution command or rewrite receipts.

## Runtime Recovery

Old R4claimsf562/control-contextefc081 pins Node1fb7137c/bf3c. Current Codex
Node9c26d707/716e/manifestdd09 differs. Getter3ce1/API0138 captured three exact
programs as safe ASTs,1CIM/2fakechecks/all4Jobsclosed/0private-KIS-Task-profile
effects. Independent review5f72/API29b9/fields6d05 qualifies SAME managed
control_reference only, semantic_source_grant:false; Parent11+13refs match.
Literal-dependent/transitive startup equivalence remains unproved, no Node grant.

R6bdfd/R7f6a are CLOSED FAILED,0pairs; preserve161.714+10.571partialdebits.
R6had16grammar+17actualFrameGuard proofs; R7fixed Frame/pair namespace separation
but lacked CONFIG-DELTA.json. Compositional1667 and route94f4 supported only
subsets, not deployment. Do not rerun/retag these failed scopes.

Parent then repaired the COMPLETE qualification manifest/active reserve in a
NEW scope, preserving financial code and original private/RW/input/risk/clocks:
A/execution/n9h3-control-r8/c1.
SOURCE29ccc64da6c2c23282d9411ddad90762cf6ae77f18be00790b56d6afeb2bcefd;
attempt-1/NATIVE.json25bdc766b64d3b46b6cd9663819f7115c953542a260c169cc23807aebc9b4406;
QUALIFICATION-APIb8fc794cad28e0356f437827e38b3673696603913be81c9b937fb84014cf0d30.
ACTUAL physical/Frame preflight + ONE direct entry/coldexit pair PASS:
161.619s pair/3rootJobsclosed/55SDKmodules/0actualprivate-env-KIS-Task-model-market.
Parent216source+147hostdependency+6nativeproofpins match. Fresh900active1800
elapsed/120cleanup; recorded387.975conservativepartialupper, not BudgetPASS.
Original failed scopes are not regraded. Never rerun consumed R8 qualifier.

Godel's independent 12-ref review found no deterministic contradiction in the
actual pair; shared-host pair/sample closure is not a separate cold-image or
fresh all489-module audit. Darwin proved ActualCensus is RUNNING-ONLY ps-q /
inspect / ps-q. The stopped foreign4a56 all-container MSE-reader denial is NOT
an R8/company-wide Paper hold. Full Admission needs real leg/bank/owner and
Guard writes metadata; do not invent a bank-free full-admission preflight.
Input namespace and receipt metadata absent before migration, no old receipt
rebind. Darwin's installer repair2 Source4354b42e passed34 mock checks. Failed
initial mock wrote outside its test metadata root; preserved, not regraded.
Repair1's historical preflight was not reused. Parent consumed repair2 with
fresh proof c00b5bf6 and final readback f6422fa5. At effect time all original
source/clock/owner/input/account/risk/orderability/unknown guards still apply.

## Custody And Broker Facts

Broker-historyb24/e628 actually ran Nov6UTC23:34:11..17:1initialPOST+3GET/all2xx/
0retry/0orders/offunchanged/25nativePASS/allJobsclosed. Oct21query14history/
14fill-positive ROWS, Oct28query5/5, Nov2empty0/0. Not unique owned orders,
exact F9 fill/current inventory/PnL/release; empty is not historicalabsence.
Parent31pins/emittedE9-F821-F822-F823PASS. Consumed:
A/execution/current-historical-paper-order-availability-20261106-v1/API.json.
Earlier17:44 query0abff/ca318 observed4holdings/noCSCO/USopen0/dayhistory0,
sequential/non-atomic, not owned/full-risk/settlement/PnL/release; also consumed.
F9source-only3a89 lacks immutable brokerID/state leaf; strict mutable joins,
actual relevant-writer admission and before/after stability remain required.

Metadata983/83d6/f6c068 are consumed, no private financial result. Typed4a56
attributionae752/5140 failed imageGET3 and lost completed RAM projections.
Parent fixed per-stage SAFE checkpointing in a NEW named scope:
A/execution/current-4a56-checkpointed-attribution-repair-20261107-v1/API.json.
Source46d027c5d7005563c57f2d4778b2878dd003fe2e5b537fa7bd135e84f1bc90a9,
actuale425fcf84fa4d028e24acd53a827e72d059582f7925b2aea43ff8ac1cef83a1c.
ActualNov7UTC01:51:02,5GET/5checkpoints/12purecases/all5Jobsclosed/0CIM-private-
credential-KIS-Task-profileeffects. No image inspection/retry. Exactunless-stopped,
exitedPid0 ASOF;3localvolumes/no declared options/device,oneunmappedRWbind,
unknownproject/service/source,namednetwork/ports/nonrestrictivesecurity.
Neither owner nor physical bank-write isolation is qualified. No foreign stop,
private reader grant or reservation release. Raw bodies/IDs/values not retained.

The earlier83ffe Boolean-only toy does NOT prove preservation of a complete
CID/StartedAt/FinishedAt/restart tuple: Godel retracted that stronger inference.
Audited Mobyv28 ordinary transitions change those timestamps; installed-engine,
daemon/clock continuity and actual4a56 history remain unbound. No blanket
restart-policy ban, new inactive exemption or financial conclusion follows.

Original H3AMDpublicfailure/Denied/actor_identity/admission.py204/nativeNOT_ENTERED,
Full17exactrootABSENT/producerunknown, CSCOtechnical and HALF/INTC/F9 unresolved
remain. Preserve GOOGLNov9UTC20:55/RAWNov10UTC14:30/HALFNov11UTC14:30/memoryNov20/
H20Dec1 exits and W25Nov10/13UTC21:30 owned observations.

## Research

**Current prospective cohort.** Fixed-half saved MLP/LSTM forecast sealed
Nov9UTC11:43:43.513, before the 14:30 research open, at
A/research/current-fixed-half-nov9-forecast-20261109-v1/actual/SEAL.json
SHA b4478e07d93ebcc8d4e2963a02fc84c5d8281c0da6db8d12478014d97d656c50.
Source32b490fe/forecast194d9382/lock63b74188. One new SELF CPU inference from
exact Data0f 60x19 completed prefix, Source72 OLD60 raw H3 reused, 0 fits /
OLD60 forwards / targets read. All10 Jobs and both containers closed.
Evaluator920d2a02 used original H3 book, matched funded-gross 17-name EW,
25bp each leg and sampled NAV drawdown; 2 invented books/13 negatives and
exact actual forecast parse PASS, no market replay. Single event Nov9 OPEN
to Nov12 OPEN; marks only after Nov13UTC21:45 with exact W25 Source4cbe2eb6
positive closure, all17 OPEN4/CLOSE3 and untouched same-basis evidence.
Claude SUPPORTED_WITH_LIMITS in evaluation lock. No PnL or risk claim yet;
no reforecast, reselection, Paper change or synthetic-to-actual substitution.

Historical numbers below are adaptive/reused DEV / RECENT replay, 25bp each
buy and sell, not independent alpha or broker PnL.

| Closed campaign | Actual result |
| --- | --- |
| WeightedBCE/MSEc947/b3ff |2CUDA/7194updates/384MiB; BCE+.585736%/+.429935%, primaryFAILDEV/allclosed. |
| ThreephaseH3b3a6/ce811 |0fits/forwards/GPU/12books;+.961026%/-.012572%, growth-DDFAILboth/allclosed. |
| M5LSTM/Ridge6108/e6fb |2CPUfits/1350updates; LSTM27epochs/best15/10.462s, Ridge.118s.4books0buys/NONINFORMATIVE. CPU6.040ms beatCUDA9.652ms; no GPU ban/allclosed. |
| ENTRY_POOLvsSELFde8c/6526 |2CPU18epochs/best6/1962updates each. POOL+1.970283%/-.392883%, SELF+2.155522%/+.133578%, OLD60+.993207%/+.288886%. POOLgrowth-DDFAILboth/8books/45changedcohorts/allclosed. |
| FixedhalfSELF+OLD60 11973/aa5c |0fits/modelcalls/GPU/4newbooks. Growth+2.499935%/+.442062%, DD1.523969%/.958901%; growth-turn-effectsPASSboth, frozenDDFAILboth versus eventEW. Post-outcome adaptive, no promotion. |
| TemporalSELF/CROSS b3a6/22fac |2actualCUDA/4033updates. CROSS19epochs/best7/13.036s/386MiB; SELF18/best6/12.331s/384MiB. CROSS-2.527785%/-1.032013%, SELF+1.698625%/-.365269%; CROSSgrowth-DDFAILboth/allclosed. |

ENTRY API253b/de8c/nativeb0ec/result6526/closure32a2:
A/research/current-h3-entry-pool-self-context-development-20261107-v1.
Parent68refs/emittedE9-F821-F822-F823PASS. Fixedhalf API0ce5/11973/native11af/
resultaa5c/closure6352: A/research/current-entry-self-lstm60-fixed-half-development-20261107-v1.
1native8syntheticbooks/2seals/4newbooks/0controlreplays/all3containers27Jobsclosed;
Parent41refs/E9PASS. Temporal API7bba/b3a6/native2d474/result22fac/closurea70d:
A/research/current-h3-temporal-self-cross-attention-development-20261107-v1.
1native6syntheticupdates12syntheticbooks/4forwards/2seals/6newbooks/0oldcalls/
all6containers56Jobs5GPUleasesclosed; Parent60refs/E9PASS. WarmCUDA5.403ms
versusCPU18.383ms. Missing automatic OLD60 digest guard is a residual gap;
actual recorded control bytes matched frozen result, no Source/numeric rerun.
No active optimizer is currently proven. Old8CUDA23932updates stay completed.

PastRV20 allocation71d0/9643 COMPLETE under
A/research/current-fixed-half-past-vol-risk-allocation-development-20261107-v1.
0fits/modelcalls/forwards/GPU,1native8syntheticbooks/4newbooks/0controlreplays,
all3containers27Jobsclosed. DEVgrowth+1.737749%/DD.818544%, RECENT+.053921%/
DD.553671%; same-name/grossEW+2.038814%/.760431% and+.104182%/.503762%.
Parent52refs/emittedE9-F821-F822-F823PASS. Frozen growth-DD utility FAILboth:
lower exposure is not alpha. Old blend's
DD failure unchanged; no numeric rerun/regrade or deterministic-risk change.

Arendt completed source/synthetic fixed-half Paper proposal preparation:
A/research/current-self-lstm60-fixed-half-paper-proposal-preparation-20261107-v1.
API63e09bbb/Source2072dcb8/bundleee98ca93/native465520cd: one native graph,
two saved-checkpoint CPU synthetic forwards,9 negatives,0training/market/GPU,
both containers and20 Jobs closed. Parent64refs/E9 pass; Godel independently
confirmed ENTRY_SELF best6 MLP and exact OLD60==Source72 best10 parity. Metadata
audit ended5s beyond prep deadline; partial active~80.49s, no BudgetPASS.
New qualified future input/point and consumer binding still unknown. Harden
duplicate-key/exact-number parsing in future consumer, not frozen rerun. No
Nov9 model/bank swap or profitability promotion.
Older GRU/TCN/Transformer/Patch/SSL/foundation/HGB/OOF history stays immutable.

## Data, Monitor And Team

M5projection8625/871a/7184 COMPLETE28checks/onebuild/FIT12784-INNER3196-DEV3196,
reused24sessions/17axis. Clock16a9/3d298/11refs/13checks: canonical NY reference
ALREADY applied; blanket hour shift unjustified. Officialdbd045/f9ef/GitHub3a9be
documents reference labels/NMIN, not exact DST/baranchor/finality/arrival.4queries/
4publicGETs/0KIS-payload-transformchanges/allclosed/Parent4pins. Missing intraday
semantics is NOT a company-wide research/daily-Paper authority hold. No new
market acquisition, canonical rebuild or paid data in these packages.

Last qualified monitor observation is legacy Korean127.0.0.1:8787/be48 with
runtimeRO/emergencyRW/operationsRO, not current-cohort deployment. New8788 was
unstarted; no new health probe/public exposure inferred.

Parent owns shared MD/Git. Arendt completed the fixed-half proposal, Godel its
compatibility review, and Darwin the exact installer/reader. Parent completed
actual migration. No active optimizer/agent claimed from those closed packages.
Banach supplied closed source interpretations. Planck,
Ptolemy and Bohr LLMs closed after completed packages. Existing independent Data
duties unchanged. MD/assignment is not an active model/worker.

## Verification

Fresh full suite ACTUALLY completed:
A/verification/current-r4-control-recovery-integration-20261107-v1/RESULT.json,
SHA8984f2a55dde7618ea9113a3d004fa1262b5be3f070861c6d8fc61983fa7594e.
20289PASS/26knownWindowsSKIP/35warnings/427.97s, created8/8 and8workers
[20315items], native/helper0, guarded current-child/lease cleanup/Globalmutex
release/no cleanup warnings. Protected1440+AGENTS unchanged/Ruff/fourCompose
using.env.example PASS. New external code needs own focused/native evidence;
no suite/committee/install result is a fill. No foreground market wait, manual
Task.Run/app follow-up chain or unfinished-goal completion.
