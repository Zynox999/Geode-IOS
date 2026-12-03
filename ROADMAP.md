# Geode-iOS — Development Roadmap

**Current milestone:** static web catalogue prototype and project foundation.

> The web prototype is not a native iOS app and does not install, modify or load Geometry Dash mods.

## Milestone 1 — Project foundation
- [x] Define the independent project scope.
- [x] Document architecture and iOS constraints.
- [x] Define a JSON catalogue format.
- [x] Add contribution and security guidance.
- [ ] Select a project licence after reviewing ownership and third-party assets.

## Milestone 2 — Web catalogue
- [x] Build a responsive home page.
- [x] Load catalogue records from `data/mods.json`.
- [x] Add search and category filters.
- [x] Add compatibility filter and status labels.
- [x] Add individual mod detail pages.
- [x] Add browser-local favourites.
- [x] Add a settings page to clear local favourites.
- [x] Add PWA manifest and offline shell cache.
- [ ] Test on a range of mobile browsers and screen sizes.

## Milestone 3 — Repository quality
- [x] Add catalogue JSON validation.
- [x] Add GitHub Actions validation workflow.
- [x] Add issue and pull-request templates.
- [x] Add changelog and contribution guide.
- [ ] Add automated HTML accessibility and link checks.
- [ ] Add a documented release process.

## Milestone 4 — Catalogue data quality
- [ ] Replace demonstration entries only with author-approved, traceable records.
- [ ] Document data sources and update dates for every real entry.
- [ ] Define a review process for compatibility claims.
- [ ] Add screenshots only where redistribution permission is clear.

## Milestone 5 — Native iOS feasibility research
- [ ] Review current Apple platform and distribution requirements.
- [ ] Review Geode and third-party project licences.
- [ ] Determine whether a companion-only native app is useful.
- [ ] Prototype a native catalogue interface when a Mac with Xcode is available.
- [ ] Evaluate only supported and permission-based integration options.

## Release criteria

A milestone is complete only when its features are tested, documented and accurately described. No feature should be labelled as a working loader or installer unless it genuinely exists and has been validated through permitted methods.
