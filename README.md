# Avunu naming conventions

A repository's name says what kind of thing it is. Use these patterns when you create a repository, and when you need to tell what an unfamiliar one is for.

## Patterns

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

## Choosing a name

1. A Frappe app that installs into a bench: `snake_case`, such as `erpnext_taskview`.
2. Odoo addons: `*-addons`, named after the OCA repository when they extend one.
3. NixOS configuration: `nixos-*`.
4. Nix packaging for a product: `*-nix`.
5. Anything else: lowercase, hyphenated, and descriptive.

## Shared repositories

- [`.github`](https://github.com/Avunu/.github): this overview and the organization defaults.
- [`gitops`](https://github.com/Avunu/gitops): shared GitHub Actions reusable workflows and composite actions for Avunu repositories.

## Most active public repositories

Ranked by commits to the default branch in the 90 days to 2026-12-29. Archived repositories and forks are left out, so upstream history in forks such as `frappe` does not inflate the ranking. Commit counts include bot commits.

| # | Repository | Commits (90 days) | Description |
| --- | --- | --- | --- |
| 1 | [`frappe-nix`](https://github.com/Avunu/frappe-nix) | 398 | Reusable Nix infrastructure for Frappe bench projects |
| 2 | [`site-docs`](https://github.com/Avunu/site-docs) | 360 | Documentation publishing for Avunu's open source projects |
| 3 | [`odoo-nix`](https://github.com/Avunu/odoo-nix) | 242 | Nix-powered Odoo DevOps |
| 4 | [`nixos-cluster-orchestration`](https://github.com/Avunu/nixos-cluster-orchestration) | 201 | NixOS module library for running application containers on bare-metal clusters |
| 5 | [`nix-devops`](https://github.com/Avunu/nix-devops) | 187 | Shared Nix base behind Avunu's product flakes |
| 6 | [`carbon_theme`](https://github.com/Avunu/carbon_theme) | 171 | Carbon theme for Frappe |
| 7 | [`erpnext_taskview`](https://github.com/Avunu/erpnext_taskview) | 162 | Project management workspace for ERPNext |
| 8 | [`ui_text_editor`](https://github.com/Avunu/ui_text_editor) | 150 | Frappe UI's text editor control, incorporated into Frappe |
| 9 | [`nixos-dev-workstation`](https://github.com/Avunu/nixos-dev-workstation) | 127 | NixOS module for development workstations |
| 10 | [`nixos-router`](https://github.com/Avunu/nixos-router) | 127 | Declarative gateway and router configuration |
| 11 | [`esign_webforms`](https://github.com/Avunu/esign_webforms) | 117 | Electronic signatures on Frappe documents through webforms |
| 12 | [`employee_timeclock`](https://github.com/Avunu/employee_timeclock) | 114 | Employee timeclock for Frappe |
| 13 | [`mercury_banking_integration`](https://github.com/Avunu/mercury_banking_integration) | 111 | Mercury Bank integration for ERPNext |
| 14 | [`cloudflare_email_delivery`](https://github.com/Avunu/cloudflare_email_delivery) | 106 | Sends Frappe email through the Cloudflare Email Sending API |
| 15 | [`wordpress-nix`](https://github.com/Avunu/wordpress-nix) | 105 | WordPress OCI image built with Nix |
| 16 | [`nixos-micro-desktop`](https://github.com/Avunu/nixos-micro-desktop) | 105 | Minimal, modular desktop for NixOS |
| 17 | [`messaging`](https://github.com/Avunu/messaging) | 105 | Frappe Messaging app |
| 18 | [`wp-cloud-files`](https://github.com/Avunu/wp-cloud-files) | 104 | S3 object storage for WordPress uploads |
| 19 | [`postgrid_direct_mail`](https://github.com/Avunu/postgrid_direct_mail) | 100 | Direct mail for Frappe documents through PostGrid |
| 20 | [`data_steward`](https://github.com/Avunu/data_steward) | 100 | Data management for Frappe sites |
| 21 | [`wordpress-jwt-auth`](https://github.com/Avunu/wordpress-jwt-auth) | 97 | WordPress plugin that replaces native login with an external JWT provider |
| 22 | [`erpnext_cis_plus`](https://github.com/Avunu/erpnext_cis_plus) | 97 | Customer, contact and address enhancements for ERPNext |
| 23 | [`vertical-auto-repair-addons`](https://github.com/Avunu/vertical-auto-repair-addons) | 88 | Odoo addons for automotive repair shops |
| 24 | [`jwt_bearer_auth`](https://github.com/Avunu/jwt_bearer_auth) | 87 | JWT-based authentication for Frappe |
| 25 | [`automated_subscriptions`](https://github.com/Avunu/automated_subscriptions) | 86 | Auto-billing with ERPNext Subscriptions through Frappe Payments |

All public repositories: https://github.com/orgs/Avunu/repositories
