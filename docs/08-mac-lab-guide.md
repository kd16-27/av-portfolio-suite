# Step-by-Step Mac Lab Guide

## 1. Install prerequisites

Open Terminal and verify the built-in tools:

```bash
python3 --version
git --version
```

If macOS asks to install Command Line Tools, accept the prompt. This project has no third-party Python dependency.

Optional tools for later phases: Cisco Packet Tracer, Wireshark, draw.io Desktop, Q-SYS Designer (confirm current macOS availability or use an authorized Windows VM), and vendor configuration software applicable to your lab.

## 2. Run the dashboard

```bash
cd /path/to/av-portfolio-suite
python3 -m http.server 8000
```

Visit <http://localhost:8000/dashboard/>. Capture:

1. Normal dashboard state
2. Fault-injected state
3. Cleared/recovered state

Press `Control+C` in Terminal to stop the server.

## 3. Run calculations and tests

```bash
python3 calculations/engineering_calcs.py
python3 -m unittest discover -s tests -v
```

Save the Terminal output in `evidence/test-results/` or capture a screenshot. Do not edit results to make failures disappear—diagnose them.

## 4. Personalize the design

1. Replace the fictional room dimensions and use case.
2. Select actual products only after reading their official datasheets.
3. Update the BOM and explain each selection.
4. Update stream bitrates, PoE loads, distances, and calculations.
5. Add a clean diagram exported from draw.io if desired.
6. Add only sanitized screenshots from systems you have permission to show.

## 5. Initialize Git safely

```bash
git init
git add .
git status
git commit -m "Build networked AV conference room portfolio lab"
```

Review `git status` before every commit. Never commit credentials, customer data, government-site details, proprietary drawings, device backups, or private IP information from work.

## 6. Publish to GitHub

Create an empty repository named `networked-av-conference-room` on GitHub. Do not add a second README during creation. Then copy the commands GitHub displays under “push an existing repository.” With GitHub CLI, an alternative is:

```bash
brew install gh
gh auth login
gh repo create networked-av-conference-room --public --source=. --remote=origin --push
```

GitHub no longer accepts an account password for Git operations. Use browser authentication through `gh auth login`, SSH, or a personal access token.

## 7. Portfolio completion definition

- [ ] Every assumption reviewed and personalized
- [ ] Calculations updated and automated tests pass
- [ ] Dashboard run locally with three screenshots
- [ ] At least two troubleshooting scenarios personally executed
- [ ] Commissioning sheet contains actual results and evidence
- [ ] No sensitive or employer-owned information included
- [ ] README contains your final architecture and lessons learned
- [ ] You can explain every design decision without reading a script

