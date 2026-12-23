
## Year-first election catalog

Keep state sources, local office names and parsing here. Use the
[national definitions](https://github.com/in-rolls/local_elections/blob/c20d4bd0ac2968e41909dcdc6465c8820aeb99b2/docs/state_repositories.md)
for `body_type`, `tier` and `record_type` in `data/release/catalog.csv`.
Check the institution a local office belongs to before mapping its name.
Propose new codes and rejection tests in the national repository first.

Run `make year-first` with the national `src` on PYTHONPATH, PyArrow 23.0.1
and a fresh output directory. The Election catalog workflow runs the national
validator pinned in `.github/workflows/election-catalog.yml` on release changes.
Inspect changed source rows before updating checksums. A passing check
cannot establish that a valid office code was assigned to the right contest.
