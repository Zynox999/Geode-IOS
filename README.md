# Geode-iOS

**An independent Geometry Dash mod manager concept for iOS.**

Geode-iOS is an early-stage project exploring how a mod catalogue and mod-management experience for Geometry Dash could be presented on iOS.

> **Project status: Research and planning.** This repository does not currently contain a working iOS app or a functional mod loader. No mods are installed or loaded by this project at this stage.

---

## Contents

- [Project goals](#project-goals)
- [Current status](#current-status)
- [Planned features](#planned-features)
- [Repository structure](#repository-structure)
- [Requirements](#requirements)
- [Development setup](#development-setup)
  - [Windows](#windows)
  - [macOS and iOS development](#macos-and-ios-development)
- [Running the project](#running-the-project)
- [Technology direction](#technology-direction)
- [iOS limitations and safety](#ios-limitations-and-safety)
- [Roadmap](#roadmap)
- [Contributing](#contributing)
- [License and third-party projects](#license-and-third-party-projects)
- [Disclaimer](#disclaimer)

## Project goals

The long-term goal is to investigate and, where technically and legally possible, build an iOS companion application that helps users:

- Browse a catalogue of Geometry Dash community modifications.
- Read mod descriptions, authors, versions, and project links.
- See declared game-version compatibility.
- Save mods to a favourites list.
- Manage catalogue information and app preferences.
- Understand whether a mod's compatibility has actually been verified.

The first milestone is a reliable catalogue and user interface. Any future integration with the game must use supported, permission-based methods and respect iOS security, app distribution rules, and the licences of third-party projects.

## Current status

The repository is at an early research and design stage.

| Component | Status |
| --- | --- |
| Project documentation | In progress |
| Architecture outline | Initial draft |
| Mod catalogue data format | Example documented |
| Web interface prototype | Not yet included in the repository |
| Native iOS application | Not implemented |
| Mod installation/loading | Not implemented |
| Game compatibility testing | Not started |

Do not treat screenshots, mock-ups, sample JSON, or demonstration entries as proof that a mod works.

## Planned features

### Catalogue
- Mod name, description, author, and version.
- Official project or source link.
- Supported Geometry Dash versions, when declared by the mod author.
- Search and category filters.

### Favourites and local preferences
- Save and remove favourites.
- Store basic app preferences locally.
- Clearly explain what data is stored.

### Compatibility information

The app should distinguish between:

- **Verified** — tested by the project against a clearly stated game/app version.
- **Declared** — compatibility is claimed by the mod's author but has not been independently tested.
- **Unknown** — there is not enough information.
- **Incompatible** — a known version mismatch has been confirmed.

A version label alone does not guarantee that a mod will work.

## Repository structure

The repository currently contains:

```text
Geode-IOS/
├── README.md
├── ROADMAP.md
├── SECURITY.md
├── data/
└── docs/
    └── ARCHITECTURE.md
```

Planned files may be added as development progresses, for example:

```text
Geode-IOS/
├── README.md
├── ROADMAP.md
├── SECURITY.md
├── data/
│   └── mods.example.json
├── docs/
│   ├── ARCHITECTURE.md
│   └── SETUP.md
└── prototype/
    └── (future interface prototype)
```

The second tree is a possible future structure, not a list of files that already exist.

## Requirements

### For the current repository

At the current stage, you only need:

- A computer running Windows, macOS, or Linux.
- An internet connection.
- A modern web browser to view GitHub documentation.
- **Git** if you want to clone the repository and work with version control.
- A code editor such as **Visual Studio Code** (optional but recommended).

There is no installable Geode-iOS application yet. There are also no project dependencies to install for the documentation-only repository.

### For future native iOS development

A Mac is required for the standard native iOS build workflow:

- A Mac compatible with a supported version of macOS.
- **Xcode**, installed from the Mac App Store.
- The iOS SDK included with Xcode.
- Swift tools included with Xcode if the project uses Swift.
- An iPhone or iOS Simulator for testing.

**Important:** Xcode is not available for Windows. A Windows PC can be used for documentation, Git, design, web prototypes, and other preparation, but it cannot run the standard Xcode iOS build process.

## Development setup

### Windows

These steps prepare a Windows PC for documentation and general project work. They do not build an iOS app.

1. **Install Git for Windows.**  
   Download: https://git-scm.com/download/win

2. **Install a code editor (recommended).**  
   Visual Studio Code: https://code.visualstudio.com/

   A code editor is optional. You can edit Markdown files directly on GitHub if you prefer not to install one.

3. **Open PowerShell** and check that Git is installed:

   ```powershell
   git --version
   ```

4. **Clone the repository:**

   ```powershell
   git clone https://github.com/Zynox999/Geode-IOS.git
   cd Geode-IOS
   ```

5. **Open the folder in your editor.**  
   If you installed Visual Studio Code:

   ```powershell
   code .
   ```

   If the `code` command is unavailable, open Visual Studio Code manually and choose **File → Open Folder**.

6. Make changes on a separate branch when possible:

   ```powershell
   git switch -c docs/my-documentation-update
   ```

7. Review and save your changes:

   ```powershell
   git status
   git diff
   ```

8. When you are ready to commit:

   ```powershell
   git add README.md
   git commit -m "Improve project README"
   ```

   To send your branch to GitHub:

   ```powershell
   git push -u origin docs/my-documentation-update
   ```

   Then open the repository on GitHub and create a Pull Request. Make sure you understand which branch you are pushing to before using `git push`.

### macOS and iOS development

When access to a Mac is available:

1. Install Xcode from the Mac App Store: https://apps.apple.com/app/xcode/id497799835
2. Open Xcode and allow it to install its additional components.
3. Read and accept the Xcode licence when prompted.
4. Install Apple's command-line developer tools if needed:

   ```bash
   xcode-select --install
   ```

5. Check the installed tools:

   ```bash
   xcodebuild -version
   swift --version
   ```

6. Clone the repository:

   ```bash
   git clone https://github.com/Zynox999/Geode-IOS.git
   cd Geode-IOS
   ```

There is no Xcode project in this repository yet, so these steps prepare a development machine; they do not produce an app at the current stage.

Official Apple documentation:

- Xcode: https://developer.apple.com/xcode/
- Swift: https://www.swift.org/
- Develop apps for Apple platforms: https://developer.apple.com/

## Running the project

**There is currently no runnable native app or mod loader in this repository.**

The repository currently provides planning and architecture documentation. Once a web prototype or native app is added, its exact run instructions will be documented here.

Do not download unofficial binaries claiming to be an official Geode-iOS release unless a release is published by this repository and its contents can be verified.

## Technology direction

The final technology stack has not yet been selected. Possible areas to evaluate include:

- **Swift / SwiftUI** for a native iOS interface.
- **JSON** for catalogue metadata and example mod manifests.
- **Git and GitHub** for source control, issues, and collaboration.
- **HTML, CSS, and JavaScript** for an optional browser-based UI prototype.

These are candidates, not a declaration that all of them are already used by the project. Avoid installing extra tools until a specific project task needs them.

## iOS limitations and safety

iOS applications are sandboxed. An ordinary app cannot freely read or modify another app's private files or memory. App signing, entitlements, distribution requirements, and platform security restrictions also apply.

For that reason:

- A catalogue or companion interface must not be described as a working mod loader.
- Compatibility information must be labelled honestly and backed by testing.
- The project must not instruct users to bypass iOS security, app signing, DRM, or another app's protections.
- Do not ask users to share Apple ID passwords, signing certificates, private keys, or authentication tokens.
- Downloaded files, if support is added later, must be validated and handled cautiously.
- Third-party code and assets must only be used in accordance with their licences.

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the development checklist.

High-level milestones:

1. Research iOS constraints, existing modding projects, and licences.
2. Finalize the app architecture and catalogue format.
3. Build the catalogue and interface prototype.
4. Evaluate permitted integration options and create a separate test app.
5. Test, document, and prepare a release only if the technical and legal requirements can be met.

## Contributing

Contributions, bug reports, documentation improvements, and design suggestions are welcome.

Before submitting a change:

1. Check existing issues and pull requests.
2. Keep changes focused and explain their purpose.
3. Do not commit passwords, tokens, signing certificates, private keys, or personal data.
4. Include testing details when submitting code.
5. Clearly identify mock data and unverified compatibility claims.

For larger changes, open an issue first to discuss the approach.

## License and third-party projects

A project licence has not yet been specified in this repository. Until a licence is added, do not assume that the source code is available for unrestricted reuse, redistribution, or modification.

Geode-iOS is an independent project. It is not affiliated with, endorsed by, or officially supported by the creators of Geometry Dash or Geode. Names and trademarks belong to their respective owners. Any future use of third-party code must comply with its original licence.

## Disclaimer

Geode-iOS is an experimental, unofficial project under development. Geometry Dash and Geode are referenced only to describe the intended compatibility area. Features described as planned are not necessarily implemented. No guarantee of compatibility, functionality, or availability is made.
