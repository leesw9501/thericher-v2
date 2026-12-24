# Engine Research Stateboard (매매 엔진 연구)

Updated Nov9UTC11:43 / Nov9KST20:43. A=D:/thericher-v2/model-artifacts.
Latest bounded eval prep: Sagan01a1c018-059e-77b1-a1f4-f5908a2d3db0.
Detailed former contracts/curves/debits: Git8b1db436/01f23a13 and immutable APIs.
No completed fit/forward/evaluation is repeated for GPU occupancy.

## Current Work

### Dec29 As-Observed Short Swing

`fixed20-as-observed-swing-20261229-v1` is separate from H3. Rank the frozen
20 routes by Dec29 first-to-last regular-minute return, take the top five
with native route order as the tiebreak, and seal before Dec30 14:25 UTC.
Use Dec30/31 09:30 ET labeled last prices and one Dec30 15:59 drawdown mark.
Compare same-gross 20-name EW and cash at modeled 25 bp per side. These
are raw-price descriptive metrics, not official opens, fills or alpha.
Sampled drawdown includes pre- and post-liquidation NAV, so the exit fee
can itself produce a drawdown from the final gross mark.
All routes and an independent fresh terminal/owner chain must qualify;
do not substitute dates or shrink the axis. No installation or result yet.

A separate one-shot Oct26-29 seen DEV diagnostic used 17 native routes,
two overlapping cohorts, labeled minute closes, same-gross EW and cash,
and 25 bp/side. Net top-five/EW was +81.69/-17.07 bp then -45.35/-63.85 bp.
Both excesses were positive; the second still lost and drew down more.
Mean excess +58.63 bp; no independent performance claim, retuning or Paper
promotion. Zero fits or forwards, 1.375 seconds worker wall, owner absent.
`A/research/oct26-29-rth-m1-top5-nextsession-dev-v1/RESULT.json`,
SHA256 `f7e0572fa8a78515544c37cb329bcd7d8f0b1eb0a0c3ffebbd0f1bbb482a2aff`.
On the same frozen notionals/marks, the two top-five cash break-even fees
are 65.68 and 2.28 bp per side. This is algebra from the closed result,
not another replay, a provider fee estimate or a change to the 25 bp rule.

### 2027-01-05 Fixed-Half Forward Precommit

`h3-fixed-half-forward-20270105-v1` is a distinct one-cohort measurement,
not slot 6, a replacement for the old block or an independent edge claim.
Freeze the following before any market payload for this cohort is opened:

- Jan4 MODP1 input capture 21:30-21:45 UTC: original ordered `NET25_H3_AXIS`
  (19 input names, first 17 decision names), same 60-session H123 transform.
  Data verifies the exchange regular-session open/close basis of MODP1;
  matching dates alone do not establish that basis or provider finality.
- Jan5 forecast starts in [14:12, 14:13) UTC and seals before 14:25 UTC.
  Run one CPU forward each for SELF and OLD60, zero fits, fixed 50:50,
  strict-positive selection, requested 0.5/17 per selected name. Freeze all
  seven model/source/FIT pins exactly as selected by `668f1eca`'s
  `src/thericher_v2/ops/h3_nov30_run.py` and
  `src/thericher_v2/research/nov30_h3_checkpoint_loader.py`; all seven member
  hashes matched on Dec24 without importing their source or fitting.
- Jan5 14:30 UTC regular open to Jan8 14:30 UTC regular open. Separate
  same-basis MODP1 target capture Jan8 21:30-21:45 UTC. Require Jan5-8 OPEN4
  and Jan5-7 CLOSE3 for every frozen decision name. Unavailable or inexact
  marks, unknown basis, crossed source, missing seal or missed window mean
  unmeasured, not no-signal, and no replacement date. Never shrink the axis
  to names with complete outcomes. A valid all-nonpositive vector is no-signal.
- One capture window per role, one forecast and one evaluation after the
  Jan8 target owner's independent closure and not before 21:45 UTC.
  No retry, threshold tuning, rerank, or Paper effect. Compare net growth,
  sampled maximum drawdown, turnover and modeled fees versus 17-name EW at
  identical funded entry gross and cash, charging 25 bp on each side.

Calendar checked against [Nasdaq](https://www.nasdaq.com/market-activity/stock-market-holiday-schedule)
and [NYSE](https://www.nyse.com/trade/hours-calendars), and both pinned local
calendars returned Jan4-8 14:30/21:00 UTC. Both real plan constructors returned
the expected 19 native queries and 60-session input grid without network I/O.
The Jan5 H123 score bridge executed both pinned CPU models once on invented
arrays; the Jan8 native parser, marks projector and paired replay passed with
invented MODP1 pages. The old entry points still reject January dates. No
launcher, owner admission, market capture, seal or evaluation exists for this
cohort yet. Tracked Jan4 capture closes before 21:40 UTC, with READY before
21:45; Jan8 capture closes before 21:45 and publication before 21:50.
The Jan5 seal and Jan8 custody prebind require the same session-basis digest;
independent forecast and target owner closures are checked before replay.
The Jan4 owner needs independent basis/finality evidence before its first
capture. No staged path presently provides it in time. The inert Jan5 host
cross-check cannot supply it; leave the frozen comparison unmeasured. See
HANDOFF.md for the evidence and the separate as-observed alternative.
The matched PG historical revisions changed no adjacent close return by
1 bp or more, but neither that nor close-only minute parity checks H123's
open/high/low, ATR, RSI, market context or final decision support.
The joined path passed with invented data, including the original H123
transform/parser on invented Jan4 pages. Next bind actual protected owners
and exact source/root/process witnesses. KIS's [official API workbook](https://apiportal.koreainvestment.com/files/download/apiCollection/API_COLLECTION)
(`HHDFS76240000`, workbook SHA256
`f0310891f5d681944c3c2a9e9e6f7ba284980c12e791a5aea18bd89f8dd9609a`)
warns that a US same-day open can be corrected the next day and that its free
OHLC can differ from other services. It does not establish 23/5 inclusion or
finality in our windows. Use a distinct predeclared source check against
regular-session marks, not a retuned outcome test or substitute source. A
matching sample alone does not prove universal finality. Keep the old dates
and target custody intact.

Prospective block critical dependency, Nov26: the Dec9 after-close capture
can supply slot 2's target and slot 3's inference-only prefix, but neither
exact Dec9 candidate task is registered. Without it both slots are absent
and at most three can qualify, below the frozen minimum of four. A target-only
capture leaves no slack. Select at most one protected owner before Dec4 14:30
UTC; the dual candidate preserves both slots if qualified. The actual writer
exclusion and Dec4 research forecast seal are still unproved. Keep the first
installed Nov27/Nov30 pair unchanged and the later target embargo intact.

Prior Granite R1 `current-ttm-return-head-independent-20261020-v1/REVIEW.json`
SHA256 `fae75280e776190b65f6475e8b975ad2f685f59953e6d4276670ed323e1dc0ec`
is independent source review, not independent strategy evidence. Its actual
model forwards, fits and market decodes are zero; do not treat the directory
name or later model-only artifact acceptance as a performance pass.

Regime-input triage, Nov26: do not rerun the rejected RV20 sizing rule.
The pinned H.15 snapshot `D:/market_data/us_equities/federal_reserve_h15/snapshot=20261007T204212Z`
manifest SHA256 `6b2c62423470f12c17d22a634d4d5018ed7f6682d5a5875bc08c6ffd9e49e393`
passed the native reader. Its 30-calendar-day lag / 7-day staleness selector
found 243 noninverted, zero inverted, zero unavailable on every New York
calendar date Dec1 2025-Jul31 2026 inclusive, a superset of this seen DEV
decision period. There is no sign contrast to test here; no model/price/target
payload read. Revised history and the lag do not prove historical visibility.
One no-auth, no-retention Cboe VIX availability call for Nov25 before Nov27
open returned `unavailable`, no receipt. The generic status does not locate
the cause. Do not retry this attempt or promote VIX history into the H3 block.

W25 cost interpretation without rerun, Nov26: read only the closed 47-cohort
DEV `A/research/current-w25-paired-open-exit-horizon-dev-20261126-v1/attempt-01/RESULT.json`
SHA256 `47d9ed086e3bb4530591e140ba1b006d0dde7dfe2cbcbfc03d2191d8a4b9595e`.
For fixed marks and quantities, gross mean = archived net mean + fee at
25 bp/side; break-even per side = 25 * gross mean / archived mean fee.
Model/EW break-even is 7.43/8.37 bp at H1, 15.27/13.07 bp at H3.
This is a cost-sensitivity reference for later Paper observations, not a
lower-cost replay, drawdown estimate, criterion change or live fee claim.
An independent role checked the arithmetic; no payload, fit or forward.

HGB/GRU adjacent disagreement DEV: one bounded CPU replay used only the
two released same-key forecasts and the exact common marks. Closed at
14 pairs over 47 cohorts; candidate mean net +1.97 bp versus +0.92 bp
for the single hash null, +1.63 bp for its algebraic expectation, and
+3.68 bp for higher original blend rank. Candidate also had worse sampled
drawdown than higher rank (0.348% vs 0.326%). Fails the frozen falsifier;
do not tune or rerun this rule on these cohorts. Costs are 25 bp per side,
same slot count and funded gross. One read, zero fits/forwards; image
network-none, inputs stable, container absent; 13.023s active incl. prep
debit. This is seen DEV, not a strategy or Paper change. `A/research/hgb-gru-adjacent-disagreement-dev-20261126-v1/RESULT.json`
SHA256 `36b2545694014b49443b7a5e2d9a54aca0e28afe024bd68e886295626ce1a4f3`.

Nov26 parallel research triage: the retained Oct26-29 one-minute DEV slice
has a complete 17-name regular-session grid, but no qualified quote or
publication-time evidence. Reserve it for price-timing sensitivity, not fill
or cost calibration; do not replace the frozen prospective evaluation with
another four-session fit. A later bounded timing comparison should freeze
signals before both entry anchors, hold the exit fixed to isolate entry
timing, and report paired gross differences separately from assumed costs.
Claude Haiku's tools-off design challenge agreed on that claim boundary.
One CPU-only descriptive diagnostic is now closed: 15,980 overlapping
matched anchors, no signals, the same exit at original entry +30 minutes,
and early versus +5 minute entry. Late minus early gross return averaged
+0.26 bp; p05/median/p95 were -14.74/0.00/+15.91 bp, and p90 absolute
change was 15.37 bp. No fit or protected input was opened. This neither
supports a delay rule nor calibrates fees or fills; prioritize eventual
exact Paper quote/fill attribution over fitting on this four-session slice.
`A/research/current-intraday-paired-entry-delay-dev-20261126-v1/RESULT.json`
SHA256 `119cadadf58ca5928864f03f6d150f1a18f71951489f4abcfbdb5afae3190a4a`.
A distinct H3 earnings hurdle is deferred: no qualified timestamped issuer
schedule vintage is bound to the decision clock. If that input becomes ready,
freeze the original ranks and use same-funded-gross raw and equal-weight
controls with no refill; reject on insufficient event exposures, no net
improvement against either control, or worse drawdown versus raw. Do not
use final earnings calendars as point-in-time data or reopen seen DEV scores.

Dec4 fixed-half synthetic handoff: a real Windows Job ran an inert child;
the score-only reader accepted 17 invented rows using the supervisor's
returned independent receipt digest and rejected a changed seal or receipt.
`A/research/h3-dec4-fixed-half-job-reader-synthetic-20261126-v1/test_job_reader.py`
SHA256 `6e28919a53403bb8936021b9ae610d307a700a3106a565e2ee821434af8e50ef`.
No holdout or market input opened. Protected host isolation remains separate;
Nov30 is still the first unconsumed opportunity.
The alternate Dec4 CPU Docker route exercised the frozen native core on
17 invented rows and tensors: one SELF and one OLD60 forward, zero fits,
the native 50:50 seal passed. Network-none, source/input RO and only the
invented output writable; zero exit in 4.68 s and container removed.
`A/research/h3-dec4-fixed-half-forecast-20261204-v1-docker-invented-v1/HOST-EVIDENCE.json`
SHA256 `db33f9decb7cb0c751e9a4bb61645c728b67adb366594020ff19f69411d25871`.
Claude host-bridge verdict is preparation-only at the same root's
`CLAUDE-HOST-BRIDGE-VERDICT.json`. The guest cannot verify a Windows owner's
closure. Bind independently verified Dec3 source/closure and the same input
bytes to one pinned container exit and native seal outside the guest. Do
not conflate host consistency with OS origin or real forecast quality.
A companion 9.02 s invented host run joined a real inert Windows Job's
PID/birth through the original Dec3 closure verifier to exact mounted inputs.
It rejected a wrong receipt digest, rechecked source/input hashes and
independently matched returned seal bytes after exact zero exit and removal.
`A/research/h3-dec4-fixed-half-docker-host-bridge-invented-20261126-v1/once/HOST-EVIDENCE.json`
SHA256 `755b955f90989224c58d31d872fb28b05b87ae2e64ec07e84dd378cf7dfbafe2`.
This advances the source/clock-bound production adapter, not activation or
actual Dec3 data/model/holdout access.
The source-bound Dec4 preparation adapter now verifies both original
manifests and seven model-member pins without reading any payload. Five
refusal tests passed, including no attestor/file access outside the
14:12-14:13 UTC start window. The adapter creates a mount plan only.
`A/research/h3-dec4-fixed-half-production-prep-20261126-v1/candidate.py`
SHA256 `2623953753e28f55a0e70e2743be5046c918feedab858501760b581e48726656`.
Next map the original Windows receipt paths to exact guest RO members
without rewriting them; bind the finite host and 14:25 UTC hard stop before
any launch. No actual forecast or schedule change.
A native Docker fixture mapped nine exact invented Windows paths to pinned
Linux files without rewriting the original receipts. The original verifier,
native array parser and native seal consumer passed; five crossed paths or
digests were refused. Host rechecked input bytes and seal after zero exit
and removal. `A/research/h3-dec4-fixed-half-linux-mount-adapter-invented-20261126-v1/HOST-EVIDENCE.json`
SHA256 `128c8ab0f878b8baccd40bdb319bdfe6199e41d957f931c7c6cef2f9c72ed135`.
Use this in one bounded host launcher candidate; the program still needs
the production owner/reap/retention integration. No actual payloads read.
One bounded D-only integrated launcher then passed a real invented Windows
Job and Docker lifecycle in 10.50 s with zero exits, empty Job, removed
container and independently matched seal. `A/research/h3-dec4-fixed-half-bounded-launcher-candidate-20261126-v1/invented-once-r2/RESULT.json`
SHA256 `20bdc17838ded42743842f3aa93115f974d7ac6d2be6768a9be1baec2ac1c4ff`.
In the same root, `Test-Dec4ResearchDraft.ps1` SHA256
`8a179d205c690ce5a8d75f6e166fdaec4e191e2d7e23509004ed625e1fb48501`
proved an unregistered native COM draft round trip, absent exact research
task, direct quiet Python, 14:12-14:13 UTC start and no overlap with the
14:31 R6 start if the worker enforces its independently bounded 14:25 UTC
stop. No Task was created. The final protected profile must bind the real
entrypoint's argv, ACL and dynamic PID/birth/instance; a draft or stop cap
is not verified runtime ownership or cleanup. Dec3 payload and proof remain
due-time inputs, not prerequisites for drafting an absent future task.
The production-worker candidate now returns the exact Linux Docker spec
under one exclusive host claim. It stages only a seal; the protected host
must dispatch, inspect, reap and retain it. Three dummy tests and actual
pre-window refusal passed. `A/research/h3-dec4-fixed-half-production-worker-20261126-v1/worker.py`
SHA256 `2bc34b167c629e973ad02b979110a67e6746f2e45d0fdeffa58439b270186dd8`.
The same root's `check_host_no_site.py` SHA256
`a6d992e9b4efe64019b134dd8de617ca3bd89033a93eef9832603595af1ee37c`
reproduced a real `numpy` import failure with the direct registered base
CPython `-I -S -B`. Explicit ordinary venv site resolved imports of the
frozen code and seven metadata pins; the observed NumPy, pandas and
calendar versions matched the lock. Pin dependencies and protect actual
bytes before enabling; name/version/origin and source are not byte custody.
No payload reads, Docker dispatch or task changes in this check.
Reused the existing D: Dec9 SDK copy without another snapshot. Actual direct
`-I -S -B` code-only import passed in 1.185 s; 3,405 exact single-link
file hashes matched the pinned copy before and after (0.331/0.248 s).
`A/research/h3-dec4-fixed-half-production-worker-20261126-v1/check_shared_sdk.py`
SHA256 `874ecbe44e54fc81063f53248cb8be9395fd60dcb47d02b06a61b576e22aa97d`.
Component evidence only: bind the exact protected runtime and actual native
maps/ownership separately. No Data/model bytes, no Task install or launch.
Native Windows observation then matched disk pins for all 56 mapped SDK
members but withheld the origin sample: two Program Files images were
present at baseline, and one Defender ProgramData image appeared after
import. `A/research/h3-dec4-fixed-half-production-worker-20261126-v1/check_sdk_native_maps.py`
SHA256 `c80dbc07c9619d151498bdf6cb6b19711efab7444fc0c1e6896ec20e63b99d6b`.
This is categorical pathname/disk evidence, not section backing, unsafe
software or an operational exclusion decision. Do not disable security or
retry until it happens to be absent. Prefer a metadata-only host and the
already isolated Linux numeric path if the actual host trust scope cannot
be qualified without extra runtime dependencies.
The stdlib-only Windows metadata host now connects five invented metadata
members to sixteen exact RO commitments without importing the Windows
numeric SDK. Direct base `-I -S -B` passed and refused a crossed owner,
without rewriting the original receipt.
`A/research/h3-dec4-fixed-half-metadata-host-20261126-v1/invented-once/RESULT.json`
SHA256 `c23f3cc236be05af52cdd6276e33c02f746fb294c11554138586e49e160da9d2`.
Integrate with the bounded host and original Linux worker; the proof is not
native origin qualification, a real input or an installed owner.
The integrated stdlib host/worker includes verified one-time D: publication.
`A/research/h3-dec4-fixed-half-integrated-metadata-candidate-20261126-v1/invented-once/RESULT.json`
SHA256 `a04fa20e654f8d914fb82e63d06a1cba8a2e9beb4f475d8272f3ecb53c09cdf7`.
Its sibling `check_no_site_origin.py` SHA256
`5c0691affd110ed950f1f1b442d891abccc651d05a183e6b4142dddbe3f30120`
passed on the direct interpreter with a scrubbed environment, before window:
no numeric imports and no new extra-origin maps, two prior Program Files
maps remained. This does not positively qualify those modules. Bind the
exact protected bootstrap/profile and scoped origin, not a new data read.
The two observed baseline Program Files images had valid non-Microsoft
Authenticode signatures on stable held disk bytes. No paths or subjects
were printed. `Verify-BaselineModuleSignatures.ps1` under the integrated root,
SHA256 `1eae5fccb636760c527f7c68cf123734b2a63e69a2b2958f5c7e349c36ef5fdf`.
Disk signatures do not prove the backing of mapped sections or grant
runtime trust; no security settings or schedule changed.
The native `GetMappedFileNameW` device paths matched both Program Files
loader paths in two stable samples of the scrubbed direct interpreter.
`read_baseline_section_names.py` under the integrated root SHA256
`f7f0f2fb3458648a897012ad061518c9eaadefd36a354d08d38199969ca643b2`.
This corroborates section path names, not section file identity, mapped
bytes or production qualification. Do not repeat known probes for an
apparently clean sample; use this boundary when pinning the exact host.
Both exact baseline files self-describe Fasoo as their company in local
version metadata. `Read-BaselineModuleProduct.ps1` SHA256
`29c65e9a917c12c89fcec9850e0d13d3f77a8d0fc4f6fb74b382e150d482624f`
and `CLAUDE-LOCAL-ORIGIN-VERDICT.json` are in the integrated root. This
identifies a local source clue, not runtime trust. Prefer an existing
qualified route if available; hold only this research slot otherwise.
No security setting changes or repeated pathname tests.
The exact direct bootstrap and Scheduler profile intent survived a native
in-memory round trip; direct `pythonw -I -S -B` refused pre-window with
exit 20. `A/research/h3-dec4-fixed-half-protected-bootstrap-20261126-v1/PROFILE-INTENT.json`
SHA256 `8e6b904117de68aa2e0c6848c56e43a6fc79dc15cd82e2a1110a6b044be3282d`.
No registration, protected release grant or production runtime proof.
The bootstrap refuses operational use while the host origin is unqualified.

Distinct turnover mechanism, Nov26: `A/research/current-rank-tier-weight-assignment-development-20261126-v1`
contains a pure adapter and frozen development proposal. Same weight
multiset/gross in every rank tier for stable-order versus prior-close
holdings-aligned assignment. Eleven invented tests passed, including
exhaustive assignment comparison for 243 holdings patterns. This proves
prior-close turnover optimality only, not realized cost or PnL. Existing
registry reserves one DEV readout, two books, 25 bp per side, zero fits or
retries. Native synthetic v1 now passes 4 end-to-end checks using the
original W25 archive/frame parsers, fee rebalance, and tape summary with
invented books. Prior-close assignment survives an entry-open gap and the
25 bp routine keeps pre-fee dollar targets, including terminal liquidation.
See `native-synthetic-v1/HOST-EVIDENCE.json` SHA256
`489ab08a0300758c628498c46421010789ed2942d64adecacdbe51430d6a53dd`.
The once-only DEV worker is now closed. Candidate versus stable: both-sided
turnover 3.8251x vs 4.5511x; after-cost net growth 2.3916% vs 2.4257%;
drawdown 2.9088% vs 2.8338%. Failed the frozen criterion: no promotion.
One readout, two books, 47 cohorts, zero fits/forwards/retries and no
RECENT or holdout access. Both books ended flat; container removed.
See `dev-once-v1/attempt-01/RESULT.json` SHA256
`8029f18f545b41092887bac7688058d7db8d8a5c0b30b06371992159cba78e42`
and the exact host/registry receipts there. Reused development outcomes
are not independent evidence or Paper results; do not rerun this candidate.
On the same sealed result, modeled fees were lower by 18.37 bp of initial
NAV, net growth was lower by 3.40 bp, and drawdown was worse by 7.50 bp.
Adding fees back to the executed books does not make a fee-free replay:
each book sizes from its own evolving NAV. Do not retune these rank tiers
or infer gross alpha. Keep the untouched paired block ahead of another
turnover variant on this reused sample.
New bounded DEV-only horizon diagnostic is assigned: same frozen scores and
funded gross, one versus three sessions, each against its aligned EW and
25 bp each side. No repeated turnover experiment, fit, forward or holdout.
The prior producer manifest at `M/us_equities/research_inputs/current-net25-masked-chronological-gate-development-20261105-v1-dev/PUBLIC-ASSET.json`
(SHA256 `a3c111c709ec2cf3038c738a2da3efe96c91f88c4aad8931e1ad27377c842e7b`)
lists the exact retained COMMON hash and only the DEV role. Earlier build
copied it unchanged to the scoped readout. This establishes input scope,
not a new numerical result or performance claim.
The horizon diagnostic is now closed on 47 paired DEV cohorts (188 cohort
books, one attempt, zero fits/forwards/retries). Mean cost-adjusted growth:
model/EW one session -8.79/-8.32 bp; three sessions -4.87/-5.97 bp. Moving
to one session reduced the model-minus-EW edge by 1.57 bp. Mean model/EW
sampled cohort drawdown: 0.2165/0.1819% at one and 0.3745/0.3180% at three.
Shorter is less exposed for both; model DD was worse at each aligned
horizon. Both model net means were negative. No compounded NAV, no model
promotion or change to frozen Paper/research allocation.
`A/research/current-w25-paired-open-exit-horizon-dev-20261126-v1/attempt-01/RESULT.json`
SHA256 `47d9ed086e3bb4530591e140ba1b006d0dde7dfe2cbcbfc03d2191d8a4b9595e`.
Same attempt's registry SHA256
`9facdd5bc190cceece9bb32a068a10b41128a0c30260291532a1dedec4a2b089`
matches the result, reports sealed holdout and in-cap closure. Worker exit
zero and container removed. Parent's Claude result challenge is in the
campaign root's `CLAUDE-RESULT-VERDICT.json`; do not retune these 47 dates.

Fixed-half next unconsumed slot is Nov30 open to Dec3 open. Metadata-only
`A/research/h3-nov30-first-slot-owner-ready-metadata-20261126-v1/owner_projection.py`
SHA256 `5ca3bab9bbaf8a8e70370242b8a3223f705b026aeb9240025154cb883b2f31e3`
joins exact Nov27 owner/READY to Nov30 forecast closure, and only projects
its seal commitment. Seven invented tests and Ruff passed. Neither owned
closure exists yet; no real join, payload/target read, or readiness claim.
Target embargo remains Dec28 21:00 UTC plus independent custody.
The installed source-v2 calendar/producer check matched the exact Nov27
source member and 18:00 UTC early close, then exercised the frozen caller's
early refusal before any input/checkpoint access. The associated Nov27
18:30 and Nov30 14:12 UTC tasks were both Ready with no prior run in the
read-only Scheduler check. No actual input or forecast was read.
`A/research/h3-nov30-first-slot-owner-ready-metadata-20261126-v1/check_installed_prefix.py`
SHA256 `e038888bf84d8b48224303b035681a08d818d61f25ea39f82be7e0c21532db86`.

The fixed-half block-end join requires all five frozen slots in order.
Missing measurements stay explicit, separate from verified no-signal dates.
The time-bound caller denies target reads before Dec28 21:00 UTC and requires
all five bindings to be independently attested. Actual immutable one-shot
ownership and per-slot input runners remain pending. No fit was repeated.
The D-only `read_block_once.py` candidate now prechecks the exact five slot
owner-evidence digests before the caller takes its exclusive evaluation claim.
An early/unresolved slot does not consume it; changed receipt bytes under the
same status after claim withhold rather than retry. Four invented tests and
47 existing block readout/evaluator tests passed. Artifact under
`A/research/h3-dec4-fixed-half-production-prep-20261126-v1`, SHA256
`3f2642de451dd23387ccc98130d41994a652e4a4ff094e39e18de6adbc315c3c`.
The named block host must bind independent real evidence and a durable
create-only claim. The Dec28 21:00 UTC timestamp is only the earliest clock
boundary; the final target writer may not yet have closed then. No actual
outcomes, claim or process launched.
The matching D-only `block_once_claim.py`, SHA256
`bec62048fe762d2a7bc76bd270d73eb68132901624fe562d7c77855470d03cce`,
durably retains the exact five source and evidence digests in one exclusive
create. Invented concurrent callers produced one winner; partial existing
claim stayed consumed; wrong slot order and expired clock wrote nothing.
Seven tests across the two candidate modules passed. No actual claim yet:
bind independent protected control, named host identity and real slot
evidence. A persisted record is not its own authority or a score.
The descriptive aggregate `block_projection.py` under the same prep root,
SHA256 `52fdd23cd1ebaa8edffd1bfaa1a4ef9011e1d4f2d6df6ba94e78776302ba68d2`,
retains exact paired net differences, modeled fees, turnover and worst
single-cohort drawdown for model, same-funded-gross EW and cash. It does
not join unrelated dates into a NAV path or return zero for fewer than
four admitted dates. Two invented native result tests passed; integrate
only with the actual post-block host, not as a second readout.
The shipped calendar and original 19-query MODP1 constructor agree on six
capture dates for the five fixed cohorts: Nov27 input only; Dec3, Dec9,
Dec15 and Dec21 each have a prior target and next prefix; Dec28 target only.
`A/research/h3-dec4-fixed-half-production-prep-20261126-v1/capture_axis.py`
SHA256 `3784c6b78f1d76f3706dbe4f0cea72a1bc71fd959c16039fa8f76db9f7d7cff1`.
These are candidate same-date consumers, not installed owners or permission
to read sealed targets. Existing Dec9 is target-only; do not retag or rerun
it. Qualify one future producer with separate target and prefix outputs
only where the source/owner contract permits, as with the Dec3 pattern.
Native invented boundary checks rejected a post-cutoff bar before feature
calculation and a parser-added target before publishing READY.
`A/research/h3-dec4-fixed-half-production-prep-20261126-v1/test_prefix_target_boundary.py`
SHA256 `667a52b7a6c26c14a97e7f0ab699ebcbb9a671cba242ce1216b3eba59a6e9b33`.
Claude's conditional verdict in the same root's
`CLAUDE-PREFIX-TARGET-VERDICT.json`: prior bars legitimately precede the next
decision, but prior target receipts/metrics must not choose or change later
inputs, checkpoints or policy. This proof covers the native parser/publisher
boundary, not real operational isolation or absence of adaptive reuse.
The Data native fixture confirms that some earlier relative open marks can
be reconstructed from the next prefix. Give overlapping prefix bytes only
to the exact frozen inference process before block end, not development
readers; file separation alone is not a no-adaptation claim. The five-date
comparison remains descriptive: even four out of four positive paired signs
has one-sided probability 1/16 under independent fair signs, an assumption
not proved for these dates. Do not add a retrospective significance gate or
promote from this block alone.

Dec4 LSTM-only proposal: the tracked point owner checks exact Dec3 source,
attempt, owner closure, READY and H123 links and the unchanged Source72
checkpoint. The same quiet credential-free owner is now installed on
supervised source-v3 for Dec3 UTC21:47, unchanged eight-minute limit/ACL,
no current instance and no actual point. Its
completion is conditional on the exact synchronous Data exit and bound
input bytes. No new fit or forward. This is separate from the fixed-half study.

Nov30 preparation: an invented Nov27 panel passed the exact pinned feature
kernel, H123 parser and byte-verified READY reader. Both original model
classes (SELF/OLD60) loaded invented safetensors strictly and each completed
one CPU forward, yielding one finite 17-name blend. The tracked Nov30 seal
recorded both callbacks once and passed exact independent readback. No
targets, prospective scores or fit used. The concrete checkpoint loader
verified the seven original source/checkpoint/FIT members without loading
the model for inference. The dated executable now binds actual Data owner
closure and the checkpoint loader; a future inert Scheduler fixture passed.
The actual owner is installed and Ready for Nov30 UTC14:12, no instance or
attempt. Exact source in HANDOFF. The post-expiry target custody and block-end
outcome read remain separate.

First-slot block-end reader: invented Dec3 native pages and independent
Nov30/Dec3 closure pins produced typed marks only. Block-end time, original
capture identity and every native page are checked; no actual targets,
forecasts, books or scores were opened by this path. Bind the readout host
and remaining block slots without replacing missed observations.

The separate tracked Dec4 50:50 seal can reuse the
already bound Dec3 H123 feature handoff. Read it without opening or claiming
the Paper POINT root. Predeclare Dec4 14:12 UTC start, before 14:13 launch
and before 14:25 seal, with one forward for each frozen model and exact
20261204 keys. This is not installed or a new fit; Dec9 capture would
separately pin the Dec4 cohort targets and produce Dec10 features.
The sidecar passed an invented exact two-model CPU seal. In qualification
we found the installed Nov30 frozen SELF loader rejects the actual
training bundle. The shared fix reads only its exact model tensors; both
original Nov30 callbacks passed on invented rows from frozen source-v2.
The same Nov30 task is now Ready on source-v2, with unchanged clocks and
ACL and no run. Use the separate corrected first-slot reader at block-end;
the embedded producer-side reader is still old. No new fit, actual
forecast, target or GPU.

The Dec4 fixed-half reader now joins the exact independent successful
owner completion, Dec3 read-only closure and immutable attempt/seal,
and re-computes the 50:50 vector. It returns score inputs only at block
end; the separate target and marks admission is unchanged. No actual
seal was opened or evaluation run.
The separate CPU launcher now verifies both source trees and exact
synchronous Dec3 writer absence before the existing core. Bind the
protected host, process-tree deadline and independent exit/seal output;
the separately protected code-only release now verifies all 561 members
and original Dec3 source. No forecast task or call yet.
Its separate Job bridge joined the exact synthetic child PID/birth,
zero exit and empty Job before returning a receipt digest. No seal was
opened. Bind the protected direct host/runtime and independent digest next.

The Dec4 fixed-half slot now feeds the existing exact same-gross risky
and cash comparisons and native block reducer on invented inputs. The
adapter requires the original interval/session axis and ordered symbols;
it has no cost override (25 bp per leg). No outcome or PnL claim.

The H3 block reducer treats unadmitted dates as missing and a real zero-signal
cohort as admitted. At least four admitted dates are required for the paired
descriptive result, not performance promotion. No target or fit was opened.

The exact H3 paired replay now consumes the existing invented mark projection
for all five frozen intervals. Models/EW match funded entry gross, not their
exit notional or fees; no-signal and incomplete data remain distinct. That
kernel is ready for block-end admission/readout, not evidence of performance.

Dec4 candidate: one invented CPU forward with the selected Source72 FIT
affines, model class and checkpoint passed the new bound shadow point reader.
Exact legacy 18-row proposal encoding matched. No real input or forward, no
refit and no change to the frozen five-cohort study. Pair requires fresh owned
capture and the new point consumer; do not retag Nov9.

The H123 input reader now checks the current owned capture-state, READY and
both input digests before validating the same buffers in memory. The original
Source72 functions passed an invented host smoke. Separate five-date target
projection now emits the ordered OPEN4/CLOSE3 only; no target opened, scored,
model loaded or real point produced.

Nov25: tracked `h3_h123_input` writes exact ordered 17-name input from the
60x19 MODP1 panel, enforcing the next session before open and requiring parser
readback. Invented full-axis host smoke passed with Source72's exact feature
and H123 parser. No feature or checkpoint change, training, or forward pass.
Consumer: the new clock-bound publisher, still to be wired and source-bound.

Nov23: Nov9 cohort closed unmeasured (sole locked target not admitted). No
reforecast or zero-return imputation. Next fixed five candidate intervals in
RUNBOOK; the new tracked session selector has no provider or outcome access.
The Nov9 seal and test history below are retained, not pending work.
Nov26: invented Dec4/Dec9 normalized-page to marks/slot/block smoke passed.
This exercises the data-plane contract, not actual capture provenance or the
timed target reader. Follow-on: the tracked Dec9 reader joins a pre-open
prebind to exact native capture pages and an independently supplied Data
closure, then feeds the frozen Dec4 comparator. Its early/late-mutation
checks are synthetic. The paired Dec9 writer now seals metadata around one
native capture without opening the page contents; its returned digest is not
OS process closure. The target-only entry now exercises its real capture
API with invented input and deferred config. Its no-site activation now
joins fixed prebind, native action/ACL/owner identity and a one-attempt
deferred Paper config. The CLI remains disabled: supply the actual Windows
provider, protected pin store and block-end owner. A concrete read-only
Scheduler probe now verifies exact action, ACL, instance and current PID;
native process image/argv/birth and independent reader closure still need
binding. No market target opened or fit run.

First actual pre-open fixed-half cohort sealed Nov9UTC11:43:43.513:
A/research/current-fixed-half-nov9-forecast-20261109-v1/actual/SEAL.json
b4478e07, Source32b490fe, forecast194d9382, scoring lock63b74188. Same exact
Data0f/RAW60x12+IND8/FITstats, new SELF best6 CPU inference once, reuse exact
Source72 OLD60 raw H3, zero fitting/repeated LSTM/target reads. Native input
and parser PASS (4 negatives), actual forecast parsed by independent eval
consumer for all17; 10 Jobs and 2 containers closed.

Frozen comparison A/research/current-fixed-half-forward-evaluation-20261109-v1
Source920d2a02, contractca253d74: Nov9 OPEN to Nov12 OPEN, positive 0.5/17
per selected slot, matched funded-gross 17-name EW, 25bp each leg, cash
reference. Original H3 replay; two invented books/13 rejects, no actual
evaluation. Must qualify exact Nov13 W25 source4cbe target-only OPEN4/CLOSE3
same basis after Nov13UTC21:45. No peek/retune/forecasts/reruns, no claim of
out-of-sample gain/DD until actual marks and one locked evaluation.
One-shot caller3611e635 under
A/research/current-fixed-half-nov9-one-shot-readout-preparation-20261109-v1
has exact mount/caller notes and proof checks: no early target read, original
replay pins, exclusive synced attempt, aggregate result only. No new books
in caller preparation. Retain same state directory and no retry.

All new fitting is CLOSED; no active optimizer is evidenced. Temporary Bohr
LLM closed after successful CUDA execution, not a CUDA availability restriction.
Completed provisional Paper proposal:
A/research/current-self-lstm60-fixed-half-paper-proposal-preparation-20261107-v1.
API63e0/Source2072/native4655/bundleee98: one actual native graph, two saved
checkpoint CPU synthetic forwards, nine negatives, zero training/market/GPU.
Both containers and all20 Jobs closed. Parent64refs/E9 pass. Godel confirmed
SELF is best6 MLP, and exact OLD60 is Source72 best10 LSTM60+IND8. Real input
producer/parser, frozen feature kernel, safe weights and H3 DTO roundtrip passed.
Final audit5s late; partial active~80.49s, no BudgetPASS or rerun.

The new Nov9 analytical forecast above is separate from this earlier
synthetic-only bundle and the Paper model. No Nov9 Paper point/model swap or
new bank. Blend's frozen DDfailure and adaptive selection remain historical.

## Latest Closed Studies

All figures adaptive reused/current-listed after-cost DEV / RECENT replay,
25bp EACH buy and sell. No independent alpha, qualified selection or broker PnL.

| Study under A/research | Actual result |
| --- | --- |
| current-m5-indicator-lstm-ridge-development-20261107-v1/qualified-run |API34c4/Source6108/native85ef/result e6fb/closuree17c.2CPUfits: LSTM27epochs/best15/1350updates/10.462s, Ridge.118s.4books0buys/NONINFORMATIVE/allclosed. Native CPU6.040ms beatCUDA9.652ms, no GPU ban. Parent59refs/E9PASS. |
| current-h3-entry-pool-self-context-development-20261107-v1 |API253b/Source de8c/nativeb0ec/result6526/closure32a2.2CPU18epochs/best6/1962updates each, same50849params/seed2026110701. POOL+1.970283%/-.392883%, SELF+2.155522%/+.133578%, OLD60+.993207%/+.288886%. POOLgrowth-DDFAILboth/8books/45changedcohorts/all6containers52Jobsclosed. Parent68refs/E9PASS. |
| current-entry-self-lstm60-fixed-half-development-20261107-v1 |API0ce5/Source11973/native11af/resultaa5c/closure6352.0fits/modelcalls/GPU;1native8syntheticbooks/2seals/4newbooks/0controlreplays/all3containers27Jobsclosed. Growth+2.499935%/+.442062%, DD1.523969%/.958901%; growth-turn-effectsPASSboth, frozenDDFAILboth. Parent41refs/E9PASS. |
| current-h3-temporal-self-cross-attention-development-20261107-v1 |API7bba/Sourceb3a6/native2d474/result22fac/closurea70d.2CUDA matched11457params: CROSS19/best7/2071updates/13.036s/386MiB; SELF18/best6/1962/12.331s/384MiB. CROSS-2.527785%/-1.032013%, SELF+1.698625%/-.365269%; CROSSgrowth-DDFAILboth.1native6steps12syntheticbooks/4forwards2seals6newbooks/0oldcalls/all6containers56Jobs5leasesclosed. Parent60refs/E9PASS. |
| current-fixed-half-past-vol-risk-allocation-development-20261107-v1 |API7fc9/Source71d0/result9643/closureaf045.0fits/modelcalls/GPU;1native8syntheticbooks/2seals4newbooks/0controlreplays/all3containers27Jobsclosed. Riskgrowth/DD+1.737749%/.818544% and+.053921%/.553671%; same-name/grossEW+2.038814%/.760431% and+.104182%/.503762%. UtilityFAILboth; DD/turnPASSboth. Lower exposure is not alpha. |

Risk campaign was a NEW frozen growth-DD objective, not retrospective rescue
of blend's DDcriterion. Actual funded-gross matching passed; EW had higher
growth AND lower DD both periods. No further RVgrid/weight/cost/threshold rescue.
Temporal study's missing automatic OLD60 digest guard remains a residual
implementation gap. Recorded actual control bytes matched frozen original;
no Source rewrite/numerical rerun. All partial time ledgers remain NOTBudgetPASS.

## Durable Interpretation

- ENTRY POOL/self and temporal attention are fresh H3 entry studies, not old
  729-coordinate AGE2 held-D checkpoints. Raw728 and target/scaler DTOs cannot
  be interchanged with held state/logits/probabilities or fake H1/H2 heads.
- Learned cross-stock context has not improved this entry contract in current
  screens. Do not mechanically queue larger attention models on the same seen
  outcomes. Fixed self/LSTM fusion improved growth but failed its risk test;
  explicit Paper learning remains authorized independently of a research pass.
- Same-date input-known groups precede labels; no futuretargetmask in inference.
  Learned fusion requires chronological OOF. Reused DEV+RECENT selection is
  adaptive, not untouched replication. Purge overlapping target intervals.
- New trainable campaigns use finite seed/window/timeframe axes, maximumepochs/
  time, INNER earlystop/LR/bestrestore/curves; final evaluation never selects
  checkpoints. Budget wall/elapsed/attempt counts and failures stay unregraded.
- Use measured useful backend. Latest resident temporal shape CUDA5.403ms
  versusCPU18.383ms supports CUDA there; small MLP/M5 timing supports CPU there.
  Co-tenancy and short timing are not isolated full-training guarantees.

## Historical Research And Execution Boundary

WeightedBCE/MSEc947/b3ff2CUDA7194updates primaryFAILDEV; threephaseb3a6/ce811
0fits/12books growth-DDFAILboth. Prior capacity0a805/a161NONINFORMATIVE/mean2FAIL;
crossasset2c45/bd5d adaptivePASSboth/capacityconfound; AGE2D/ratio0ad2/1c01
growthFAILboth/10literalbooks>4cap retained. No completed result regrade/refund.
GRU/TCN/Transformer/Patch/SSL/TimesFM/Chronos/HGB/OOF/linear/indicator/rule
studies remain in Git/immutable APIs, not an untried model-name checklist.
Public foundation pretraining ambiguity constrains comparisons/consumers.

Existing Source72 savedbest10 publisher actually emitted17known/4positiveH3,
POINT4a602d3b validNov9UTC14:25..<14:35. Same entry/exit tasks migrated to R8
on Nov7UTC02:58:40, unchanged model/input/clocks. Installation is not a fill.
Research never changes ONEB/10/F9UNKNOWN-HELD/private journals/nativebroker risk.
Repo fresh authority8984:20289PASS26knownSKIP/8of8[20315]/427.97s/guardedcleanup;
reuse only exact1440protected+AGENTS. External code needs its own native proof.
