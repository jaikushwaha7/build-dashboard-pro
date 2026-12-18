# Test report: Build Dashboard Pro

**Date:** 2026-12-18 · **Version:** 2.0.0 · **Claude Code:** 2.1.352

**Verdict:** Ready for the plugin directory · 23 passed · 0 to review · 0 failed

All checks run automatically against this repository. The install test adds this repository as a Claude Code marketplace and installs from it, in an isolated configuration; the package tests unzip `dist/` and load exactly what you download.

| Area | Check | Result | Detail |
|---|---|---|---|
| Validator | Plugin passes `claude plugin validate --profile directory` (plugin directory submission rules) | ✅ Pass | no errors, no blocking findings |
| Validator | Plugin passes `--strict` (warnings count as errors) | ✅ Pass | passed |
| Validator | Repository marketplace.json passes `--strict` | ✅ Pass | passed |
| Validator | README has the one-step Claude Code install line | ✅ Pass | present |
| Manifest | plugin.json: name, version, description, author, license, homepage, repository | ✅ Pass | build-dashboard-pro 2.0.0 · MIT |
| Manifest | marketplace.json lists the plugin with the same version | ✅ Pass | source ./ |
| Skills | `build-dashboard-pro`: skill-creator validator (frontmatter, name, description) | ✅ Pass | Skill is valid! |
| Skills | `build-dashboard-pro`: every bundled file it names exists | ✅ Pass | assets/config.example.json, assets/dashboard_template.html, scripts/build_dashboard.py, scripts/categorize.py, scripts/families.py, scripts/parse_rewe_ebon.py, scripts/parse_shopify_order.py |
| Install | Claude Code: `marketplace add` this repo, then `plugin install` succeeds and every skill loads | ✅ Pass | 1 skill(s), always-on cost ~81 tok |
| Package | `dist/build-dashboard-pro.plugin` opens, every CRC checks | ✅ Pass | 20 files, 495 KB |
| Package | Package matches the repository's plugin files byte for byte | ✅ Pass | identical (SHA-256) |
| Package | The downloaded package loads in Claude Code | ✅ Pass | 1 skill(s) |
| Package | The downloaded package passes the directory profile | ✅ Pass | passed |
| Package | `dist/build-dashboard-pro.skill` has `build-dashboard-pro/SKILL.md` at the top (skill upload format) | ✅ Pass | 20 files |
| Behaviour | Demo dashboard builds from the example data, with the items-add-up check | ✅ Pass | wrote /tmp/tmpe31f_srm.html: 63 receipts, 509 item lines, total €2,048.31 |
| Privacy | No personal data in any published file (salary, contact details, personal stats, private paths, employer history) | ✅ Pass | clean |
| Privacy | No personal data inside `build-dashboard-pro.plugin` | ✅ Pass | clean |
| Privacy | No personal data inside `build-dashboard-pro.skill` | ✅ Pass | clean |
| Assets | assets/icon.png is a 512×512 PNG (icon.svg alongside) | ✅ Pass | 512×512 |
| Docs | Every relative link and image in README.md resolves | ✅ Pass | 5 links |
| Docs | Every download link in README.md points to a file in this repo | ✅ Pass | 3 download links |
| Docs | docs/documentation.html is complete (benefits, install, requirements, privacy) and its icon resolves | ✅ Pass | 6 benefits |
| Docs | README.md and LICENSE present in the plugin root (directory requirement) | ✅ Pass |  |

## Not covered here

- A live end-to-end run needs your own accounts and folders (Gmail, an Obsidian vault, job sites). Try one real request after installing.
- The plugin directory runs its own safety scan and policy review when you submit.
