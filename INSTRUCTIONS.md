# Nightmare Dash (v3)

Run, jump, eat fruit to keep energy up, stomp enemies, and rescue your friend at 2500 m.
Env variable: `ENERGY_DRAIN` (0.5–3.0, default 1.0). Higher means energy drains faster.

## Your tasks (Cloud/DevOps part)
1. Copy these files over your `pogo-panda` repo (keep `.git` and `.github`).
2. Run `python3 -m ruff check . && python3 -m pytest -q`.
   **The tests fail on purpose.** Read the errors and fix `tests/test_app.py` yourself.
3. Docker: build, run with `-e ENERGY_DRAIN=2`, play.
4. Create a branch `v3-jungle-dash`, push it, open a Pull Request.
5. Watch CI on the PR. Merge only when it's green ✅.
6. Bonus: make `deploy.yml` set `ENERGY_DRAIN=1.2` in the task definition.
7. Verify: new revision, zero downtime, v3 live.
