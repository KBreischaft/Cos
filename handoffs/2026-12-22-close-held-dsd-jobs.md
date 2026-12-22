# Handoff: close two held DSD jobs (run on the GT PC)

Close two held jobs on the Jobs tab of the DSD Jobs Google Sheet. Kyle asked for this from a cloud session that cannot reach the sheet. Run everything yourself; do not ask Kyle to run commands.

## Targets
- **102 Nonexistent Direct Lane**: TEST job (fake property, client "Pat Tester"). Job ID is probably `J1a29e7868fa54258`, built 2026-12-22. Do NOT touch **101** Nonexistent Direct Lane unless it is also held and clearly the same request.
- **4571 N Arroyo Vacio**: REAL staging extension, client-facing. Its files from 2026-12-22 are in Dropbox under `Desert Sky Design/Properties/Staging/Arroyo Vacio` and `Document System/data/contracts/one-off`. Read only; do not change them.

## Code locations
- Cloud router (adds rows): `~/.claude/skills/dsd-contract/cloud/Router.js`
- Laptop worker (builds rows): `~/.claude/tools/dsd-worker/worker.py`
- Sheet helpers: `~/.claude/tools/dsd-store/dsd_store.py`

## Steps
1. Read the Jobs tab with the existing `dsd_store.py` helpers. Do not write a new sheet client. List every row whose address matches either property with Job ID, Kind, Status and the last note. Take a full snapshot of the Jobs tab (all rows, all columns) to a scratch file for the diff in step 5.
2. Read `worker.py` and `Router.js` and list every status value they use. Find the value the worker uses for held, and a closed or finished value (for example `done` or `cancelled`) that neither the worker nor the router will ever pick up again. Prefer a cancel-type value over `done`, since these jobs were never finished. If no clean closed value exists, STOP and report the values that exist. Do not invent one.
3. For each matching row whose Status is the held value only: set Status to the chosen closed value and add the note `Closed by Kyle request 2026-12-22` (use the helper's note or append-note function; do not overwrite earlier notes if the helper appends).
4. Do NOT touch the Contracts tab, SignWell, QuickBooks, or any email. Do NOT delete rows. Do NOT change code.
5. Read the whole Jobs tab back and diff it against the snapshot. Confirm that only the targeted rows changed and only in Status and note. Then wait one worker cycle (3 minutes) and confirm neither job was picked up again: check `worker-heartbeat.json` (timestamp advanced, no claim of these job IDs) and the newest files in the worker logs folder (no mention of either job ID after the change time). Re-read both rows to confirm Status still holds.
6. Report in 3 to 5 terse lines: each job ID, its old status, its new status, and the verification result. Never use em dashes.
