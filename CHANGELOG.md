# Changelog

## 1.5.0

- App categories. Each app's categories come from its bundle, as on Flathub: the metainfo's `<categories>`, or else its desktop file's `Categories=`. The main categories of the freedesktop.org menu specification are shown under friendly names (Network as Networking, Utility as Utilities), and an app in none of them as Other. They appear on each card and in `apps.json`.
- Ponds with more than eight apps in two or more categories have a category menu beside the filter. Each entry shows how many apps it has among those the filter and architecture buttons leave, and clicking a category on a card picks it.
- `categories:` on an app in `pond.yml` replaces the app's own categories, using the specification's main category names.
- The Apps heading shows how many apps are listed, as they are narrowed down by the filter, category, or architecture.
- The landing page says "remote" where it meant the remote: "Add the remote", and "Or, once the remote is added, run:" in each app's install menu.

## 1.4.1

- The landing page uses the fewest columns that fit the whole page on screen without scrolling, up to the number the window's width allows. A few apps, or a filtered list, no longer spread thinly across four columns. The count is recalculated as the window is resized, the filter is typed in, or the architecture buttons are used. Without JavaScript, the page uses as many columns as the width allows, up to three.

## 1.4.0

- On wide screens the landing page shows apps in up to four columns. A column is added once every card can be at least 30rem wide, and cards grow to at most 44rem, as before. The header, the instructions and the Apps heading widen to at most two columns. With more than one column, all cards are as tall as the tallest, with the release date, license and links at the bottom.
- A card's narrow layouts, with the app ID under the name and, on the narrowest phones, the Install button under it, now depend on the card's width rather than the window's.
- Ponds with more than eight apps have a filter box beside the Apps heading. It shows the apps whose name, app ID, summary, version, release date, license or links contain every word typed, ignoring case, and works together with the architecture buttons. A link to the page with `?q=` followed by words, such as `?q=camera`, opens it with the filter filled in.
- A custom stylesheet that styles `main` or the app cards may need updating for the new layout.

## 1.3.0

- Source links show the icon of the forge they point to: GitHub, Codeberg, Forgejo, Gitea or GitLab, by host, or by the app's forge for a self-hosted server, with a neutral code icon for anything else. Before, every Source link showed the GitHub logo. The icons are from [Simple Icons](https://simpleicons.org), CC0-1.0.

## 1.2.2

- Each app's card shows its app ID under its name, small and muted.
- The landing page's System hint reads "For all user accounts. May require a password." A system installation asks for an administrator's password, which is not always the visitor's own.

## 1.2.1

- Version badges use `accent-dark` when the Pond's `theme.mode` is `dark`, matching the page's starting appearance. Their text color is still picked to contrast with it. Other modes keep `accent`.

## 1.2.0

- Badges for app READMEs. Each Pond publishes a "Get it on <Pond>" button in light and dark, and a version badge for each app in the Pond's accent color, at fixed addresses under `badges/`. A badges page at `badges/` shows them with snippets to copy, apps in the landing page's order; the landing page does not link to it. Each publish run's summary links to it, and `apps.json` lists the badge addresses. Badges link to the Pond's page or the app's card, and their alt and hover text read "<Pond>, published with FrogPak".
- Each app's card on the landing page has the app ID as its anchor, such as `#org.example.Notes`, so links can go straight to it.
- The copy button for an app's `flatpak install` command shows for every app. Before, it only showed when the app's source was on GitHub.
- Logos by shape: `logo-square` is the Pond's icon for the browser tab, the remote and the badge button, and `logo-wide` is a logo with the Pond's name in it, shown in place of the landing page's title. Each has a `-dark` version. `logo` and `logo-dark` still work as `logo-square` and `logo-square-dark`, with a notice, until 2.0. `favicon` now overrides only the icon browsers show; the remote's icon comes from the square logo. See [Logos](docs/configuration.md#logos-and-favicon).
- Every Pond republishes once after upgrading, to add the badges.

## 1.1.6

- A new `include` setting lists more files of apps, such as one per developer. Each holds an `apps:` section like `pond.yml`'s. Editing one republishes the Pond at the next check.
- The page has system, light and dark buttons, and remembers each visitor's choice. A new `theme.mode` setting starts the page in `light` or `dark` mode instead of following the visitor's system. The dark logo and colors follow the page's mode. A custom stylesheet's `prefers-color-scheme` rules follow only the system; see [Custom stylesheet](docs/configuration.md#custom-stylesheet).
- When a Pond publishes more than one architecture, buttons beside the Apps heading show only the apps for one, and each visitor's choice is remembered. On narrow screens they go under the heading.
- On the narrowest phones, an app card's Install button goes under the app's name instead of past the card's edge, and a long name wraps between words with its version kept whole.

## 1.1.5

- A new `order` setting chooses how the landing page lists apps: `listed`, the default and the order before; `name`; `newest`, by release date; or `app-id`, which keeps each developer's apps together. `apps.json` follows the same order.

## 1.1.4

- Changing a logo, dark logo, favicon or stylesheet file republishes the page at the next check. Before, only changes to `pond.yml` and to apps' releases did, so a new logo waited for one of those or a forced rebuild. Files behind URLs are not watched.
- The accent's contrast against code blocks is checked against 3:1, the level for icons, since there it only colors the copy button's icon; the page and cards still need 4.5:1. Accents that were readable everywhere except code blocks, such as GNOME's blue, no longer warn.

## 1.1.3

- Shared links to a Pond's page show a card: the page has Open Graph and Twitter tags with the Pond's title, subtitle and an image. The image is the new `social-image` setting, or else the repository's uploaded social preview image, or else the Pond's icon. A new image republishes the page at the next hourly check.

## 1.1.2

- The reusable workflow is renamed from `pond.yml` to `publish-pond.yml`. In your Pond's `.github/workflows/publish.yml`, change `FrogPak/engine/.github/workflows/pond.yml@v1` to `FrogPak/engine/.github/workflows/publish-pond.yml@v1`. A Pond still calling `pond.yml` fails with a notice saying so, and publishes nothing until it is updated; its site stays as it was.
- The Pond configuration is now `pond.yml`, the name the workflow used to have. A Pond with only `frogpak.yml` keeps working, with a warning to rename it; when both exist, `pond.yml` is used and the publish warns that `frogpak.yml` is ignored. `frogpak.yml` is read until 2.0. The workflow's `config` input now defaults to finding the file; a Pond that sets it gets exactly that file.

## 1.1.1

- App cards have an Install button that opens the app in the visitor's software center, through a `flatpak+https:` link to its `.flatpakref` (GNOME Software 48 and KDE Discover 6.5 or later). Its menu holds the `.flatpakref` download and the terminal command, which used to be on the card.
- App cards link to the app's website, issue tracker and donation page when its metainfo lists them as `https:` `<url>`s of type `homepage`, `bugtracker` and `donation`. A website that is the repository is left out, since Source already links there.
- The last-published time moved from a badge under the subtitle to the page footer, as plain text.
- Copy buttons are icons, and select the command when the browser blocks the clipboard.
- `apps.json` lists each app's `links`.
- Every Pond republishes once after upgrading, to add the Install buttons and links.

## 1.1.0

- The landing page shows when it was last published, in each visitor's time zone. `apps.json` has the same time as `updated`; it is not part of the state `poll` compares, so it never causes a republish by itself.
- App cards show the date the release was published, from the forge, or from the metainfo's newest `<release>` when the forge does not say.
- App cards show the app's license, with SPDX IDs linked to spdx.org: from the forge, then the metainfo's `<project_license>`. A new `license` app setting picks `forge` or `meta` only, or gives a license to show when neither states one. The publish warns when the sources disagree, or when the configured license differs from the one shown.
- `apps.json` lists each app's `released`, `license` and `license_source`.
- Every Pond republishes once after upgrading, to add the dates and licenses.

## 1.0.2

- The engine reports its real version. 1.0.0 and 1.0.1 reported 0.1.0, so Ponds did not notice those upgrades until an app changed; every Pond republishes once after upgrading to 1.0.2.
- The documentation site at frogpak.org rebuilds when `README.md` or `docs/` change.

## 1.0.1

- Documentation, workflow and log text capitalize Pond as FrogPak's term for a deployment. Configuration keys, inputs and file names are unchanged.

## 1.0.0

First release.

- Reusable workflow `pond.yml`: checks each app's latest release hourly and publishes a signed Flatpak repository with a landing page to GitHub Pages when something changed.
- `frogpak.yml` configuration with strict validation: title, remote name, architectures, logos, favicon, theme colors, and apps.
- Apps from GitHub, Codeberg, Forgejo and Gitea releases. Asset patterns with or without `{arch}`, and bundles inside zip files.
- Every bundle is checked against its app ID and architecture before publishing; a bad bundle is skipped and the rest are published.
- Landing page in light and dark mode, with System/User install commands, app icons, versions and summaries from metainfo.
- Setup check that warns on scheduled runs, and keeps the hourly schedule active.
