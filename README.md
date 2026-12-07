# Free Tools for Solo Ops

A curated list of tools a single person can actually run: solo IT consultants, sysadmins, and small business operators. No team, no procurement call, no enterprise contract.

![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Entries: 86](https://img.shields.io/badge/entries-86-informational)
![Links checked weekly](https://img.shields.io/badge/links-checked%20weekly-brightgreen)

## Contents

- [What counts as free](#what-counts-as-free)
- [How this list was checked](#how-this-list-was-checked)
- [Infrastructure and hosting](#infrastructure-and-hosting)
- [Monitoring and alerting](#monitoring-and-alerting)
- [Backups and restore](#backups-and-restore)
- [Security and audit](#security-and-audit)
- [Automation and scripting](#automation-and-scripting)
- [AI tooling that is actually free](#ai-tooling-that-is-actually-free)
- [Documentation and ticketing](#documentation-and-ticketing)
- [Invoicing and admin](#invoicing-and-admin)
- [Contributing](#contributing)
- [License](#license)

## What counts as free

Plenty of lists call a 14-day trial "free". This one uses a stricter test. An entry is here only if all five rules hold:

1. **No credit card to start.** If the signup form asks for a card, the tool is out, even when the tier is technically free.
2. **Nothing expires.** No trials, no startup credits, no "free until you grow".
3. **One person can run it.** No minimum seat count, no mandatory admin team, no sales call to reach the free path.
4. **The free path is documented.** If the pricing page hides the free tier behind a demo request, it is out.
5. **The free tier is a product, not a demo.** It has to be usable for real work, with limits stated where they matter.

Self-hosted software counts even when the vendor sells a hosted version. The free path is the one you run yourself, and the paid cloud edition is optional. Permanently free editions of commercial tools count too, as long as the free edition does not require a card.

What is **not** on this list: free-for-open-source-only licenses, academic licenses, time-limited credits, trials, and anything that needs a card on file to "unlock" a free plan.

The table's free model column tells you which kind of free it is:

- **Self-hosted, open source**: you run it, the source is available, there is no license fee.
- **Free tier, no card**: hosted product with a permanent free plan. Limits are noted when they matter.
- **Free edition**: a commercial product with a permanently free edition.
- **Free desktop app**: a local application, free to install and use.

**Disclosure:** eleven entries are my own projects and are marked *(mine)*. They are free and open source like everything else here. No entry is sponsored, and there are no affiliate links in this repository.

## How this list was checked

- Every URL was fetched on 2026-10-24 and had to return HTTP 200. Entries that failed or blocked automated fetches were dropped or pointed at a canonical repo.
- Descriptions were written for this list, not copied from vendor copy or from another awesome list.
- Entries are alphabetical within each section, case-insensitive.
- The CI workflow re-checks every link weekly and fails on any non-2xx response.

Prices and free tiers change. If a link or a limit is wrong, open an issue.

## Infrastructure and hosting

The layer you have to get right before anything else is worth monitoring. Every entry fits a one-machine budget, hosted or self-run.

| Tool | What it does | Free model |
|------|--------------|------------|
| [Caddy](https://caddyserver.com/) | Reverse proxy that obtains and renews TLS certificates on its own, so one config file replaces a certbot cron job. | Self-hosted, open source |
| [Cloudflare Pages](https://www.cloudflare.com/products/pages/) | Static hosting with Git deploys and unmetered bandwidth on the free plan. | Free tier, no card |
| [Cloudflare Tunnel](https://developers.cloudflare.com/cloudflare-one/networks/connectors/cloudflare-tunnel/) | Publishes an internal web app without opening a firewall port; the free plan covers up to 50 users. | Free tier, no card |
| [Coolify](https://coolify.io/) | App deploys on your own VPS with Git pushes, managed databases, and TLS from one panel. | Self-hosted, open source |
| [Docker Engine](https://docs.docker.com/engine/) | The container runtime nearly everything else assumes, free on servers with no desktop subscription. | Free, open source |
| [GitHub Pages](https://pages.github.com/) | Static site hosting straight from a repository, with custom domains and HTTPS on public projects. | Free tier, no card |
| [Proxmox VE](https://www.proxmox.com/en/products/proxmox-virtual-environment/overview) | Type-1 hypervisor with clustering, snapshots, and backup built in, no subscription key required. | Self-hosted, open source |
| [Tailscale](https://tailscale.com/) | WireGuard mesh that puts every client and server on one private network without port forwarding; the personal plan is free. | Free tier, no card |
| [WireGuard](https://www.wireguard.com/) | The VPN protocol Tailscale wraps; a short config gets you a road-warrior tunnel you fully control. | Self-hosted, open source |

## Monitoring and alerting

Tools that tell you something broke, and ideally tell you before a client does. Every one of these can be run by a single admin.

| Tool | What it does | Free model |
|------|--------------|------------|
| [Beszel](https://beszel.dev/) | Small agent and hub pair that graphs CPU, memory, disk, and container stats across a handful of boxes. | Self-hosted, open source |
| [Gatus](https://gatus.io/) | YAML-defined health checks with conditions and alerting, versioned in Git like the rest of your config. | Self-hosted, open source |
| [Glances](https://nicolargo.github.io/glances/) | One command shows CPU, disk, network, and process load, locally or over SSH, with no agent to install. | Self-hosted, open source |
| [Grafana](https://grafana.com/oss/grafana/) | Dashboards over Prometheus, SQL, or logs; the OSS build has no seat limit and no account requirement. | Self-hosted, open source |
| [Healthchecks.io](https://healthchecks.io/) | Cron and backup dead-man switches: a job pings a URL and you get email when the pings stop. | Free tier, no card |
| [Loki](https://grafana.com/oss/loki/) | Log aggregation that indexes labels instead of full text, so a small VM can hold weeks of logs. | Self-hosted, open source |
| [Netdata](https://www.netdata.cloud/) | Per-second metrics with useful defaults out of the box; the local dashboard needs no cloud account. | Self-hosted, open source |
| [pinggrid](https://github.com/StefanYasin/pinggrid) *(mine)* | Ping sweeps, port scans, and alerting in one dashboard, built for one admin watching a flat network. | Self-hosted, open source |
| [Prometheus](https://prometheus.io/) | Pull-based metrics and a query language worth learning once, because every exporter speaks its format. | Self-hosted, open source |
| [rackpulse](https://github.com/StefanYasin/rackpulse) *(mine)* | Health checks and provisioning for old Dell PowerEdge hosts on ESXi 6.7, where vendor tooling stopped. | Self-hosted, open source |
| [Uptime Kuma](https://uptime.kuma.pet/) | Self-hosted uptime checks with a status page and notifications a client can read without training. | Self-hosted, open source |
| [SiteWatcher](https://github.com/NikKurkov/sitewatcher) | Website availability and response-time history, TLS certificate and domain expiry checks, and public status pages. | Self-hosted, MIT; requires your own hosting |

## Backups and restore

Backups are cheap; restores are the product. The entries that emphasize verification are the ones worth your time.

| Tool | What it does | Free model |
|------|--------------|------------|
| [Backrest](https://github.com/garethgeorge/backrest) | Web UI and scheduler for restic, with retention policies and restore browsing instead of memorized flags. | Self-hosted, open source |
| [Borg Backup](https://borgbackup.readthedocs.io/en/stable/) | Deduplicating encrypted archives with mountable snapshots; mounting one is the restore drill. | Self-hosted, open source |
| [Duplicati](https://duplicati.com/) | GUI backup client for Windows and Linux that writes encrypted archives to S3, Backblaze, or a NAS share. | Self-hosted, open source |
| [Kopia](https://kopia.io/) | Encrypted snapshots with a policy engine, a mountable filesystem view, and clients for every major OS. | Self-hosted, open source |
| [Rclone](https://rclone.org/) | One binary that speaks dozens of storage APIs, which is how you move a backup off a provider you no longer trust. | Self-hosted, open source |
| [Restic](https://restic.net/) | Encrypted deduplicated backups to almost any backend, single binary, no server, verified with one check command. | Self-hosted, open source |
| [restic-rest-server](https://github.com/restic/rest-server) | The missing HTTP backend for restic: a tiny server with per-repository auth so backups do not need SSH keys. | Self-hosted, open source |
| [restore-drill](https://github.com/StefanYasin/restore-drill) *(mine)* | Clones and verifies a GitHub backup end to end, then cleans up, because an untested backup is a rumor. | Self-hosted, open source |
| [Rsync](https://rsync.samba.org/) | Incremental file sync over SSH; still the quickest way to move a terabyte between two machines you own. | Self-hosted, open source |
| [UrBackup](https://www.urbackup.org/) | Image and file backups for Windows and Linux clients from a central server, bare-metal restore included. | Self-hosted, open source |
| [Veeam Agent for Windows Free](https://www.veeam.com/products/free/microsoft-windows.html) | Full image backups of a Windows workstation or physical server, with boot media for bare-metal recovery. | Free edition, no card |

## Security and audit

Baseline hardening and audit tooling that does not need a SOC behind it. Run them on a schedule, not once.

| Tool | What it does | Free model |
|------|--------------|------------|
| [agent-surface-report](https://github.com/StefanYasin/agent-surface-report) *(mine)* | Read-only Windows audit of autostart entries, services, and tasks an AI agent could persist through. | Self-hosted, open source |
| [CrowdSec](https://www.crowdsec.net/) | Log-based intrusion detection that shares ban decisions with a community blocklist and remediates locally. | Self-hosted, open source |
| [endpointwatch](https://github.com/StefanYasin/endpointwatch) *(mine)* | Live Windows process, connection, and persistence monitoring for the moment you suspect a host. | Self-hosted, open source |
| [Fail2ban](https://github.com/fail2ban/fail2ban) | Reads auth logs and writes firewall rules; the first thing to install on any host with SSH exposed. | Self-hosted, open source |
| [Gitleaks](https://gitleaks.io/) | Scans repositories and staged diffs for committed secrets, and runs as a pre-commit hook or CI gate. | Self-hosted, open source |
| [Lynis](https://cisofy.com/lynis/) | Audits a Linux host against hardening baselines and prints a prioritized to-do list with a hardening score. | Self-hosted, open source |
| [Nmap](https://nmap.org/) | Port and service discovery that doubles as an inventory check; its XML output feeds everything else. | Self-hosted, open source |
| [OWASP ZAP](https://www.zaproxy.org/) | Automated web app scanning plus an intercepting proxy for manual poking, with no scan cap. | Self-hosted, open source |
| [re-ai](https://github.com/StefanYasin/re-ai) *(mine)* | Turns an unknown binary into a structured report of headers, imports, and strings before you execute it. | Self-hosted, open source |
| [SSH-audit](https://github.com/jtesta/ssh-audit) | Grades an SSH server's algorithms and flags the weak ones still enabled by default on old boxes. | Self-hosted, open source |
| [testssl.sh](https://testssl.sh/) | Checks a TLS endpoint for expired chains, weak ciphers, and protocol support from a single shell script. | Self-hosted, open source |
| [Trivy](https://trivy.dev/) | Scans container images, filesystems, and IaC for known CVEs with one binary and no account. | Self-hosted, open source |
| [Vaultwarden](https://github.com/dani-garcia/vaultwarden) | Bitwarden-compatible password server in a single container, for client credentials you are trusted to hold. | Self-hosted, open source |

## Automation and scripting

The difference between a solo operator and a solo operator with leverage. Start with the command runners, then add a scheduler.

| Tool | What it does | Free model |
|------|--------------|------------|
| [agentpulse](https://github.com/StefanYasin/agentpulse) *(mine)* | Read-only dashboard for a Hermes cron fleet: what ran, what failed, and what runs next. | Self-hosted, open source |
| [Ansible](https://github.com/ansible/ansible) | Agentless configuration management over SSH; a playbook is a runbook that actually executes. | Self-hosted, open source |
| [AutoHotkey](https://www.autohotkey.com/) | Windows macro and hotkey scripting for repetitive GUI tasks that never grew a command line. | Free, open source |
| [chezmoi](https://www.chezmoi.io/) | Dotfiles and machine bootstrap from one Git repository, with templating for per-host differences. | Self-hosted, open source |
| [jq](https://jqlang.org/) | JSON filtering on the command line, the difference between parsing an API and eyeballing it. | Self-hosted, open source |
| [Just](https://github.com/casey/just) | Command runner that replaces a README full of incantations with named, discoverable recipes. | Self-hosted, open source |
| [n8n](https://n8n.io/) | Visual workflow automation with webhooks and hundreds of integrations, free to self-host without per-task billing. | Self-hosted, source-available |
| [PowerShell](https://learn.microsoft.com/en-us/powershell/) | Cross-platform shell with real objects and a deep module ecosystem; the admin language Windows already ships. | Free, open source |
| [Semaphore UI](https://semaphoreui.com/) | Web UI and scheduler for Ansible, Terraform, and shell tasks, with run history you can hand to a client. | Self-hosted, open source |
| [Windmill](https://www.windmill.dev/) | Scripts in Python or TypeScript become scheduled retryable workflows with a generated UI. | Self-hosted, open source |

## AI tooling that is actually free

Local models, local agents, and policy around them. Nothing here requires a subscription; most of it runs on hardware you already own.

| Tool | What it does | Free model |
|------|--------------|------------|
| [Aider](https://aider.chat/) | Terminal pair programmer that edits files inside a Git repository and commits each change, using your own API key. | Self-hosted, open source |
| [Cline](https://cline.bot/) | VS Code agent that plans, edits, and runs commands behind approval gates against local or hosted models. | Self-hosted, open source |
| [Continue](https://continue.dev/) | IDE assistant you can point at Ollama or a hosted key, with project rules that travel in the repo. | Self-hosted, open source |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | Runs quantized models on CPU or GPU without a Python stack and exposes an OpenAI-compatible API. | Self-hosted, open source |
| [LM Studio](https://lmstudio.ai/) | Desktop model runner with a model browser and a local OpenAI-compatible server, no account required. | Free desktop app |
| [mcp-firewall](https://github.com/StefanYasin/mcp-firewall) *(mine)* | Stdio policy gateway that allow-lists MCP tools per server and rate-limits calls before the agent reaches them. | Self-hosted, open source |
| [Ollama](https://ollama.com/) | One-command local model serving with a stable API, the least friction path to a private endpoint. | Self-hosted, open source |
| [ollama-watch](https://github.com/StefanYasin/ollama-watch) *(mine)* | Polls a local Ollama instance into SQLite, prints daily digests, and serves a dark dashboard. | Self-hosted, open source |
| [Open WebUI](https://openwebui.com/) | Chat interface for local models with users, history, and document retrieval when you want a browser UI. | Self-hosted, open source |
| [trend-radar](https://github.com/StefanYasin/trend-radar) *(mine)* | Scores GitHub, Hacker News, and Reddit trends against a YAML profile, so you read less and miss less. | Self-hosted, open source |
| [whisper.cpp](https://github.com/ggml-org/whisper.cpp) | Local speech-to-text that turns client call recordings into notes without sending audio anywhere. | Self-hosted, open source |

## Documentation and ticketing

Where client knowledge goes so it is not only in your head. Self-hosted options here cost nothing but a container.

| Tool | What it does | Free model |
|------|--------------|------------|
| [BookStack](https://www.bookstackapp.com/) | Wiki organized as books, chapters, and pages, which maps to how procedures are actually written down. | Self-hosted, open source |
| [diagrams-from-json](https://github.com/StefanYasin/diagrams-from-json) *(mine)* | Turns a YAML or JSON spec into an SVG architecture diagram, so the drawing lives beside the code. | Self-hosted, open source |
| [diagrams.net](https://app.diagrams.net/) | Browser diagram editor that saves to disk or your own Git repository with no account and no cloud lock-in. | Free, no account |
| [Excalidraw](https://excalidraw.com/) | Hand-drawn style whiteboard that exports clean SVG or PNG, good enough for client-facing sketches. | Free, no account |
| [FreeScout](https://freescout.net/) | Shared mailbox and helpdesk built on IMAP, so a client email becomes a ticket without a per-agent fee. | Self-hosted, open source |
| [GLPI](https://www.glpi-project.org/en/) | ITSM with assets, tickets, and contracts in one schema, useful when you inherit undocumented client gear. | Self-hosted, open source |
| [Kanboard](https://kanboard.org/) | Minimal Kanban with swimlanes and due dates that runs on shared PHP hosting and stays out of the way. | Self-hosted, open source |
| [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) | Markdown documentation site with search and dark mode, built from a Git repo and deployed like any static site. | Self-hosted, open source |
| [Paperless-ngx](https://github.com/paperless-ngx/paperless-ngx) | Scans, OCRs, and tags paper documents, with search that beats any folder structure you will maintain. | Self-hosted, open source |
| [Snipe-IT](https://snipeitapp.com/) | Asset tracking with check-in and check-out, so you know which client holds which serial number. | Self-hosted, open source |
| [Wiki.js](https://js.wiki/) | Node-based wiki with Markdown and Git sync, a lighter option when BookStack's structure is too rigid. | Self-hosted, open source |

## Invoicing and admin

The unglamorous half of consulting: time, invoices, books, and files. These keep the business side from eating your week.

| Tool | What it does | Free model |
|------|--------------|------------|
| [Actual Budget](https://actualbudget.org/) | Envelope budgeting with bank sync and a local-first data file, for keeping business cash flow honest. | Self-hosted, open source |
| [Akaunting](https://akaunting.com/) | Invoices, expenses, and basic reports in a PHP app that runs on cheap shared hosting. | Self-hosted, open source |
| [Cal.com](https://cal.com/) | Booking pages that connect to your calendar, self-hosted so client scheduling does not leak to a SaaS. | Self-hosted, open source |
| [Firefly III](https://www.firefly-iii.org/) | Double-entry finance tracking with rules, budgets, and CSV import from a bank export. | Self-hosted, open source |
| [GnuCash](https://www.gnucash.org/) | Double-entry desktop accounting with invoicing, reconciliation, and sales tax handled without a subscription. | Free desktop app |
| [Invoice Ninja](https://invoiceninja.com/) | Invoices, quotes, and recurring billing with a client portal, free when you host the app yourself. | Self-hosted, open source |
| [Kimai](https://www.kimai.org/en/) | Time tracking by client and project that exports to invoice line items with no per-seat pricing. | Self-hosted, open source |
| [Nextcloud](https://nextcloud.com/) | Files, calendar, contacts, and a web office on your own server, the default answer to client file sharing. | Self-hosted, open source |
| [ONLYOFFICE Docs](https://www.onlyoffice.com/) | Document editing that embeds in Nextcloud or your own app, free for the community server. | Free community edition |
| [Wave](https://www.waveapps.com/) | Free accounting and invoicing for Canadian and US small businesses; you pay only payment processing fees. | Free tier, no card |

## Contributing

Open a PR with the URL, one line on what it does, and the section it belongs in. The same rules apply: free without a card, no expiry, usable by one person. Include the free tier limits if they are tight. I check every link before merging, and the CI job checks it again.

## License

MIT. See [LICENSE](LICENSE).

---

Built by **Stefan Yasin**. I run [Cloud and Cable](https://cloudandcable.ca/), an IT practice for small businesses, and I write at [stefanyasin.github.io](https://stefanyasin.github.io/).

Found a tool that belongs here? Open a PR. Found a link that died? Open an issue.
