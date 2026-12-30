# Avunu

Avunu LLC publishes open source software for running businesses: apps for Frappe and ERPNext, addons for Odoo, WordPress plugins, Cloudflare email and sign-in services, and the NixOS and Nix tooling used to deploy them. More about us at [avu.nu](https://avu.nu/).

## Naming conventions

A repository's name says what kind of thing it is. Use these patterns when you create a repository, and when you need to tell what an unfamiliar one is for.

### Patterns

| Pattern | What it is | Examples (public) |
| --- | --- | --- |
| `nix-*` | Nix tooling and developer utilities | [`nix-devops`](https://github.com/Avunu/nix-devops), [`nix-dev-macos`](https://github.com/Avunu/nix-dev-macos) |
| `nixos-*` | NixOS operating-system configuration: modules, hosts, installers, desktops | [`nixos-common`](https://github.com/Avunu/nixos-common), [`nixos-router`](https://github.com/Avunu/nixos-router), [`nixos-wsl`](https://github.com/Avunu/nixos-wsl) |
| `*-nix` | Software packaged for Nix: a flake, package or NixOS module for the software | [`frappe-nix`](https://github.com/Avunu/frappe-nix), [`odoo-nix`](https://github.com/Avunu/odoo-nix), [`wordpress-nix`](https://github.com/Avunu/wordpress-nix), [`rclone-nix`](https://github.com/Avunu/rclone-nix) |
| `bench_*` | Frappe bench projects | None public yet |
| `odoo-*` | Odoo projects that are not packaging, such as standards profiles | [`odoo-standards-profile`](https://github.com/Avunu/odoo-standards-profile) |
| `*-addons` | Odoo addon repositories. When the addons extend an OCA repository, the name matches it | [`server-tools-addons`](https://github.com/Avunu/server-tools-addons) (extends OCA/server-tools), [`web-addons`](https://github.com/Avunu/web-addons), [`edi-addons`](https://github.com/Avunu/edi-addons) |
| `site-*` | Websites and documentation sites | [`site-docs`](https://github.com/Avunu/site-docs) |
| `snake_case` | Frappe apps. The underscores are needed because the app name is also its Python package name | [`erpnext_taskview`](https://github.com/Avunu/erpnext_taskview), [`esign_webforms`](https://github.com/Avunu/esign_webforms), [`carbon_theme`](https://github.com/Avunu/carbon_theme) |
| `*-standards-profile` | Avunu's standards profile for a framework's tooling | [`frappe-standards-profile`](https://github.com/Avunu/frappe-standards-profile), [`odoo-standards-profile`](https://github.com/Avunu/odoo-standards-profile) |
| `wordpress-*` | WordPress plugins and images. `wp-cloud-files` and `wp-object-cache` use `wp-` | [`wordpress-jwt-auth`](https://github.com/Avunu/wordpress-jwt-auth), [`wordpress-cloudflare-email`](https://github.com/Avunu/wordpress-cloudflare-email) |
| `cloudflare-*` | Cloudflare services and Workers. Frappe apps for Cloudflare are `snake_case` instead | [`cloudflare-email-relay`](https://github.com/Avunu/cloudflare-email-relay), [`cloudflare_email_delivery`](https://github.com/Avunu/cloudflare_email_delivery) (Frappe app) |

Everything else is lowercase with hyphens and says what it does, for example [`jwt-auth-worker`](https://github.com/Avunu/jwt-auth-worker) or [`xml-watcher`](https://github.com/Avunu/xml-watcher). Forks keep their upstream name, such as `frappe` and `marketplace`.

### Choosing a name

1. A Frappe app that installs into a bench: `snake_case`, such as `erpnext_taskview`.
2. Odoo addons: `*-addons`, named after the OCA repository when they extend one.
3. NixOS configuration: `nixos-*`.
4. Nix packaging for a product: `*-nix`.
5. Anything else: lowercase, hyphenated, and descriptive.

### Shared repositories

- [`.github`](https://github.com/Avunu/.github): this page and the organization defaults.
- [`gitops`](https://github.com/Avunu/gitops): shared GitHub Actions reusable workflows and composite actions for Avunu repositories.

## Most active public repositories

<!-- repo-index:start -->
Ranked by commits to the default branch in the last 90 days, to 2026-12-30 UTC. Archived repositories and forks are left out, so upstream history in forks such as `frappe` does not inflate the ranking. Commit counts include bot commits. Regenerated weekly by [`update-repo-index.yml`](https://github.com/Avunu/.github/blob/main/.github/workflows/update-repo-index.yml); do not edit the table by hand.

| # | Repository | Commits (90 days) | Description |
| --- | --- | --- | --- |
| 1 | [`frappe-nix`](https://github.com/Avunu/frappe-nix) | 395 | Reusable Nix infrastructure for Frappe bench projects |
| 2 | [`site-docs`](https://github.com/Avunu/site-docs) | 361 | Avunu Open Source Projects Documentation Publishing |
| 3 | [`odoo-nix`](https://github.com/Avunu/odoo-nix) | 241 | Nix-powered Odoo DevOps |
| 4 | [`nixos-cluster-orchestration`](https://github.com/Avunu/nixos-cluster-orchestration) | 213 | NixOS module library for running application containers on bare-metal clusters. |
| 5 | [`nix-devops`](https://github.com/Avunu/nix-devops) | 187 | Shared Nix base behind Avunu's product flakes |
| 6 | [`carbon_theme`](https://github.com/Avunu/carbon_theme) | 171 | Carbon theme for Frappe |
| 7 | [`erpnext_taskview`](https://github.com/Avunu/erpnext_taskview) | 163 | Advanced Project Management Workspace for ERPNext |
| 8 | [`ui_text_editor`](https://github.com/Avunu/ui_text_editor) | 150 | Incorporate the Text Editor control from Frappe UI into the Frappe Framework. |
| 9 | [`nixos-router`](https://github.com/Avunu/nixos-router) | 127 | Declarative gateway/router configuration. |
| 10 | [`nixos-dev-workstation`](https://github.com/Avunu/nixos-dev-workstation) | 126 | NixOS module for development workstations |
| 11 | [`esign_webforms`](https://github.com/Avunu/esign_webforms) | 118 | Collect Electronic Signatures on Frappe Documents via Webforms |
| 12 | [`employee_timeclock`](https://github.com/Avunu/employee_timeclock) | 115 | Employee timeclock for Frappe |
| 13 | [`mercury_banking_integration`](https://github.com/Avunu/mercury_banking_integration) | 111 | Mercury Bank integration for ERPNext |
| 14 | [`nixos-micro-desktop`](https://github.com/Avunu/nixos-micro-desktop) | 108 | Modern Modular Minimal Desktop for NixOS |
| 15 | [`cloudflare_email_delivery`](https://github.com/Avunu/cloudflare_email_delivery) | 107 | Send Frappe emails via the Cloudflare Email Sending API |
| 16 | [`wordpress-nix`](https://github.com/Avunu/wordpress-nix) | 106 | WordPress OCI Image built with Nix |
| 17 | [`messaging`](https://github.com/Avunu/messaging) | 105 | Frappe Messaging App |
| 18 | [`wp-cloud-files`](https://github.com/Avunu/wp-cloud-files) | 104 | Use S3 object storage for WordPress uploads |
| 19 | [`data_steward`](https://github.com/Avunu/data_steward) | 101 | Advanced Data Management for Frappe Sites |
| 20 | [`postgrid_direct_mail`](https://github.com/Avunu/postgrid_direct_mail) | 101 | Direct Mail Frappe documents via PostGrid |
| 21 | [`erpnext_cis_plus`](https://github.com/Avunu/erpnext_cis_plus) | 98 | Various enhancements to the customer, contact, and address management for ERPNext. |
| 22 | [`wordpress-jwt-auth`](https://github.com/Avunu/wordpress-jwt-auth) | 97 | WordPress plugin that replaces native login with an external JWT provider |
| 23 | [`jwt_bearer_auth`](https://github.com/Avunu/jwt_bearer_auth) | 88 | JWT-based authentication for the Frappe Framework |
| 24 | [`vertical-auto-repair-addons`](https://github.com/Avunu/vertical-auto-repair-addons) | 88 | Odoo addons for automotive repair shops: vehicle inspections, estimates, scheduling, technician workflow and a Shopfloor technician app. |
| 25 | [`automated_subscriptions`](https://github.com/Avunu/automated_subscriptions) | 87 | Auto-billing with ERPNext Subscriptions using Frappe Payments |

All public repositories: https://github.com/orgs/Avunu/repositories
<!-- repo-index:end -->
