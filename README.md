<div align="center">
  <img src="https://raw.githubusercontent.com/dedsec1121fk/dedsec1121fk.github.io/47ad8e5cbaaee04af552ae6b90edc49cd75b324b/Assets/Images/Logos/Black%20Purple%20Butterfly%20Logo.jpeg" alt="DedSec Project Logo" width="150"/><br>
  <a href="https://www.bestpractices.dev/projects/15084"><img src="https://www.bestpractices.dev/projects/15084/badge" alt="OpenSSF Best Practices"></a>
  <h1>DedSec Project</h1>
  <p>
    <a href="https://ded-sec.space/"><strong>Official Website</strong></a>
  </p>
  <p>
    <a href="https://github.com/sponsors/dedsec1121fk"><img src="https://img.shields.io/badge/Sponsor-DedSec-purple?style=for-the-badge&logo=GitHub" alt="Sponsor Project"></a>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Purpose-Educational-blue.svg" alt="Purpose: Educational">
    <img src="https://img.shields.io/badge/Platforms-Termux%20%7C%20Ubuntu%20%7C%20Kali%20%7C%20Linux%20Mint-brightgreen.svg" alt="Platforms: Termux, Ubuntu, Kali Linux, Linux Mint">
    <img src="https://img.shields.io/badge/Language-Python%20%7C%20JS%20%7C%20Shell-yellow.svg" alt="Language: Python | JS | Shell">
    <img src="https://img.shields.io/badge/Interface-EN%20%7C%20GR-lightgrey.svg" alt="Interface: EN | GR">
  </p>
</div>

---

<a id="english-readme"></a>

# DedSec Project

> **First-setup legal confirmation / Πρώτη εγκατάσταση:** `bash Setup.sh` requires acceptance of the English/Greek legal documents in `Important Documents/` before installing anything. Press **y** or **Enter** to accept; **n** to cancel safely and retry later; **r** for reading options; **re** for English; **rg** for Greek. / Πριν την εγκατάσταση απαιτείται αποδοχή των νομικών όρων. **y/Enter** αποδοχή, **n** ακύρωση, **r** επιλογές, **re** αγγλικά, **rg** ελληνικά.

> **Maintenance / Συντήρηση:** Full English and Greek development/maintenance guides plus an Ubuntu reviewer issue tracker are inside [`Important Documents/`](Important%20Documents/).

> **Cross-platform build note:** This copy includes support for Ubuntu, Kali Linux, Linux Mint, and Termux. Run `bash Setup.sh`, then use `./Run.sh`. See [`CROSS_PLATFORM.md`](CROSS_PLATFORM.md) for platform-specific behavior and limitations.


> **Για να μεταβείτε στην πλήρη Ελληνική έκδοση, συνεχίστε [Πατώντας Εδώ](#greek-readme).**


The **DedSec Project** is a broad educational toolkit for **Termux on Android, Ubuntu, Kali Linux, and Linux Mint**, bringing together scripts, utilities, local web interfaces, and practice environments in one place. Its purpose is to help users learn how tools work, understand defensive awareness, and organize common workflows from a single project.

<a id="table-of-contents"></a>

<h2>Table of Contents</h2>

* [How To Install And Setup The DedSec Project](#how-to-install-and-setup-the-dedsec-project)
* [Website Help Paths](#website-help-paths)
* [Settings & Configuration](#settings--configuration)
* [Explore The Toolkit](#explore-the-toolkit)
* [Apps](#apps)
* [Developer Base](#developer-base)
* [Network Tools](#network-tools)
* [Personal Information Capture](#personal-information-capture-educational-use-only)
* [Fake Pages](#fake-pages-educational-use-only)
* [Games](#games)
* [Other Tools](#other-tools)
* [No Category](#no-category)
* [Sponsors-Only](#sponsors-only)
* [ButSystem.py (Exclusive)](#butsystempy-exclusive)
* [Contact Us & Credits](#contact-us--credits)
* [Disclaimer & Terms of Use](#disclaimer--terms-of-use)

<a id="how-to-install-and-setup-the-dedsec-project"></a>

<details>
<summary><strong>How To Install And Setup The DedSec Project</strong></summary>

### Requirements

| Component | Minimum Specification |
| :-------- | :-------------------- |
| **Supported system** | Termux on Android, Ubuntu, Kali Linux, or Linux Mint |
| **Storage** | Minimum **6GB** free space |
| **RAM** | Minimum **2GB** |
| **Internet** | Needed for first installation and updates |

> **Installation time:** A complete installation can take approximately **20–50 minutes**, depending on your internet connection and device processor.

> **Storage warning:** The 6GB requirement covers the DedSec Project installation itself. Scripts that save photos, screenshots, videos, recordings, logs, downloads, reports, backups, or other generated files can require additional storage.

### Choose Your Platform

Tap the platform you use to open only its installation steps.

<details>
<summary><strong>Termux (Android)</strong></summary>

#### 1. Install F-Droid

F-Droid is the recommended source for Termux and its add-ons.

- [Download F-Droid](https://f-droid.org/)
- Allow your browser or file manager to install unknown apps if Android asks.
- Open the downloaded F-Droid APK and install it.

#### 2. Install Termux and add-ons

Install from F-Droid:

- [Termux](https://f-droid.org/packages/com.termux/)
- [Termux:API](https://f-droid.org/packages/com.termux.api/)
- [Termux:Styling](https://f-droid.org/packages/com.termux.styling/)

#### 3. Update Termux and install Git

```bash
pkg update -y && pkg upgrade -y && pkg install git nano -y && termux-setup-storage
```

#### 4. Clone DedSec

```bash
git clone https://github.com/dedsec1121fk/DedSec-Project DedSec
```

#### 5. Install DedSec

```bash
cd DedSec && bash Setup.sh
```

#### 6. Launch DedSec later

```bash
cd ~/DedSec && ./Run.sh
```

After the first setup, choose your prompt, menu style and language, then run **Save DedSec Project** so a backup package is created. You can quickly open the English or Greek menu later by typing `e` or `g` in Termux.

</details>

<details>
<summary><strong>Ubuntu</strong></summary>

#### 1. Install requirements

```bash
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip
```

#### 2. Clone DedSec

```bash
git clone https://github.com/dedsec1121fk/DedSec-Project DedSec
```

#### 3. Run setup

```bash
cd DedSec && bash Setup.sh
```

#### 4. Launch DedSec later

```bash
cd ~/DedSec && ./Run.sh
```

`Setup.sh` creates and uses the project-local `.venv`, keeping the distro-managed Python installation separate.

</details>

<details>
<summary><strong>Kali Linux</strong></summary>

#### 1. Install requirements

```bash
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip
```

#### 2. Clone DedSec

```bash
git clone https://github.com/dedsec1121fk/DedSec-Project DedSec
```

#### 3. Run setup

```bash
cd DedSec && bash Setup.sh
```

#### 4. Launch DedSec later

```bash
cd ~/DedSec && ./Run.sh
```

`Setup.sh` uses the project-local `.venv` and keeps the system Python environment separate.

</details>

<details>
<summary><strong>Linux Mint</strong></summary>

#### 1. Install requirements

```bash
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip
```

#### 2. Clone DedSec

```bash
git clone https://github.com/dedsec1121fk/DedSec-Project DedSec
```

#### 3. Run setup

```bash
cd DedSec && bash Setup.sh
```

#### 4. Launch DedSec later

```bash
cd ~/DedSec && ./Run.sh
```

`Setup.sh` creates the project-local `.venv` and does not replace the distro-managed Python installation.

</details>

### Update An Existing Installation

```bash
cd ~/DedSec && git pull && bash Setup.sh
```

To update dependencies without opening the menu:

```bash
cd ~/DedSec && bash Setup.sh --update-only
```

### Important Notes

- Keep an internet connection enabled during the first install.
- If you are already inside the DedSec folder, you do not need to clone the repository again.
- Termux-specific Android utilities remain Android-only; desktop Linux uses the compatibility behavior documented in the project.
- Desktop Linux launches through the project `.venv`; Termux uses its native Python/packages.

</details>

<a id="website-help-paths"></a>

<details>
<summary><strong>Website Help Paths</strong></summary>


This follows the same starter/help path from the website `index.html`, but here the website buttons are written as normal linked text. Each link also shows the exact website path.

**The best path to start is:**

Start with installation, then review the tools and use Assistance when you need setup, compatibility, or troubleshooting help.

- [Guide For Installation](https://ded-sec.space/Pages/guide-for-installation.html) — website path: `Pages/guide-for-installation.html`
- [Learn About The Tools](https://ded-sec.space/Pages/learn-about-the-tools.html) — website path: `Pages/learn-about-the-tools.html`
- [Assistance](https://ded-sec.space/Pages/assistance.html) — website path: `Pages/assistance.html`

Then download our free e-book:

- [Master Termux In 7 Days](https://ded-sec.space/Assets/Master%20Termux%20In%207%20Days%20English.pdf) — website path: `Assets/Master Termux In 7 Days English.pdf`

ButSystem is one of the project’s most distinctive all-in-one systems, built specifically for the DedSec Project ecosystem. Despite that exclusive positioning, the version documented here is available free through the project files and repository, with no separate Store purchase required.:

- [ButSystem.py (Exclusive)](https://ded-sec.space/Pages/butsystem-exclusive.html) — website path: `Pages/butsystem-exclusive.html`

If Termux or DedSec breaks, open Assistance first. If you need anything custom-made or direct help, check our Store.

- [Store](https://ded-sec.space/Pages/store.html) — website path: `Pages/store.html`
- **New paid ebook:** [Faith in the Digital Age](https://ded-sec.space/Pages/product-faith-digital-age.html) — **24.99€**, with separate English and Greek PDF editions. [Buy with Stripe](https://buy.stripe.com/00wdRa3Bi8ig818ffM8Zq0z)
- [Assistance](https://ded-sec.space/Pages/assistance.html) — website path: `Pages/assistance.html`

Check the menu (the three lines at the top right) to find more stuff like assistance, frequently asked questions, our vision, contact ways, etc.

</details>

<a id="settings--configuration"></a>

<details>
<summary><strong>Settings & Configuration</strong></summary>


The DedSec Project includes **Settings.py**, the central control panel and launcher for **DedSec OS**, keeping the toolkit configured, updated, backed up, connected, and usable from either the Termux menus or the browser-native desktop.

### Main Settings Menu Options

### Settings Platform Paths

Settings resolves paths at runtime instead of assuming one device layout:

- **Termux:** Android shared Downloads (`~/storage/downloads` when the storage link is available, otherwise `/storage/emulated/0/Download`) and Termux `bash.bashrc`.
- **Ubuntu:** the XDG Downloads directory (fallback `~/Downloads`) and the active Bash/Zsh startup file.
- **Kali Linux:** the XDG Downloads directory (fallback `~/Downloads`) and `~/.zshrc` when Zsh is active, otherwise `~/.bashrc`.
- **Linux Mint:** the XDG Downloads directory (fallback `~/Downloads`) and the active Bash/Zsh startup file.

The menu uses the same Python interpreter that launched Settings, so desktop auto-start continues to use the project `.venv` instead of silently switching to the system Python. Android/Termux-only utilities stay visible but report that they are not applicable on desktop rather than running incorrect system commands.


- **About:** shows the latest DedSec Project update date, Termux storage usage, DedSec Project size, hardware details, internal storage, processor, RAM, carrier, kernel version, Android version, device model, manufacturer, uptime, battery status, and current Termux user.
- **DedSec Project Update (Source 1):** updates the installed project from the main `dedsec1121fk/DedSec-Project` repository by fetching the newest files and applying the latest version.
- **DedSec Project Update (Source 2):** updates the installed project from the backup `sal-scar/DedSec` repository, useful when the first source is unavailable or when you want the mirror source.
- **Update Packages & Modules:** runs the consolidated `Setup.sh --no-run` dependency routine, which checks local Termux packages and Python modules first, updates installed items, and downloads anything still missing without opening a second menu process.
- **Access Sponsors-Only Scripts:** checks whether GitHub is connected in Termux, asks the user to connect GitHub if needed, verifies sponsor access, and downloads or replaces the local Sponsors-Only folder when access is confirmed. The $3 tier includes the current sponsor scripts, including Login Stealer.py, while the $9 tier includes all $3 scripts plus Widget Maker.py, Kraken Trader.py, and Noob Hacker.py. The $25 Ultimate Supporter tier uses the same full sponsor-script library as $9 and adds the paid ebook benefits described below. If the account does not have access, it returns the user to the settings menu without downloading anything.
- **Save DedSec Project:** creates a DedSec Project backup in the current platform Downloads folder and prints the exact resolved path.
- **Transfer System:** on Termux, creates privacy-filtered Core/Data ZIP archives plus `Install.sh` in `Downloads/Termux Transfer/` for offline migration to another compatible Termux device. On Ubuntu, Kali Linux, and Linux Mint the menu remains available but explains that this Android migration workflow is not applicable and points to **Save DedSec Project** instead. SSH keys, GitHub authentication, credentials, tokens, `.env` files, and detected project secrets are excluded.
- **Change Prompt:** changes the username shown in the Termux prompt, sanitizes unsafe characters, updates `bash.bashrc`, and removes the default MOTD when needed.
- **GitHub Account:** opens a GitHub submenu for connecting with GitHub CLI, disconnecting the account, showing GitHub stats, and syncing the Termux prompt with the connected GitHub username.
- **Termux/System Usage Stats:** scans the local Termux workspace and shows tracked time, files scanned, files created, files edited, files deleted, latest created files, latest edited files, latest deleted files, programming languages used, shell commands found, and most active folders.
- **HTTP Proxy & Tor Utilities:** provides optional no-root routing/privacy controls. It can enable or disable Tor, enable or disable an HTTP proxy, choose a proxy country, refresh and test proxy pools, update the required Proxy/Tor tools, show connection status, and write shell proxy exports so new Termux sessions can reuse the selected route. This is proxy routing for Termux processes, not a full device-wide Android VPN.
- **Change Menu Style:** lets you switch between **List Style**, **Grid Style**, **Choose By Number**, and **DedSec OS**. The selected style is saved so the project opens the same way next time.
- **Menu Auto-Start:** enables or disables automatic DedSec menu startup when Termux opens, depending on whether you want Termux to boot straight into the project menu or stay as a normal shell.
- **Choose Language / Επιλέξτε Γλώσσα:** saves the preferred language in `~/Language.json` and hides or shows the Greek folder depending on whether English or Greek is selected.
- **Credits:** displays the project creator, art artists, legal document credit, and Discord server maintenance credit.
- **Uninstall DedSec Project:** restores backed-up Termux configuration when possible, removes project configuration files, cleans startup changes, and gives the final command needed to remove the project folder safely.
- **Exit:** closes Settings.py and returns you to Termux.

### GitHub Account Submenu

The GitHub section can install or use `gh`, start the official GitHub login flow, save the connected username, disconnect the saved account, and show combined repository stats such as repositories counted, total stars, forks, watchers, commits, and rank. When connected, the prompt can automatically use the GitHub username, and the same connected account is used by **Access Sponsors-Only Scripts** to check private repository access.

### Access Sponsors-Only Scripts

This option is for sponsors who have access to the tier-appropriate private sponsor repository. It first checks whether GitHub is connected. If GitHub is not connected, it asks whether to connect now and follows the same GitHub CLI login flow used by the GitHub stats system. After a successful connection, it checks repository access and downloads the Sponsors-Only scripts into Termux home storage. The $3 tier contains the existing sponsor scripts, including Login Stealer.py. The $9 tier contains every $3 script plus Widget Maker.py, Kraken Trader.py, and Noob Hacker.py. The $25 Ultimate Supporter tier uses the same complete sponsor-script library as $9 and adds the paid ebook benefits described in the Sponsors-Only section. If an older local copy exists, it is replaced only after access is confirmed.

### Termux Usage Stats

The usage stats section builds a local activity snapshot of your Termux workspace. On later scans, it compares changes and reports what was created, edited, or deleted. It also detects programming language usage by file extension, checks shell history commands, lists recent file activity, and highlights active folders.

### HTTP Proxy & Tor Utilities

The network utilities section provides optional no-root controls for Tor and HTTP proxy routing. Tor and the HTTP proxy can be enabled or disabled independently. The proxy side can use a selectable country, refresh/test the proxy pool, remember the working proxy, and update shell exports so new Termux sessions can reuse the selected route. The status screen shows whether Tor and HTTP proxy routing are enabled, whether Tor is running, the selected country, and the active proxy. These controls affect Termux processes that honor the exported proxy variables; they are not a device-wide Android VPN.

### DedSec OS Mode

**DedSec OS** is the browser-native desktop workspace inside Settings.py. It provides a Windows-style Start menu, taskbar, Action Center, desktop shortcuts, movable/resizable/maximizable windows, snap/tile/cascade/task-view controls, full-screen and phone-landscape layouts, themes/personalization, and local session security. File Explorer can browse Termux, the DedSec workspace, and readable phone storage with recursive search, shared Open/Save dialogs, Open With, copy/cut/paste, duplicate, rename, properties, archive actions, and Recycle Bin recovery. Built-in file apps include Notepad; Web Office; Word, Excel, and PowerPoint Explorer with richer editing, undo/redo, find/replace, print/export, and DOCX/XLSX/PPTX/ODT/ODS/ODP/CSV workflows; and PDF Explorer for viewing existing PDFs and creating/printing new documents. The desktop also includes Photo Studio, Video Editor, Media Player, Gallery, Camera, Recorder, Archive Manager, Calendar, Maps, Web Browser, Terminal, Applications, Software Center, Calculator, Clock, Games, My Computer, Control Center, and Help & Troubleshooting with searchable guidance, guided fixes, live diagnostics, and recovery tools. Built-in browser apps do not require X11; legacy X11 programs remain optional. Security includes lock/login, password recovery through three security questions, and optional authenticator-style 2FA, while project/menu controls remain available from Settings inside the desktop.

### First-Time Setup Focus

After installation, the most important settings are:

1. choose your preferred language
2. choose your menu style
3. customize the prompt if you want
4. run **Save DedSec Project** on your first run, then use it again whenever you want to refresh your backup
5. connect GitHub only if you want GitHub stats, prompt syncing, or Sponsors-Only access
6. enable or disable menu auto-start depending on how you use Termux
7. use **Update Packages & Modules** when dependencies need refreshing
8. use **HTTP Proxy & Tor Utilities** only when you want those optional network controls

### Save Reminder

`Setup.sh` installs and verifies the project dependencies but does not create a backup automatically. Use **Save DedSec Project** from Settings on your first run and whenever you want to refresh the backup. Termux uses the Android Downloads folder; Ubuntu, Kali Linux, and Linux Mint use the desktop user Downloads directory (including XDG-customized Downloads paths). A save may take a while depending on your internet connection, and the terminal may stay blank until it is ready.

</details>

<a id="explore-the-toolkit"></a>

<details>
<summary><strong>Explore The Toolkit</strong></summary>


This page is the map of the project: what each tool does, why it exists, and what real problem pushed me to build it. Start with the list, follow what catches your eye, and let the tools explain the project by themselves.

> **CRITICAL NOTICE:** The following scripts are included for **educational and defensive purposes only**. Their role is to help users understand how tools, lures, and simulations work so they can improve awareness, testing discipline, and self-protection in controlled environments.

### Toolkit Summary

- **Developer Base:** 13 tools
- **Network Tools:** 10 tools
- **Other Tools:** 5 tools
- **Games:** 6 tools
- **Personal Information Capture:** 17 tools
- **Social Media / Fake Pages:** 25 tools
- **No Category:** 4 tools
- **Sponsors-Only:** 6 tools in the $3 tier / 9 tools in the $9 and $25 tiers; the $25 Ultimate tier also includes the ebook benefits listed below

**Total listed on tools page:** 89 tools

<a id="apps"></a>

<h2>Apps</h2>

[Complete Apps catalog](Apps/README.md#english)

Download these files directly from DedSec-Project. Compatibility varies by device, and some apps support only part of the original script’s functionality. The launcher uses a preview signing certificate.

[Release](https://github.com/dedsec1121fk/DedSec-Project/releases/tag/apps-v3.3.140-test-51932764743) · [SHA-256](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/SHA256SUMS.txt)



[ARM64 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARM64.apk) · [ARMv7 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARMv7.apk) · [DedSec Terminal](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Terminal-0.1.apk) · [Portable Linux](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSecDesktop-Linux.tar.gz) · [Linux runtime](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-desktop-runtime_0.2.6_amd64.deb) · [Linux launcher](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-desktop_0.2.6_all.deb) · [Test coverage](https://github.com/dedsec1121fk/DedSec-Project/blob/main/Apps/Release-Notes/3.3.140-tests.md)

Signed preview for Android 8 and later. Choose ARM64 for 64-bit ARM Android or ARMv7 for 32-bit ARM Android. Check the operating system, even on a 64-bit phone. If Android reports an invalid package, compare the file size and SHA-256, check free space and make sure the installed app uses the same signing certificate. Back up your data before reinstalling.

Open Launcher Settings → Screen time and app pauses to pause launches for 15, 30 or 60 minutes or until midnight. Daily limits on installed apps use Android usage access. These controls cover launches through DedSec only. Running apps stay open. Termux Family is still available.

#### Android

[Launcher 3.3.140 release notes](https://github.com/dedsec1121fk/DedSec-Project/releases/tag/apps-v3.3.140-test-51932764743) · Signed ARM preview. [Optional F-Droid APKs](https://github.com/dedsec1121fk/DedSec-Project/tree/main/Apps/F-Droid) include Fennec, Thunderbird, HeliBoard, Unstoppable Wallet and five Termux packages.

Long-press a widget to move it. Drag one of the handles to resize it.

**Missing the Unstoppable Wallet shortcut?** Choose **Settings → Reset icon positions**. This resets icon positions and restores the shortcut in Favorites, Pre-Installed Apps and F-Droid Apps. It keeps your other favorites and folders. **Reset Home and drawer** also restores the shortcut, rebuilds the layout and makes hidden apps visible again. Neither option installs the wallet.

CELL shows download and upload rates in bytes per second. The five Termux shortcuts share **Termux Family**. **F-Droid Apps** contains F-Droid, Thunderbird, HeliBoard and Unstoppable Wallet. The wallet is an optional shortcut. Tap it to install from the repository or F-Droid, or choose **Uninstall** to remove the shortcut.

The launcher checks for updates on Sunday at 00:00 local time and retries missed checks. Choose Download, No or Later separately for the launcher, offline website and Save DedSec Project. Later reminds you in about 24 hours. Review pending downloads in Settings if notifications are off. Installing an APK still needs confirmation. Fennec, ButSystem and File Explorer stay outside the default folders. Uninstall on a gray icon removes the shortcut after confirmation. Restore it in launcher settings. If a standalone app has a different signature, back up your data before changing versions.

<details>
<summary>DedSec Launcher</summary>

**What It Helps With** — Customize your home screen, organize apps and download only the optional apps you choose.

**Description** — For 64-bit ARM Android 8+. Set app pauses, change the clock and date, or open DedSec Terminal from DedSec Tools. Linux can resume the last saved session offline.

**Platform Support** — Android — APK

**Version** — 3.3.140 — ARM64

**Download** — [DedSec-Launcher-3.3.140-ARM64.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARM64.apk) · [ZIP](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARM64.zip)

**SHA-256** — `a64d1d95f51503a18aa2e4dd03b2fb708452999f6831e8fc6000bbf7e21ff83a`

</details>

<details>
<summary>DedSec Launcher · ARMv7</summary>

Customize your home screen, organize apps and download only the optional apps you choose.

Choose this build for 32-bit ARM Android 8+ (armeabi-v7a), including phones with a 64-bit processor running a 32-bit system.

Android · 3.3.140 · [DedSec-Launcher-3.3.140-ARMv7.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARMv7.apk)

**SHA-256** — `a9fae20f7ea75264f29bdf62b0d82d104a12315f4744b5757868d206e9786621`

</details>

<details>
<summary>DedSec Terminal</summary>

Run local Android shell commands and compatible scripts without root.

A line-mode Android shell with session history, a clock widget, a compact window and a custom background. Termux and its plugins remain available separately. No Termux package manager or interactive TTY.

Android · 0.1 · [DedSec-Terminal-0.1.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Terminal-0.1.apk)

**SHA-256** — `baf3f271f65cacb246b7406337d1f65d2b9d16377582515c29702c58e812e2d6`

</details>

<details>
<summary>File Explorer</summary>

**What It Helps With** — Find, copy, move and organize files on Android.

**Description** — Create ZIP and 7z archives, browse and extract selected entries, and test TAR, GZIP, XZ and BZIP2 files without writing extracted files.

**Platform Support** — Android — APK

**Version** — 1.29

**Download** — [File-Explorer-1.29.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/File-Explorer-1.29.apk)

**SHA-256** — `5ed98dd0cdeaf7d53fba735289c0e09066b8e129e4b1be4350396680cb2ad5aa`

</details>

<details>
<summary>Android Savior</summary>

**What It Helps With** — Verify a backup before moving your files to another device.

**Description** — Back up selected files and folders, verify SHA-256 checksums and follow restore progress. Extraction uses a separate folder. APK installation remains manual. Ordinary backup ZIPs are unencrypted.

**Platform Support** — Android — APK

**Version** — 0.5

**Download** — [Android-Savior-0.5.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/Android-Savior-0.5.apk)

**SHA-256** — `989db2f7265f67ef801bad292182fc29c489b8a7eaf9ecf1e2d693c807254a7b`

</details>

<details>
<summary>DedSec Scripts Reader</summary>

**What It Helps With** — Keep reference material readable on a small screen.

**Description** — Read the included reference pages offline. Pinch to zoom or use the system font size. The reader blocks network requests.

**Platform Support** — Android — APK

**Version** — 1.3

**Download** — [DedSec-Scripts-Reader-1.3.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Scripts-Reader-1.3.apk)

**SHA-256** — `39d644fea7396b33b8408d594deb881eeb41ce550398c9818b0f3153f7d9d6d6`

</details>

<details>
<summary>Anti-Virus</summary>

**What It Helps With** — See what was reviewed, skipped or flagged during a scan.

**Description** — Review visible app permissions and selected files locally. The progress indicator shows which file is being checked. Findings are indicators for review and cannot confirm that a device is malware-free.

**Platform Support** — Android — APK

**Version** — 0.2

**Download** — [Anti-Virus-0.2.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/Anti-Virus-0.2.apk)

**SHA-256** — `54dd1d2a27575f3fddaf229678b5acc978b6134ed13fa2b689d975ca35347b68`

</details>

<details>
<summary>ButSystem</summary>

**What It Helps With:** Organize a local workspace and access its web tools without relying on an external workspace service.

**Description:** A local-first workspace for organizing content and using the project's integrated web utilities.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [ButSystem.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/ButSystem.apk)

**SHA-256:** `f2d812f95ddfda646870bde85da53058839413afe43c23952e9fc127fbf7bb84`

</details>

<details>
<summary>Connections</summary>

**What It Helps With:** Communicate and share files within a self-hosted, authorized workspace.

**Description:** Local communication and file-sharing interface based on the Connections project. Use only with consenting participants and authorized networks.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [Connections.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/Connections.apk)

**SHA-256:** `5bfd5fb3ba931ccf4a8c24ade187cf3d2062e13520079a47a552bd03bf1f247f`

</details>

<details>
<summary>Dead Man's Switch</summary>

**What It Helps With:** Prepare a configured fallback workflow for missed check-ins.

**Description:** A local helper for user-configured emergency workflows and trusted-contact arrangements. Requires careful configuration and testing; not a certified emergency service.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DeadMansSwitch.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DeadMansSwitch.apk)

**SHA-256:** `ac7f80d0d4bfb757b8e0e4daab1ddad416749977919ae8f80a184a414a5abf3f`

</details>

<details>
<summary>DedSec's Server</summary>

**What It Helps With:** Organize and share files through a local server you control.

**Description:** Local server and file-management utilities based on the original project. Use access controls and only share files you are authorized to distribute.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DedSecsServer.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSecsServer.apk)

**SHA-256:** `2bb35a02c60f5569a3d2afc444394e283543e26441c9e4ecc42088e35577bb86`

</details>

<details>
<summary>Devices Finder</summary>

**What It Helps With:** Identify devices on a local network you own or are authorized to inspect.

**Description:** Local network discovery and device identification to help understand the equipment connected to an authorized network.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DevicesFinder.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DevicesFinder.apk)

**SHA-256:** `cc1cb9136729bda68271593ac2897059eb7d6ce8f8e1381661281c31b6f571ea`

</details>

<details>
<summary>Digital Footprint Finder</summary>

**What It Helps With:** Organize public-source research and evidence in an authorized investigation.

**Description:** Public-source research utilities for reviewing publicly available information. Respect privacy, applicable law and permission boundaries.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DigitalFootprintFinder.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DigitalFootprintFinder.apk)

**SHA-256:** `21f94d7ec37640ca4a445a7b2747b953f96858987beb5807374e838b9355baf8`

</details>

<details>
<summary>Simple Websites Creator</summary>

**What It Helps With:** Create a simple website and preview its layout locally.

**Description:** Guided HTML authoring and local preview for personal websites, portfolios and other legitimate projects.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [SimpleWebsitesCreator.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/SimpleWebsitesCreator.apk)

**SHA-256:** `bcd947fefca900032a3d85cd90c5faac819ba2378aac6404bc2e292bd0a804bd`

</details>

<details>
<summary>DedSec's Network</summary>

**What It Helps With:** Perform routine diagnostics on authorized networks.

**Description:** Network and connectivity diagnostics for understanding network behavior. Use exclusively on systems you own or have permission to test.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [DedSecsNetwork-debug.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSecsNetwork-debug.apk)

**SHA-256:** `45e0c296cbf0877fe8b80180d42a50b29db57f7e342ef9507756391c2fb1676d`

</details>

<details>
<summary>Phone Specs</summary>

**What It Helps With:** Check the phone's hardware and operating-system information.

**Description:** Offline device information viewer for reviewing available hardware and OS properties.

**Platform Support:** Android — APK

**Version:** Earlier standalone release

**Download:** [PhoneSpecs-debug.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/PhoneSpecs-debug.apk)

**SHA-256:** `fd555ec3caa99f8cc7633b214867f82b528952e32218f9167e487c943fa38999`

</details>

<details>
<summary>ButSystem v1.0.0 — Legacy Universal APK</summary>

**Description:** The existing older APK was moved unchanged into Apps. It is not part of the current release.

[Download legacy APK](https://github.com/dedsec1121fk/DedSec-Project/raw/refs/heads/main/Apps/Android/Legacy/ButSystem-v1.0.0-universal.apk)

</details>

#### Linux

Individual DEB packages require the matching 0.2.6 amd64 runtime. The portable archive is available separately.

<details>
<summary>DedSec Desktop — portable</summary>

**What It Helps With:** Run the Linux desktop suite from one downloadable archive.

**Description:** Extract the portable amd64 suite to open 14 PC tools including Transfer, Savior Backup, Offline Survival and the script reader.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [DedSecDesktop-Linux.tar.gz](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSecDesktop-Linux.tar.gz)

**SHA-256:** `de498224271d927849490cd46a2dfaf18d9e01f960ad5beaa631d46417128fef`

</details>

<details>
<summary>Shared amd64 runtime</summary>

**What It Helps With:** Provide the shared components required by the individual Linux applications.

**Description:** Common runtime dependency for the 0.2.6 DEB packages. Install alongside the desired app packages; this is not a standalone user application.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-desktop-runtime_0.2.6_amd64.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-desktop-runtime_0.2.6_amd64.deb)

**SHA-256:** `b93fbf774adb2184fea5e8ce7345935c31847492c2cee0e6386d111f713008cf`

</details>

<details>
<summary>DedSec Desktop launcher</summary>

**What It Helps With:** Open the Linux tools from one desktop interface.

**Description:** Desktop entry point for the DedSec Linux suite. Requires the matching shared amd64 runtime.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-desktop_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-desktop_0.2.6_all.deb)

**SHA-256:** `da36576c9498013cd072d7c5ba8031c6ffc967890cc38ebeec812f7d8ce688cb`

</details>

<details>
<summary>DedSec's Network</summary>

**What It Helps With:** Perform routine diagnostics on authorized networks.

**Description:** Network and connectivity diagnostics for understanding network behavior. Use exclusively on systems you own or have permission to test.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-network_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-network_0.2.6_all.deb)

**SHA-256:** `720b146cd610a59d55803be6c7744a765d467cd6955cb389a7a8e53d1237b708`

</details>

<details>
<summary>ButSystem</summary>

**What It Helps With:** Organize a local workspace and access its web tools without relying on an external workspace service.

**Description:** A local-first workspace for organizing content and using the project's integrated web utilities.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-butsystem_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-butsystem_0.2.6_all.deb)

**SHA-256:** `394a457ff48b31379da1244369ecaf2e67185f239dd4a0365e3bd4a4e4f92010`

</details>

<details>
<summary>Connections</summary>

**What It Helps With:** Communicate and share files within a self-hosted, authorized workspace.

**Description:** Local communication and file-sharing interface based on the Connections project. Use only with consenting participants and authorized networks.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-connections_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-connections_0.2.6_all.deb)

**SHA-256:** `f4f0fb55d91899005d9e054bc0bfc96ecab7b7c01a130ab4b30e5c0b3a226cbd`

</details>

<details>
<summary>Dead Man's Switch</summary>

**What It Helps With:** Prepare a configured fallback workflow for missed check-ins.

**Description:** A local helper for user-configured emergency workflows and trusted-contact arrangements. Requires careful configuration and testing; not a certified emergency service.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-deadmansswitch_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-deadmansswitch_0.2.6_all.deb)

**SHA-256:** `bdf832cd0a54b352b19dc3c180a813119e37b336adbcbf17a2209a10cd05cd02`

</details>

<details>
<summary>DedSec's Server</summary>

**What It Helps With:** Organize and share files through a local server you control.

**Description:** Local server and file-management utilities based on the original project. Use access controls and only share files you are authorized to distribute.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-server_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-server_0.2.6_all.deb)

**SHA-256:** `a7b8cc25f0d5b0645b029a605f1dc2168cfe659a806249076d1ac22d540c6e59`

</details>

<details>
<summary>Devices Finder</summary>

**What It Helps With:** Identify devices on a local network you own or are authorized to inspect.

**Description:** Local network discovery and device identification to help understand the equipment connected to an authorized network.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-devices_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-devices_0.2.6_all.deb)

**SHA-256:** `506ca405b51ba43a088e7739f2aaf3bce77a53f909ca5aaebd5c4cf2f157b17f`

</details>

<details>
<summary>Digital Footprint Finder</summary>

**What It Helps With:** Organize public-source research and evidence in an authorized investigation.

**Description:** Public-source research utilities for reviewing publicly available information. Respect privacy, applicable law and permission boundaries.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-footprint_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-footprint_0.2.6_all.deb)

**SHA-256:** `267795e1d1074b0de72402df6dd5512f0f3bc5c868ba559480d8198e2bbb79e5`

</details>

<details>
<summary>Simple Websites Creator</summary>

**What It Helps With:** Create a simple website and preview its layout locally.

**Description:** Guided HTML authoring and local preview for personal websites, portfolios and other legitimate projects.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-webcreator_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-webcreator_0.2.6_all.deb)

**SHA-256:** `c06638c5c1c83dbcbfc0233158360aeb33e933ae320950c82ba2cb1d9f172634`

</details>

<details>
<summary>PC Specs</summary>

**What It Helps With:** Review computer hardware and operating-system information.

**Description:** View PC hardware details, identify common file formats and calculate SHA-256 locally.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-phonespecs_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-phonespecs_0.2.6_all.deb)

**SHA-256:** `620c0b7067cde67d36eb02b137a4b442baf935970bf66a33711421a7112a0fae`

</details>

<details>
<summary>FK Assistant</summary>

**What It Helps With:** Access the desktop suite's assistant interface.

**Description:** Local assistant interface for interacting with the DedSec desktop environment; do not assume full voice-assistant parity.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-fk_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-fk_0.2.6_all.deb)

**SHA-256:** `3f940e8ed8d2261bdbcaf3145f8cd1e80be5dd84710d6ce2611d3bdb7dd77c43`

</details>

<details>
<summary>DedSec Transfer</summary>

**What It Helps With:** Transfer files between authorized devices.

**Description:** File-transfer utility for sharing files between devices under the user's control or with the recipient's permission.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-transfer_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-transfer_0.2.6_all.deb)

**SHA-256:** `36596b076547d312ae4681962a8a92db90bada8cea07cf36f25523411aa79c1d`

</details>

<details>
<summary>Offline Survival Project</summary>

**What It Helps With:** Consult offline reference information when internet access is unavailable.

**Description:** Bilingual offline knowledge database and local Command Center with navigation and search. Reference material is not a substitute for professional emergency guidance.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-survival_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-survival_0.2.6_all.deb)

**SHA-256:** `95003d7a120d2a65f9c9282e88f73e29eb5900f8bfc653f742748421d364cfc2`

</details>

<details>
<summary>DedSec Scripts Reader</summary>

**What It Helps With:** Study DedSec script code and explanations on Linux.

**Description:** Desktop reader for the DedSec script catalogue and available offline source editions. Requires the matching 0.2.6 runtime.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-reader_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-reader_0.2.6_all.deb)

**SHA-256:** `cefee9bb1a9a3a2bac9dddac667612dba6fc8cb5821a015a03bbb2e0443ef669`

</details>

<details>
<summary>Savior Backup</summary>

**What It Helps With:** Verify or restore portable backups and prepare repeatable backup jobs.

**Description:** Desktop interface for portable backup operations and backup workflows. Requires the matching 0.2.6 runtime.

**Platform Support:** Linux amd64

**Version:** 0.2.6

**Download:** [dedsec-savior_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-savior_0.2.6_all.deb)

**SHA-256:** `79156da1d9d3ffffb54e0ecea03320b5090f605e21277a47fa50fbe4842af404`

</details>

---
<a id="developer-base"></a>

<h2>Developer Base</h2>


<details>
<summary>File Converter</summary>




**What It Helps With:** Converting images, documents, audio, video, and archives directly on Android when moving the job to a desktop would slow you down.

**Description:** A powerful file converter supporting 40+ formats. Organizes Downloads. Advanced interactive file converter for Termux using curses interface. Supports 40 different file formats across images, documents, audio, video, and archives. Features automatic dependency installation, organized folder structure, and comprehensive conversion capabilities. Built for Termux with clear prompts and organized outputs.

**Save Location:** `Converted files are saved under /storage/emulated/0/Download/File Converter/, inside format folders such as JPG, PNG, PDF, MP3, MP4, ZIP, TXT, and others.`

**Platform Save Paths:**
- **Termux:** `Converted files are saved under /storage/emulated/0/Download/File Converter/, inside format folders such as JPG, PNG, PDF, MP3, MP4, ZIP, TXT, and others.`
- **Ubuntu:** `Converted files are saved under ~/Downloads/File Converter/, inside format folders such as JPG, PNG, PDF, MP3, MP4, ZIP, TXT, and others.`
- **Kali Linux:** `Converted files are saved under ~/Downloads/File Converter/, inside format folders such as JPG, PNG, PDF, MP3, MP4, ZIP, TXT, and others.`
- **Linux Mint:** `Converted files are saved under ~/Downloads/File Converter/, inside format folders such as JPG, PNG, PDF, MP3, MP4, ZIP, TXT, and others.`


</details>

<details>
<summary>File Type Checker</summary>




**What It Helps With:** Identifying what a file really is and checking suspicious characteristics before you trust or open it.

**Description:** Advanced file analysis and security scanner that detects file types, extracts metadata, calculates cryptographic hashes, and identifies potential threats. Features magic byte detection, entropy analysis, steganography detection, virus scanning via VirusTotal API, and automatic quarantine of suspicious files. Supports analysis of files up to 50GB. Built for Termux with clear prompts and organized outputs.

**Save Location:** `Files are scanned in /sdcard/Download/File Type Checker/ on Termux, or ~/Downloads/File Type Checker/ outside Termux. Quarantined files stay in the same folder and are renamed with the .dangerous suffix.`

**Platform Save Paths:**
- **Termux:** `Files are scanned in /sdcard/Download/File Type Checker/ on Termux, or ~/Downloads/File Type Checker/ outside Termux. Quarantined files stay in the same folder and are renamed with the .dangerous suffix.`
- **Ubuntu:** `Files are scanned in ~/Downloads/File Type Checker/ on Termux, or ~/Downloads/File Type Checker/ outside Termux. Quarantined files stay in the same folder and are renamed with the .dangerous suffix.`
- **Kali Linux:** `Files are scanned in ~/Downloads/File Type Checker/ on Termux, or ~/Downloads/File Type Checker/ outside Termux. Quarantined files stay in the same folder and are renamed with the .dangerous suffix.`
- **Linux Mint:** `Files are scanned in ~/Downloads/File Type Checker/ on Termux, or ~/Downloads/File Type Checker/ outside Termux. Quarantined files stay in the same folder and are renamed with the .dangerous suffix.`


</details>

<details>
<summary>Mobile Desktop</summary>




**What It Helps With:** Running a Linux desktop-style environment from Termux without root when terminal-only apps are not enough.

**Description:** Termux Linux Desktop Manager (no root): sets up a proot-distro desktop environment with VNC/X11 options and a built-in program manager for install/update/remove. Built for Termux with clear prompts and organized outputs.

**Save Location:** `Manager settings are stored in ~/.termux_linux_vnc_manager/config.json. Generated launchers are installed in $PREFIX/bin/ as vnc-<system>. The Linux distributions themselves are managed by proot-distro.`

**Platform Save Paths:**
- **Termux:** `Manager settings are stored in ~/.termux_linux_vnc_manager/config.json. Generated launchers are installed in $PREFIX/bin/ as vnc-<system>. The Linux distributions themselves are managed by proot-distro.`
- **Ubuntu:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Kali Linux:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Linux Mint:** `Not applicable — this utility manages Android/Termux-specific features.`


</details>

<details>
<summary>Android Savior</summary>

[Android Savior.py](Scripts/Developer%20Base/Android%20Savior.py) · v0.5

In Termux, use `backup` for selected files, `verify` to check the archive and `restore` to extract it into a new folder. Ordinary ZIP files are unencrypted. Keep credentials separate.

```sh
python "Android Savior.py" --help
```

</details>

<details>
<summary>Mobile Developer Setup</summary>




**What It Helps With:** Preparing a repeatable phone-first development environment instead of installing and configuring every dependency manually.

**Description:** Builds and manages a broad phone-first developer environment in Termux. It refreshes and upgrades Termux packages; installs core and additional developer packages, TUR packages such as MongoDB, Python developer tools, and global npm tools; configures Zsh with Oh My Zsh, plugins, aliases, history/completion behavior, a custom prompt name, and Powerlevel10k; configures Termux UI files; installs the official NvChad starter configuration for Neovim; and includes dedicated install, update, repair, backup, restore, removal, information, prompt, and Powerlevel10k controls. It also patches supported Android-specific integrations such as LocalTunnel URL opening when applicable.

**Save Location:** `State, logs, and backup archives are stored under ~/.mobile-dev-setup/; managed helper/tool files use ~/.mobile-dev-setup-tools/; Zsh/Oh My Zsh and plugin configuration is stored in the user's Termux home; Termux appearance files are stored in ~/.termux/; and the managed Neovim/NvChad configuration is stored under ~/.config/nvim/.`

**Platform Save Paths:**
- **Termux:** `State, logs, and backup archives are stored under ~/.mobile-dev-setup/; managed helper/tool files use ~/.mobile-dev-setup-tools/; Zsh/Oh My Zsh and plugin configuration is stored in the user's Termux home; Termux appearance files are stored in ~/.termux/; and the managed Neovim/NvChad configuration is stored under ~/.config/nvim/.`
- **Ubuntu:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Kali Linux:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Linux Mint:** `Not applicable — this utility manages Android/Termux-specific features.`


</details>

<details>
<summary>Simple Websites Creator</summary>




**What It Helps With:** Building simple websites from a phone when you want a guided starting structure instead of creating every file by hand.

**Description:** A comprehensive website builder that creates responsive HTML websites with customizable layouts, colors, fonts, and SEO settings. Features include multiple hosting guides, real-time preview, mobile-friendly designs, and professional templates. Perfect for creating portfolios, business sites, or personal blogs directly from your terminal. Built for Termux with clear prompts and organized outputs.

**Save Location:** `Created websites are saved in /storage/emulated/0/Download/Websites/.`

**Platform Save Paths:**
- **Termux:** `Created websites are saved in /storage/emulated/0/Download/Websites/.`
- **Ubuntu:** `Created websites are saved in ~/Downloads/Websites/.`
- **Kali Linux:** `Created websites are saved in ~/Downloads/Websites/.`
- **Linux Mint:** `Created websites are saved in ~/Downloads/Websites/.`


</details>

<details>
<summary>Smart Notes</summary>




**What It Helps With:** Keeping technical notes, ideas, commands, and project information organized while working from a phone.

**Description:** Terminal note-taking app with reminders. Advanced note-taking application with reminder functionality, featuring both TUI (Text User Interface) and CLI support. Includes sophisticated reminder system with due dates, automatic command execution, external editor integration, and comprehensive note organization capabilities. Built for Termux with clear prompts and organized outputs.

**Save Location:** `Notes: ~/.smart_notes.json | Settings: ~/.smart_notes_config.json | Error log: ~/.smart_notes_error.log.`

**Platform Save Paths:**
- **Termux:** `Notes: ~/.smart_notes.json | Settings: ~/.smart_notes_config.json | Error log: ~/.smart_notes_error.log.`
- **Ubuntu:** `Notes: ~/.smart_notes.json | Settings: ~/.smart_notes_config.json | Error log: ~/.smart_notes_error.log.`
- **Kali Linux:** `Notes: ~/.smart_notes.json | Settings: ~/.smart_notes_config.json | Error log: ~/.smart_notes_error.log.`
- **Linux Mint:** `Notes: ~/.smart_notes.json | Settings: ~/.smart_notes_config.json | Error log: ~/.smart_notes_error.log.`


</details>

<details>
<summary>Dead Man's Switch</summary>




**What It Helps With:** Preparing a user-confirmed emergency fallback workflow with trusted contacts, status files, and optional device data when a planned check-in does not happen.

**Description:** Termux emergency/SOS helper built around the I Need Help mode. After first-time setup and clear user confirmations, it can make the dead-mans-switch GitHub repository public, generate a GitHub Pages emergency website, upload organized emergency files, capture available camera photos, microphone recordings, and location updates at adjustable intervals through Termux:API permissions, and send SMS alerts with the website/repository link to configured trusted contacts. It also includes create/update uploads, overwrite sync, visibility controls, legacy repository migration, previous-history backups, logs, and a kill/cleanup option.

**Save Location:** `Main local folder: ~/storage/downloads/Dead Man's Switch/ (normally the phone Download folder; fallback /storage/emulated/0/Download/Dead Man's Switch/). Settings: ~/.dead_switch_settings.json. Logs and previous repository backups are stored inside the main folder under Logs/ and History/.`

**Platform Save Paths:**
- **Termux:** `Main local folder: ~/storage/downloads/Dead Man's Switch/ (normally the phone Download folder; fallback /storage/emulated/0/Download/Dead Man's Switch/). Settings: ~/.dead_switch_settings.json. Logs and previous repository backups are stored inside the main folder under Logs/ and History/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Tree Explorer</summary>




**What It Helps With:** Understanding large folder and project structures quickly so you can find the file or directory you actually need.

**Description:** File-system explorer for Termux: browse folders, search files, find duplicates by hash, and clean empty directories with safe prompts. Built for Termux with clear prompts and organized outputs.

**Save Location:** `Tree Explorer does not create a default results folder. Exports are written only to the path you choose with --export FILE or through the interactive export prompt. Installing the command copies it to $PREFIX/bin/supertree by default.`

**Platform Save Paths:**
- **Termux:** `Tree Explorer does not create a default results folder. Exports are written only to the path you choose with --export FILE or through the interactive export prompt. Installing the command copies it to $PREFIX/bin/supertree by default.`
- **Ubuntu:** `Tree Explorer does not create a default results folder. Exports are written only to the path you choose with --export FILE or through the interactive export prompt. Installing the command copies it to $PREFIX/bin/supertree by default.`
- **Kali Linux:** `Tree Explorer does not create a default results folder. Exports are written only to the path you choose with --export FILE or through the interactive export prompt. Installing the command copies it to $PREFIX/bin/supertree by default.`
- **Linux Mint:** `Tree Explorer does not create a default results folder. Exports are written only to the path you choose with --export FILE or through the interactive export prompt. Installing the command copies it to $PREFIX/bin/supertree by default.`


</details>

<details>
<summary>Devices Finder</summary>




**What It Helps With:** Discovering and classifying devices on a local network you own or are authorized to inspect, without requiring root.

**Description:** Local-network device discovery tool for Termux that works without root. Separates live-host discovery from service scanning to reduce false positives, classifies devices using ports, banners, hostnames, and vendor hints, includes interactive scan profiles and type filters, and can optionally enrich results with mDNS, UPnP, SNMP, and NetBIOS clues. Exports JSON, TXT, CSV, and HTML reports. Built for Termux with clear prompts and organized outputs.

**Save Location:** `Reports are saved in ~/storage/downloads/Devices Finder/ as devices_scan_<timestamp>.json, .txt, .csv, and .html. Fallbacks are ~/downloads/Devices Finder/ and then ./Devices Finder Output/.`

**Platform Save Paths:**
- **Termux:** `Reports are saved in ~/storage/downloads/Devices Finder/ as devices_scan_<timestamp>.json, .txt, .csv, and .html. Fallbacks are ~/downloads/Devices Finder/ and then ./Devices Finder Output/.`
- **Ubuntu:** `Reports are saved in ~/Downloads/Devices Finder/ as devices_scan_<timestamp>.json, .txt, .csv, and .html. Fallbacks are ~/downloads/Devices Finder/ and then ./Devices Finder Output/.`
- **Kali Linux:** `Reports are saved in ~/Downloads/Devices Finder/ as devices_scan_<timestamp>.json, .txt, .csv, and .html. Fallbacks are ~/downloads/Devices Finder/ and then ./Devices Finder Output/.`
- **Linux Mint:** `Reports are saved in ~/Downloads/Devices Finder/ as devices_scan_<timestamp>.json, .txt, .csv, and .html. Fallbacks are ~/downloads/Devices Finder/ and then ./Devices Finder Output/.`


</details>

<details>
<summary>Free Internet</summary>




**What It Helps With:** Keeping browsing, saved pages, search, screenshots, and private vault data organized in one local-first Termux workflow.

**Description:** Local-first browser and secure vault for Termux. It combines multiple search engines, bookmarks, history, saved pages, ad/tracker cleanup, Lite mode, country-based proxy routing with smart/strict/direct modes, optional Tor support, encrypted vault entries powered by OpenSSL, and a built-in full-page website screenshot tool. Built for Termux with clear prompts and organized outputs.

**Save Location:** `On Termux, all data is stored in ~/Free Internet/; outside Termux it uses ~/.free_internet/. Browser data is in browser/, saved pages in browser/saved/, screenshots in Tools/screenshots/, and the encrypted vault database in vault/vault.db.`

**Platform Save Paths:**
- **Termux:** `On Termux, all data is stored in ~/Free Internet/; outside Termux it uses ~/.free_internet/. Browser data is in browser/, saved pages in browser/saved/, screenshots in Tools/screenshots/, and the encrypted vault database in vault/vault.db.`
- **Ubuntu:** `On Termux, all data is stored in ~/Free Internet/; outside Termux it uses ~/.free_internet/. Browser data is in browser/, saved pages in browser/saved/, screenshots in Tools/screenshots/, and the encrypted vault database in vault/vault.db.`
- **Kali Linux:** `On Termux, all data is stored in ~/Free Internet/; outside Termux it uses ~/.free_internet/. Browser data is in browser/, saved pages in browser/saved/, screenshots in Tools/screenshots/, and the encrypted vault database in vault/vault.db.`
- **Linux Mint:** `On Termux, all data is stored in ~/Free Internet/; outside Termux it uses ~/.free_internet/. Browser data is in browser/, saved pages in browser/saved/, screenshots in Tools/screenshots/, and the encrypted vault database in vault/vault.db.`


</details>


<details>
<summary>DedSec's Server</summary>




**What It Helps With:** Sharing and managing large files from Termux through a controlled local/self-hosted server instead of relying on a third-party file host.

**Description:** Multi-server file hosting and management platform for Termux. It creates separate named server profiles with open guest access or administrator-only protection, multiple administrator accounts, uploads up to 30 GB with live chunked progress, folder creation and ZIP downloads, file moves, renames and deletions, categories, search, filters, sorting, details, comments, user sessions, and complete activity and security logs. Each server starts localhost and local-network access and automatically attempts to generate Cloudflare and Tor links. It also includes light and dark themes, separate English and Greek editions, confirmation prompts for changes, rate limiting, CSRF protection, storage-safety checks, and automatic dependency setup. Built for Termux with clear controls and organized storage.

**Save Location:** `All data is stored under ~/DedSec's Server/. The English and Greek editions use separate English/ and Greek/ folders. Server files are stored in <edition>/Servers/<server-id>/, configuration in <edition>/Config/config.json, temporary session data in <edition>/Runtime/, comments in <edition>/Comments/, and each server's audit logs in its hidden .dedsec-server/logs/ folder.`

**Platform Save Paths:**
- **Termux:** `All data is stored under ~/DedSec's Server/. The English and Greek editions use separate English/ and Greek/ folders. Server files are stored in <edition>/Servers/<server-id>/, configuration in <edition>/Config/config.json, temporary session data in <edition>/Runtime/, comments in <edition>/Comments/, and each server's audit logs in its hidden .dedsec-server/logs/ folder.`
- **Ubuntu:** `All data is stored under ~/DedSec's Server/. The English and Greek editions use separate English/ and Greek/ folders. Server files are stored in <edition>/Servers/<server-id>/, configuration in <edition>/Config/config.json, temporary session data in <edition>/Runtime/, comments in <edition>/Comments/, and each server's audit logs in its hidden .dedsec-server/logs/ folder.`
- **Kali Linux:** `All data is stored under ~/DedSec's Server/. The English and Greek editions use separate English/ and Greek/ folders. Server files are stored in <edition>/Servers/<server-id>/, configuration in <edition>/Config/config.json, temporary session data in <edition>/Runtime/, comments in <edition>/Comments/, and each server's audit logs in its hidden .dedsec-server/logs/ folder.`
- **Linux Mint:** `All data is stored under ~/DedSec's Server/. The English and Greek editions use separate English/ and Greek/ folders. Server files are stored in <edition>/Servers/<server-id>/, configuration in <edition>/Config/config.json, temporary session data in <edition>/Runtime/, comments in <edition>/Comments/, and each server's audit logs in its hidden .dedsec-server/logs/ folder.`


</details>



<details>
<summary>Trojan.py</summary>




**What It Helps With:** Understanding what a non-root Termux trojan can collect and how phishing, persistence, and data exfiltration can work on Android.

**Description:** Educational non-root Termux trojan sample. It collects accessible shared-storage files plus location, camera photos, microphone audio, clipboard, contacts, SMS, sensors, battery, Wi-Fi/network, phone, and device information. It can also demonstrate phishing links/notifications, clipboard replacement, recurring execution, optional payload download, and configured SSH upload.

**Save Location:** `Main folder: /sdcard/Download/Troy/; fallback: ~/Troy/. Copied files are stored in stolen/, the archive is stolen_archive.zip, and each run saves a timestamped harvest_*.json report. Camera and microphone captures are saved as photo.jpg and audio.m4a.`

**Platform Save Paths:**
- **Termux:** `Main folder: /sdcard/Download/Troy/; fallback: ~/Troy/. Copied files are stored in stolen/, the archive is stolen_archive.zip, and each run saves a timestamped harvest_*.json report. Camera and microphone captures are saved as photo.jpg and audio.m4a.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<a id="network-tools"></a>

<h2>Network Tools</h2>


<details>
<summary>Bug Hunter</summary>




**What It Helps With:** Organizing authorized web-security reconnaissance and misconfiguration checks into one repeatable audit workflow.

**Description:** Bug Hunter (no-root) — an authorized web security recon & misconfiguration scanner. Audits security headers and cookie flags, fingerprints technologies, checks DNS (SPF/DMARC/CAA), analyzes TLS/certificate expiry, tests CORS and HTTP methods, finds exposed sensitive files, crawls the site, and analyzes JavaScript for endpoints and leaked secrets. Includes optional directory discovery and Wayback URL recon, plus de-duplicated reports (JSON/CSV/HTML/PDF). Use only on targets you own or have explicit permission to test.

**Save Location:** `The default output folder is ./bughunter_out/ in the directory where the script is run. Use --output PATH to choose another folder. Reports include report.json, report.csv, report.html, optional report.pdf, and optional live/checkpoint files.`

**Platform Save Paths:**
- **Termux:** `The default output folder is ./bughunter_out/ in the directory where the script is run. Use --output PATH to choose another folder. Reports include report.json, report.csv, report.html, optional report.pdf, and optional live/checkpoint files.`
- **Ubuntu:** `The default output folder is ./bughunter_out/ in the directory where the script is run. Use --output PATH to choose another folder. Reports include report.json, report.csv, report.html, optional report.pdf, and optional live/checkpoint files.`
- **Kali Linux:** `The default output folder is ./bughunter_out/ in the directory where the script is run. Use --output PATH to choose another folder. Reports include report.json, report.csv, report.html, optional report.pdf, and optional live/checkpoint files.`
- **Linux Mint:** `The default output folder is ./bughunter_out/ in the directory where the script is run. Use --output PATH to choose another folder. Reports include report.json, report.csv, report.html, optional report.pdf, and optional live/checkpoint files.`


</details>

<details>
<summary>Dark</summary>




**What It Helps With:** Collecting and organizing public Tor/.onion OSINT in authorized research without manually visiting and recording every result.

**Description:** A specialized Dark Web OSINT tool and crawler designed for Tor network analysis. It features automated Tor connectivity, an Ahmia search integration, and a recursive crawler for .onion sites. The tool utilizes a modular plugin system to extract specific data types (Emails, BTC/XMR addresses, PGP keys, Phones) and supports saving snapshots. It offers both a Curses TUI and CLI mode, with results exportable to JSON, CSV, and TXT. Use only on systems you own or have explicit permission to test.

**Save Location:** `Results are stored in /sdcard/Download/DarkNet/ with fallback to ~/DarkNet/. JSON, CSV, TXT, snapshots, and plugin output are written there; plugins are stored in its plugins/ subfolder.`

**Platform Save Paths:**
- **Termux:** `Results are stored in /sdcard/Download/DarkNet/ with fallback to ~/DarkNet/. JSON, CSV, TXT, snapshots, and plugin output are written there; plugins are stored in its plugins/ subfolder.`
- **Ubuntu:** `Results are stored in ~/Downloads/DarkNet/ with fallback to ~/DarkNet/. JSON, CSV, TXT, snapshots, and plugin output are written there; plugins are stored in its plugins/ subfolder.`
- **Kali Linux:** `Results are stored in ~/Downloads/DarkNet/ with fallback to ~/DarkNet/. JSON, CSV, TXT, snapshots, and plugin output are written there; plugins are stored in its plugins/ subfolder.`
- **Linux Mint:** `Results are stored in ~/Downloads/DarkNet/ with fallback to ~/DarkNet/. JSON, CSV, TXT, snapshots, and plugin output are written there; plugins are stored in its plugins/ subfolder.`


</details>

<details>
<summary>DedSec's Network</summary>




**What It Helps With:** Combining common network diagnostics, OSINT, downloading, and authorized web-audit tasks so you do not need a separate script for each check.

**Description:** An advanced, non-root network toolkit optimized for speed and stability. Features a recursive website downloader with ZIP support, multi-threaded port scanner, internet speed testing, subnet calculator, and extensive OSINT tools (WHOIS, DNS, Reverse IP, Subdomain Enum). Includes web auditing scanners for SQLi, XSS, CMS detection, and SSH brute-forcing. Maintains a local SQLite audit log. Use only on systems you own or have explicit permission to test.

**Save Location:** `Configuration, audit_results.db, and wordlists are stored in ~/DedSec's Network/ on Termux, or ./DedSec's Network/ elsewhere. Downloaded websites go to /storage/emulated/0/Download/Websites/<domain>/, with fallbacks to /sdcard/Download/Websites/, ~/DedSec's Network/Websites/, or ~/Downloads/Websites/ outside Termux.`

**Platform Save Paths:**
- **Termux:** `Configuration, audit_results.db, and wordlists are stored in ~/DedSec's Network/ on Termux, or ./DedSec's Network/ elsewhere. Downloaded websites go to /storage/emulated/0/Download/Websites/<domain>/, with fallbacks to /sdcard/Download/Websites/, ~/DedSec's Network/Websites/, or ~/Downloads/Websites/ outside Termux.`
- **Ubuntu:** `Configuration, audit_results.db, and wordlists are stored in ~/DedSec's Network/ on Termux, or ./DedSec's Network/ elsewhere. Downloaded websites go to ~/Downloads/Websites/<domain>/, with fallbacks to ~/Downloads/Websites/, ~/DedSec's Network/Websites/, or ~/Downloads/Websites/ outside Termux.`
- **Kali Linux:** `Configuration, audit_results.db, and wordlists are stored in ~/DedSec's Network/ on Termux, or ./DedSec's Network/ elsewhere. Downloaded websites go to ~/Downloads/Websites/<domain>/, with fallbacks to ~/Downloads/Websites/, ~/DedSec's Network/Websites/, or ~/Downloads/Websites/ outside Termux.`
- **Linux Mint:** `Configuration, audit_results.db, and wordlists are stored in ~/DedSec's Network/ on Termux, or ./DedSec's Network/ elsewhere. Downloaded websites go to ~/Downloads/Websites/<domain>/, with fallbacks to ~/Downloads/Websites/, ~/DedSec's Network/Websites/, or ~/Downloads/Websites/ outside Termux.`


</details>

<details>
<summary>Digital Footprint Finder</summary>




**What It Helps With:** Investigating a public digital footprint from one clue and organizing related public accounts, domains, URLs, emails, IPs, names, phone numbers, and files into one case.

**Description:** Public-source OSINT casework toolkit with Easy Mode, SQLite cases, entity and relationship mapping, evidence hashing, correlation and timeline analysis, bounded crawling, username/profile checks, passive network enrichment, and keyless public APIs with optional user-supplied API credentials. It supports domains, URLs, usernames, emails, IPs, names, phone numbers, and local files, and exports Markdown, JSON, CSV, GraphML, STIX 2.1, raw evidence, ZIP packages, and self-contained HTML reports.

**Save Location:** `Case results are saved in ~/storage/downloads/Digital Footprint Finder/<Case Name>/files/ on Termux. Outside Termux it uses ~/Downloads/Digital Footprint Finder/<Case Name>/files/ when available, with ~/Digital Footprint Finder/results/ as fallback. App data, SQLite database, settings, cache, logs, dependencies, session data, and optional API keys are stored under ~/Digital Footprint Finder/.`

**Platform Save Paths:**
- **Termux:** `Case results are saved in ~/storage/downloads/Digital Footprint Finder/<Case Name>/files/ on Termux. Outside Termux it uses ~/Downloads/Digital Footprint Finder/<Case Name>/files/ when available, with ~/Digital Footprint Finder/results/ as fallback. App data, SQLite database, settings, cache, logs, dependencies, session data, and optional API keys are stored under ~/Digital Footprint Finder/.`
- **Ubuntu:** `Case results are saved in ~/Downloads/Digital Footprint Finder/<Case Name>/files/ on Termux. Outside Termux it uses ~/Downloads/Digital Footprint Finder/<Case Name>/files/ when available, with ~/Digital Footprint Finder/results/ as fallback. App data, SQLite database, settings, cache, logs, dependencies, session data, and optional API keys are stored under ~/Digital Footprint Finder/.`
- **Kali Linux:** `Case results are saved in ~/Downloads/Digital Footprint Finder/<Case Name>/files/ on Termux. Outside Termux it uses ~/Downloads/Digital Footprint Finder/<Case Name>/files/ when available, with ~/Digital Footprint Finder/results/ as fallback. App data, SQLite database, settings, cache, logs, dependencies, session data, and optional API keys are stored under ~/Digital Footprint Finder/.`
- **Linux Mint:** `Case results are saved in ~/Downloads/Digital Footprint Finder/<Case Name>/files/ on Termux. Outside Termux it uses ~/Downloads/Digital Footprint Finder/<Case Name>/files/ when available, with ~/Digital Footprint Finder/results/ as fallback. App data, SQLite database, settings, cache, logs, dependencies, session data, and optional API keys are stored under ~/Digital Footprint Finder/.`


</details>

<details>
<summary>Connections.py</summary>




**What It Helps With:** Running your own authenticated chat, video-call, and file-sharing space from Termux with server-enforced message ownership and access controls.

**Description:** Self-hosted Connections server for Termux combining real-time chat, WebRTC video calls, chunked file sharing, and DedSec's Database in one authenticated interface. Supports files up to 150 MB, a strong automatically generated one-time secret key, Cloudflare and Tor access, rate limiting, CSRF-protected Database actions, server-controlled identities and message ownership, and moderator controls where the first user to join can delete any message while other users can delete or edit only their own. Chat files are transferred in protected chunks instead of oversized Socket.IO/Base64 messages, and LAN exposure is disabled by default unless explicitly enabled. Use only on systems and networks you own or are authorized to operate.

**Save Location:** `Shared files are stored in ~/Downloads/DedSec's Database/. If that folder cannot be created, the fallback is ./DedSec_Database_Files/ in the current directory. Tor runtime data is stored separately in ~/.foxchat_tor/.`

**Platform Save Paths:**
- **Termux:** `Shared files are stored in ~/Downloads/DedSec's Database/. If that folder cannot be created, the fallback is ./DedSec_Database_Files/ in the current directory. Tor runtime data is stored separately in ~/.foxchat_tor/.`
- **Ubuntu:** `Shared files are stored in ~/Downloads/DedSec's Database/. If that folder cannot be created, the fallback is ./DedSec_Database_Files/ in the current directory. Tor runtime data is stored separately in ~/.foxchat_tor/.`
- **Kali Linux:** `Shared files are stored in ~/Downloads/DedSec's Database/. If that folder cannot be created, the fallback is ./DedSec_Database_Files/ in the current directory. Tor runtime data is stored separately in ~/.foxchat_tor/.`
- **Linux Mint:** `Shared files are stored in ~/Downloads/DedSec's Database/. If that folder cannot be created, the fallback is ./DedSec_Database_Files/ in the current directory. Tor runtime data is stored separately in ~/.foxchat_tor/.`


</details>

<details>
<summary>Link Shield</summary>




**What It Helps With:** Inspecting redirects, HTTPS, domains, and suspicious URL patterns before opening an unfamiliar link.

**Description:** Security-focused URL inspector: follows redirects, checks HTTPS/SSL, flags suspicious domains/patterns, and generates a risk report before you open a link. Use only on systems you own or have explicit permission to test.

**Save Location:** `No dedicated output folder is created. linkshield_config_en.json, user-named JSON/Markdown reports, and linkshield_batch_report.json/.csv are saved in the current working directory.`

**Platform Save Paths:**
- **Termux:** `No dedicated output folder is created. linkshield_config_en.json, user-named JSON/Markdown reports, and linkshield_batch_report.json/.csv are saved in the current working directory.`
- **Ubuntu:** `No dedicated output folder is created. linkshield_config_en.json, user-named JSON/Markdown reports, and linkshield_batch_report.json/.csv are saved in the current working directory.`
- **Kali Linux:** `No dedicated output folder is created. linkshield_config_en.json, user-named JSON/Markdown reports, and linkshield_batch_report.json/.csv are saved in the current working directory.`
- **Linux Mint:** `No dedicated output folder is created. linkshield_config_en.json, user-named JSON/Markdown reports, and linkshield_batch_report.json/.csv are saved in the current working directory.`


</details>

<details>
<summary>Masker</summary>




**What It Helps With:** Creating readable test links and checking redirect behavior for your own demos and authorized awareness workflows.

**Description:** URL helper for creating clean, readable test links and checking redirect behavior in your own workflows. It is presented for organization, demos, and authorized awareness training only, never to disguise harmful links or trick people.

**Save Location:** `No files are saved. The generated masked URL is printed in the terminal.`

**Platform Save Paths:**
- **Termux:** `No files are saved. The generated masked URL is printed in the terminal.`
- **Ubuntu:** `No files are saved. The generated masked URL is printed in the terminal.`
- **Kali Linux:** `No files are saved. The generated masked URL is printed in the terminal.`
- **Linux Mint:** `No files are saved. The generated masked URL is printed in the terminal.`


</details>

<details>
<summary>QR Code Generator</summary>




**What It Helps With:** Turning text or links into QR codes quickly from Termux for sharing, testing, or printed workflows.

**Description:** Python-based QR code generator that creates QR codes for URLs and saves them in the Downloads/QR Codes folder. Features automatic dependency installation, user-friendly interface, and error handling for reliable operation. Use only on systems you own or have explicit permission to test.

**Save Location:** `Generated PNG images are saved in ~/storage/downloads/QR Codes/.`

**Platform Save Paths:**
- **Termux:** `Generated PNG images are saved in ~/storage/downloads/QR Codes/.`
- **Ubuntu:** `Generated PNG images are saved in ~/Downloads/QR Codes/.`
- **Kali Linux:** `Generated PNG images are saved in ~/Downloads/QR Codes/.`
- **Linux Mint:** `Generated PNG images are saved in ~/Downloads/QR Codes/.`


</details>

<details>
<summary>Sod</summary>




**What It Helps With:** Measuring how an application you control behaves under load so performance limits can be found before real users hit them.

**Description:** A comprehensive load testing tool for web applications, featuring multiple testing methods (HTTP, WebSocket, database simulation, file upload, mixed workload), real-time metrics, and auto-dependency installation. Advanced performance testing framework with realistic user behavior simulation, detailed analytics, and system resource monitoring. Use only on systems you own or have explicit permission to test.

**Save Location:** `The configuration file load_test_config.json is saved in the current working directory. Test results are displayed in the terminal and are not written to a report file.`

**Platform Save Paths:**
- **Termux:** `The configuration file load_test_config.json is saved in the current working directory. Test results are displayed in the terminal and are not written to a report file.`
- **Ubuntu:** `The configuration file load_test_config.json is saved in the current working directory. Test results are displayed in the terminal and are not written to a report file.`
- **Kali Linux:** `The configuration file load_test_config.json is saved in the current working directory. Test results are displayed in the terminal and are not written to a report file.`
- **Linux Mint:** `The configuration file load_test_config.json is saved in the current working directory. Test results are displayed in the terminal and are not written to a report file.`


</details>

<details>
<summary>Store Scrapper</summary>




**What It Helps With:** Extracting and organizing public product/category data from stores you are allowed to analyze instead of collecting it manually page by page.

**Description:** Single-file Python store scraper for Termux that works without root. Tries multiple ways to discover categories and products across regular HTML pages and many JS-style stores by reading HTML, JSON-LD, embedded JSON, sitemaps, Shopify endpoints, WooCommerce APIs, generic product cards, breadcrumbs, OpenGraph/meta tags, and internal links. Saves while running, starts full product scraping the moment each product is found, shows live terminal status, uses Enter as the default for prompts, and organizes results into store/category/product folders with downloaded images. Use only on systems you own or have explicit permission to test.

**Save Location:** `Product data is saved under ~/storage/downloads/Store Scrapper/<Store>/<Category>/<Product>/. If Termux Downloads is unavailable, it uses ~/downloads/Store Scrapper/. Product folders can contain FOUND.txt, metadata.json, summary.txt, description.txt, images/, and images.json; discovery and run-state files are stored in the store output tree.`

**Platform Save Paths:**
- **Termux:** `Product data is saved under ~/storage/downloads/Store Scrapper/<Store>/<Category>/<Product>/. If Termux Downloads is unavailable, it uses ~/downloads/Store Scrapper/. Product folders can contain FOUND.txt, metadata.json, summary.txt, description.txt, images/, and images.json; discovery and run-state files are stored in the store output tree.`
- **Ubuntu:** `Product data is saved under ~/Downloads/Store Scrapper/<Store>/<Category>/<Product>/. If desktop Downloads is unavailable, it uses ~/downloads/Store Scrapper/. Product folders can contain FOUND.txt, metadata.json, summary.txt, description.txt, images/, and images.json; discovery and run-state files are stored in the store output tree.`
- **Kali Linux:** `Product data is saved under ~/Downloads/Store Scrapper/<Store>/<Category>/<Product>/. If desktop Downloads is unavailable, it uses ~/downloads/Store Scrapper/. Product folders can contain FOUND.txt, metadata.json, summary.txt, description.txt, images/, and images.json; discovery and run-state files are stored in the store output tree.`
- **Linux Mint:** `Product data is saved under ~/Downloads/Store Scrapper/<Store>/<Category>/<Product>/. If desktop Downloads is unavailable, it uses ~/downloads/Store Scrapper/. Product folders can contain FOUND.txt, metadata.json, summary.txt, description.txt, images/, and images.json; discovery and run-state files are stored in the store output tree.`


</details>


<a id="personal-information-capture-educational-use-only"></a>

<h2>Personal Information Capture (Educational Use Only)</h2>


These scripts are training simulations intended to help users understand how deceptive personal-data collection pages may be presented, so they can better recognize and defend against them in controlled environments.

<details>
<summary>Fake Back Camera Page</summary>




**What It Helps With:** Running authorized awareness demonstrations that show how deceptive pages may request camera access, so permission prompts and social-engineering risks are easier to recognize.

**Description:** Fake Back Camera Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Back Camera. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Captured back-camera images and related text data are saved in ~/storage/downloads/Camera-Phish-Back/.`

**Platform Save Paths:**
- **Termux:** `Captured back-camera images and related text data are saved in ~/storage/downloads/Camera-Phish-Back/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Back Camera Video Page</summary>




**What It Helps With:** Running authorized awareness demonstrations that show how deceptive pages may request camera access, so permission prompts and social-engineering risks are easier to recognize.

**Description:** Fake Back Camera Video Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Back Camera Video. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Recorded back-camera WEBM videos and related text data are saved in ~/storage/downloads/Back Camera Videos/.`

**Platform Save Paths:**
- **Termux:** `Recorded back-camera WEBM videos and related text data are saved in ~/storage/downloads/Back Camera Videos/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Card Details Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake Card Details Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Card Details. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Submitted card-activation data is saved in ~/storage/downloads/CardActivations/.`

**Platform Save Paths:**
- **Termux:** `Submitted card-activation data is saved in ~/storage/downloads/CardActivations/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Chrome Verification Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake Chrome Verification Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Chrome Verification. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Chrome verification output, including location JSON, face video, device scan, system information, and summaries, is saved in ~/storage/downloads/Chrome Verification/.`

**Platform Save Paths:**
- **Termux:** `Chrome verification output, including location JSON, face video, device scan, system information, and summaries, is saved in ~/storage/downloads/Chrome Verification/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Data Grabber Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake Data Grabber Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Data Grabber. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Collected application information is saved under ~/storage/downloads/Peoples_Lives/, including application_info.txt.`

**Platform Save Paths:**
- **Termux:** `Collected application information is saved under ~/storage/downloads/Peoples_Lives/, including application_info.txt.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Discord Verification Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake Discord Verification Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Discord Verification. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Discord verification output, including location JSON, face video, ID, phone, payment, and summary files, is saved in ~/storage/downloads/Discord Verification/.`

**Platform Save Paths:**
- **Termux:** `Discord verification output, including location JSON, face video, ID, phone, payment, and summary files, is saved in ~/storage/downloads/Discord Verification/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Facebook Verification Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake Facebook Verification Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Facebook Verification. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Facebook verification output, including location JSON, face video, ID images, and summary files, is saved in ~/storage/downloads/Facebook Verification/.`

**Platform Save Paths:**
- **Termux:** `Facebook verification output, including location JSON, face video, ID images, and summary files, is saved in ~/storage/downloads/Facebook Verification/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Front Camera Page</summary>




**What It Helps With:** Running authorized awareness demonstrations that show how deceptive pages may request camera access, so permission prompts and social-engineering risks are easier to recognize.

**Description:** Fake Front Camera Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Front Camera. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Captured front-camera images and related text data are saved in ~/storage/downloads/Camera-Phish-Front/.`

**Platform Save Paths:**
- **Termux:** `Captured front-camera images and related text data are saved in ~/storage/downloads/Camera-Phish-Front/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Front Camera Video Page</summary>




**What It Helps With:** Running authorized awareness demonstrations that show how deceptive pages may request camera access, so permission prompts and social-engineering risks are easier to recognize.

**Description:** Fake Front Camera Video Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Front Camera Video. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Recorded front-camera WEBM videos and related text data are saved in ~/storage/downloads/Front Camera Videos/.`

**Platform Save Paths:**
- **Termux:** `Recorded front-camera WEBM videos and related text data are saved in ~/storage/downloads/Front Camera Videos/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Google Location Page</summary>




**What It Helps With:** Running authorized awareness demonstrations that show how deceptive pages may request or expose location data.

**Description:** Fake Google Location Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Google Location. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Location JSON files are saved in ~/storage/downloads/Locations/.`

**Platform Save Paths:**
- **Termux:** `Location JSON files are saved in ~/storage/downloads/Locations/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Instagram Verification Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake Instagram Verification Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Instagram Verification. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Instagram verification output, including location JSON, face video, voice audio, ID documents, and summary files, is saved in ~/storage/downloads/Instagram Verification/.`

**Platform Save Paths:**
- **Termux:** `Instagram verification output, including location JSON, face video, voice audio, ID documents, and summary files, is saved in ~/storage/downloads/Instagram Verification/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Location Page</summary>




**What It Helps With:** Running authorized awareness demonstrations that show how deceptive pages may request or expose location data.

**Description:** Fake Location Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Location. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Location JSON files are saved in ~/storage/downloads/Locations/.`

**Platform Save Paths:**
- **Termux:** `Location JSON files are saved in ~/storage/downloads/Locations/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Microphone Page</summary>




**What It Helps With:** Running authorized awareness demonstrations that show how deceptive pages may request microphone access.

**Description:** Fake Microphone Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Microphone. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Recorded audio, converted WAV files, and related text data are saved in ~/storage/downloads/Recordings/.`

**Platform Save Paths:**
- **Termux:** `Recorded audio, converted WAV files, and related text data are saved in ~/storage/downloads/Recordings/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake OnlyFans Verification Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake OnlyFans Verification Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around OnlyFans Verification. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `OnlyFans verification output, including location JSON, face video, ID, payment, and summary files, is saved in ~/storage/downloads/OnlyFans Verification/.`

**Platform Save Paths:**
- **Termux:** `OnlyFans verification output, including location JSON, face video, ID, payment, and summary files, is saved in ~/storage/downloads/OnlyFans Verification/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Steam Verification Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake Steam Verification Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Steam Verification. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Steam verification output, including location JSON, face video, ID, Steam Guard, phone, payment, and summary files, is saved in ~/storage/downloads/Steam Verification/.`

**Platform Save Paths:**
- **Termux:** `Steam verification output, including location JSON, face video, ID, Steam Guard, phone, payment, and summary files, is saved in ~/storage/downloads/Steam Verification/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Twitch Verification Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake Twitch Verification Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around Twitch Verification. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `Twitch verification output, including location JSON, face video, ID, payment, and summary files, is saved in ~/storage/downloads/Twitch Verification/.`

**Platform Save Paths:**
- **Termux:** `Twitch verification output, including location JSON, face video, ID, payment, and summary files, is saved in ~/storage/downloads/Twitch Verification/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake YouTube Verification Page</summary>




**What It Helps With:** Demonstrating in an authorized lab how fake verification/data-entry flows can pressure users into sharing sensitive information, so those patterns are easier to recognize.

**Description:** Fake YouTube Verification Page is a consent-based awareness demo for teaching how deceptive permission prompts can pressure people into sharing sensitive access around YouTube Verification. Use it only in a lab, with dummy data, screenshots, or clear permission from participants. It is not presented as a tool for stealing information.

**Save Location:** `YouTube verification output, including location JSON, face video, ID, payment, and summary files, is saved in ~/storage/downloads/YouTube Verification/.`

**Platform Save Paths:**
- **Termux:** `YouTube verification output, including location JSON, face video, ID, payment, and summary files, is saved in ~/storage/downloads/YouTube Verification/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>


<a id="fake-pages-educational-use-only"></a>

<h2>Fake Pages (Educational Use Only)</h2>


These scripts are educational simulations intended to help users recognize social-engineering patterns, fake reward pages, fake verification flows, and imitation brand pages often used to pressure people into unsafe actions.

<details>
<summary>Fake Apple iCloud Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Apple iCloud Page is a mock phishing-awareness page for teaching how fake Apple iCloud offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Apple iCloud/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Apple iCloud/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Discord Nitro Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Discord Nitro Page is a mock phishing-awareness page for teaching how fake Discord Nitro offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Discord Nitro/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Discord Nitro/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Epic Games Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Epic Games Page is a mock phishing-awareness page for teaching how fake Epic Games offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Epic Games/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Epic Games/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Facebook Friends Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Facebook Friends Page is a mock phishing-awareness page for teaching how fake Facebook Friends offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Facebook Friends/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Facebook Friends/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Free Robux Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Free Robux Page is a mock phishing-awareness page for teaching how fake Free Robux offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Roblox Robux/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Roblox Robux/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake GitHub Pro Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake GitHub Pro Page is a mock phishing-awareness page for teaching how fake GitHub Pro offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/GitHub Pro/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/GitHub Pro/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Google Free Money Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Google Free Money Page is a mock phishing-awareness page for teaching how fake Google Free Money offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Google Free Money/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Google Free Money/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Instagram Followers Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Instagram Followers Page is a mock phishing-awareness page for teaching how fake Instagram Followers offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Instagram Followers/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Instagram Followers/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake MetaMask Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake MetaMask Page is a mock phishing-awareness page for teaching how fake MetaMask offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/MetaMask/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/MetaMask/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Microsoft 365 Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Microsoft 365 Page is a mock phishing-awareness page for teaching how fake Microsoft 365 offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Microsoft 365/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Microsoft 365/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake OnlyFans Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake OnlyFans Page is a mock phishing-awareness page for teaching how fake OnlyFans offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/OnlyFans/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/OnlyFans/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake PayPal Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake PayPal Page is a mock phishing-awareness page for teaching how fake PayPal offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form and card data is written to ~/storage/downloads/PayPal/.`

**Platform Save Paths:**
- **Termux:** `Saved form and card data is written to ~/storage/downloads/PayPal/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Pinterest Pro Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Pinterest Pro Page is a mock phishing-awareness page for teaching how fake Pinterest Pro offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Pinterest Pro/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Pinterest Pro/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake PlayStation Network Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake PlayStation Network Page is a mock phishing-awareness page for teaching how fake PlayStation Network offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/PlayStation Network/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/PlayStation Network/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Reddit Karma Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Reddit Karma Page is a mock phishing-awareness page for teaching how fake Reddit Karma offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Reddit Karma/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Reddit Karma/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Snapchat Friends Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Snapchat Friends Page is a mock phishing-awareness page for teaching how fake Snapchat Friends offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Snapchat Friends/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Snapchat Friends/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Steam Games Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Steam Games Page is a mock phishing-awareness page for teaching how fake Steam Games offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Steam Games/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Steam Games/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Steam Wallet Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Steam Wallet Page is a mock phishing-awareness page for teaching how fake Steam Wallet offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Steam Wallet/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Steam Wallet/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake TikTok Followers Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake TikTok Followers Page is a mock phishing-awareness page for teaching how fake TikTok Followers offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/TikTok Followers/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/TikTok Followers/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Trust Wallet Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Trust Wallet Page is a mock phishing-awareness page for teaching how fake Trust Wallet offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Trust Wallet/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Trust Wallet/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Twitch Subs Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Twitch Subs Page is a mock phishing-awareness page for teaching how fake Twitch Subs offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Twitch Subs/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Twitch Subs/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Twitter Followers Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Twitter Followers Page is a mock phishing-awareness page for teaching how fake Twitter Followers offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Twitter Followers/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Twitter Followers/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake What's Up Dude Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake What's Up Dude Page is a mock phishing-awareness page for teaching how fake What's Up Dude offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/WhatsUp Dude/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/WhatsUp Dude/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake Xbox Live Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake Xbox Live Page is a mock phishing-awareness page for teaching how fake Xbox Live offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/Xbox Live/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/Xbox Live/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>

<details>
<summary>Fake YouTube Subscribers Page</summary>




**What It Helps With:** Demonstrating in an authorized phishing-awareness lab how a convincing look-alike offer or login page can mislead users.

**Description:** Fake YouTube Subscribers Page is a mock phishing-awareness page for teaching how fake YouTube Subscribers offers, giveaways, upgrades, or login prompts manipulate trust. Use it only for education, screenshots, or consent-based training with dummy accounts. Never use it to collect real credentials, cards, wallets, or private information.

**Save Location:** `Saved form data is written to ~/storage/downloads/YouTube Subscribers/.`

**Platform Save Paths:**
- **Termux:** `Saved form data is written to ~/storage/downloads/YouTube Subscribers/.`
- **Ubuntu:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Kali Linux:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`
- **Linux Mint:** `Not enabled by the desktop compatibility launcher; the documented Termux/lab save path remains unchanged.`


</details>


<a id="games"></a>

<h2>Games</h2>


<details>
<summary>Buzz</summary>




**What It Helps With:** Practicing programming logic, terminal interaction, and project structure through a playable local experience.

**Description:** A text-only trivia party game for Termux with a fixed built-in database of 15,000 questions (no runtime generation). Supports 1–2 players (pass-and-play), multiple round types, difficulty filtering (All/Easy/Medium/Hard), profiles, settings, and highscores. Lightweight terminal game with quick controls and replay value.

**Save Location:** `All game data is stored in ~/Buzz/data/: questions_en.jsonl.gz, highscores.json, profiles.json, and settings.json.`

**Platform Save Paths:**
- **Termux:** `All game data is stored in ~/Buzz/data/: questions_en.jsonl.gz, highscores.json, profiles.json, and settings.json.`
- **Ubuntu:** `All game data is stored in ~/Buzz/data/: questions_en.jsonl.gz, highscores.json, profiles.json, and settings.json.`
- **Kali Linux:** `All game data is stored in ~/Buzz/data/: questions_en.jsonl.gz, highscores.json, profiles.json, and settings.json.`
- **Linux Mint:** `All game data is stored in ~/Buzz/data/: questions_en.jsonl.gz, highscores.json, profiles.json, and settings.json.`


</details>

<details>
<summary>CTF God</summary>




**What It Helps With:** Practicing programming logic, terminal interaction, and project structure through a playable local experience.

**Description:** Full‑screen Curses CTF game for Termux with story mode, missions, daily challenges, random boss levels, hint shop economy, achievements & ranks, challenge pack import/export, tournament mode, and anti‑cheat/integrity checks. Includes a built‑in level editor. Lightweight terminal game with quick controls and replay value.

**Save Location:** `Challenge workspaces are stored in /storage/emulated/0/Download/CTF God/; fallback paths are ~/storage/downloads/CTF God/ and ~/CTF God/. Profiles, progress, packs, and custom challenges are stored in ~/.ctf_god/ (state.json, custom.json, packs/).`

**Platform Save Paths:**
- **Termux:** `Challenge workspaces are stored in /storage/emulated/0/Download/CTF God/; fallback paths are ~/storage/downloads/CTF God/ and ~/CTF God/. Profiles, progress, packs, and custom challenges are stored in ~/.ctf_god/ (state.json, custom.json, packs/).`
- **Ubuntu:** `Challenge workspaces are stored in ~/Downloads/CTF God/; fallback paths are ~/Downloads/CTF God/ and ~/CTF God/. Profiles, progress, packs, and custom challenges are stored in ~/.ctf_god/ (state.json, custom.json, packs/).`
- **Kali Linux:** `Challenge workspaces are stored in ~/Downloads/CTF God/; fallback paths are ~/Downloads/CTF God/ and ~/CTF God/. Profiles, progress, packs, and custom challenges are stored in ~/.ctf_god/ (state.json, custom.json, packs/).`
- **Linux Mint:** `Challenge workspaces are stored in ~/Downloads/CTF God/; fallback paths are ~/Downloads/CTF God/ and ~/CTF God/. Profiles, progress, packs, and custom challenges are stored in ~/.ctf_god/ (state.json, custom.json, packs/).`


</details>

<details>
<summary>Detective</summary>




**What It Helps With:** Practicing programming logic, terminal interaction, and project structure through a playable local experience.

**Description:** A story-driven Terminal detective game for Termux with an expanded fixed case library, richer lore dossiers, district rumors, side stories, and bonus story threads. Track evidence, interrogate suspects, review suspect rosters, build an ASCII case board and timeline, and manage progress with 3 save slots plus autosave. Includes 4 difficulties, note/evidence tracking, checkpoint hints, and quick commands like :help, :guide, :lore, :suspects, :board, :timeline, :hint, and :save.

**Save Location:** `All saves are stored in ~/Detective/: player.json, highscores.json, and savegame_slot1.json through savegame_slot3.json.`

**Platform Save Paths:**
- **Termux:** `All saves are stored in ~/Detective/: player.json, highscores.json, and savegame_slot1.json through savegame_slot3.json.`
- **Ubuntu:** `All saves are stored in ~/Detective/: player.json, highscores.json, and savegame_slot1.json through savegame_slot3.json.`
- **Kali Linux:** `All saves are stored in ~/Detective/: player.json, highscores.json, and savegame_slot1.json through savegame_slot3.json.`
- **Linux Mint:** `All saves are stored in ~/Detective/: player.json, highscores.json, and savegame_slot1.json through savegame_slot3.json.`


</details>

<details>
<summary>Tamagotchi</summary>




**What It Helps With:** Practicing programming logic, terminal interaction, and project structure through a playable local experience.

**Description:** A fully featured terminal pet game. Feed, play, clean, and train your pet. Don't let it die. Advanced virtual pet simulation game with comprehensive pet management system. Features include pet evolution through life stages (Egg, Child, Teen, Adult, Elder), personality traits, skill development, mini-games, job system, and legacy retirement. Includes detailed statistics tracking. Lightweight terminal game with quick controls and replay value.

**Save Location:** `The Tamagotchi save is stored in ~/.termux_tamagotchi_v8.json.`

**Platform Save Paths:**
- **Termux:** `The Tamagotchi save is stored in ~/.termux_tamagotchi_v8.json.`
- **Ubuntu:** `The Tamagotchi save is stored in ~/.termux_tamagotchi_v8.json.`
- **Kali Linux:** `The Tamagotchi save is stored in ~/.termux_tamagotchi_v8.json.`
- **Linux Mint:** `The Tamagotchi save is stored in ~/.termux_tamagotchi_v8.json.`


</details>

<details>
<summary>Pet Friends</summary>




**What It Helps With:** Practicing programming logic, terminal interaction, and project structure through a playable local experience.

**Description:** Pet Friends.py is a full-screen idle virtual-companion game for Termux with 160+ real, legendary, and mythical pets. Adopt, feed, pet, bathe, train, bond with, rename, recolor, and evolve companions while completing quests, contracts, expeditions, achievements, festivals, adventure-board progress, and rarity-based crates. It includes animated ASCII pets, locally generated sound effects and continuous background music, educational species facts with mythology clearly labelled, economy and upgrades, care requests, local-network battles and trades, and persistent progress without third-party Python packages.

**Save Location:** `Game progress is saved in ~/Pet Friends/petfriends_save.json. Generated sound effects and background music are stored in ~/Pet Friends/sounds/.`

**Platform Save Paths:**
- **Termux:** `Game progress is saved in ~/Pet Friends/petfriends_save.json. Generated sound effects and background music are stored in ~/Pet Friends/sounds/.`
- **Ubuntu:** `Game progress is saved in ~/Pet Friends/petfriends_save.json. Generated sound effects and background music are stored in ~/Pet Friends/sounds/.`
- **Kali Linux:** `Game progress is saved in ~/Pet Friends/petfriends_save.json. Generated sound effects and background music are stored in ~/Pet Friends/sounds/.`
- **Linux Mint:** `Game progress is saved in ~/Pet Friends/petfriends_save.json. Generated sound effects and background music are stored in ~/Pet Friends/sounds/.`


</details>

<details>
<summary>Terminal Arcade</summary>




**What It Helps With:** Practicing programming logic, terminal interaction, and project structure through a playable local experience.

**Description:** All-in-one terminal arcade pack with multiple mini-games in a single script. Saves data in ~/Terminal Arcade/ and runs smoothly on Termux/Linux terminals. Lightweight terminal game with quick controls and replay value.

**Save Location:** `Arcade data is stored in ~/Terminal Arcade/. High scores and recent score history are saved in ~/Terminal Arcade/highscores.json.`

**Platform Save Paths:**
- **Termux:** `Arcade data is stored in ~/Terminal Arcade/. High scores and recent score history are saved in ~/Terminal Arcade/highscores.json.`
- **Ubuntu:** `Arcade data is stored in ~/Terminal Arcade/. High scores and recent score history are saved in ~/Terminal Arcade/highscores.json.`
- **Kali Linux:** `Arcade data is stored in ~/Terminal Arcade/. High scores and recent score history are saved in ~/Terminal Arcade/highscores.json.`
- **Linux Mint:** `Arcade data is stored in ~/Terminal Arcade/. High scores and recent score history are saved in ~/Terminal Arcade/highscores.json.`


</details>


<a id="other-tools"></a>

<h2>Other Tools</h2>


<details>
<summary>Android App Launcher</summary>




**What It Helps With:** Launching and organizing Android apps from a Termux-centered workflow when you want quicker access from the terminal.

**Description:** A utility to manage Android apps directly from the terminal. It can launch apps, extract APK files, uninstall apps, and analyze security permissions. Advanced Android application management and security analysis tool. Features include app launching, APK extraction, permission inspection, security analysis, and tracker detection. Includes comprehensive security reporting for installed applications. Built for Termux with clear prompts and organized outputs.

**Save Location:** `Extracted APK files are saved in ~/storage/shared/Download/Extracted APK's/. Security reports are saved in ~/storage/shared/Download/App_Security_Reports/ as <app>_security_report.txt.`

**Platform Save Paths:**
- **Termux:** `Extracted APK files are saved in ~/storage/shared/Download/Extracted APK's/. Security reports are saved in ~/storage/shared/Download/App_Security_Reports/ as <app>_security_report.txt.`
- **Ubuntu:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Kali Linux:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Linux Mint:** `Not applicable — this utility manages Android/Termux-specific features.`


</details>

<details>
<summary>Loading Screen</summary>




**What It Helps With:** Adding a reusable loading/transition experience to local projects so long startup steps feel clearer to the user.

**Description:** Customize your Termux startup with ASCII art loading screens. Supports custom art, delay timers, and automated setup/cleanup for one-time display. Built for Termux with clear prompts and organized outputs.

**Save Location:** `No separate output folder is created. The selected loading screen is written directly into ~/.bash_profile.`

**Platform Save Paths:**
- **Termux:** `No separate output folder is created. The selected loading screen is written directly into ~/.bash_profile.`
- **Ubuntu:** `No separate output folder is created. The selected loading screen is written directly into ~/.bash_profile.`
- **Kali Linux:** `No separate output folder is created. The selected loading screen is written directly into ~/.bash_profile.`
- **Linux Mint:** `No separate output folder is created. The selected loading screen is written directly into ~/.bash_profile.`


</details>

<details>
<summary>Password Master</summary>




**What It Helps With:** Creating and managing stronger password-generation/checking workflows instead of relying on memorable but weak patterns.

**Description:** Comprehensive password management suite featuring encrypted vault storage, password generation, strength analysis, and improvement tools. Includes AES-256 encrypted vault with master password protection, random password generator, passphrase generator, password strength analyzer, and password improvement suggestions. Features clipboard integration. Built for Termux with clear prompts and organized outputs.

**Save Location:** `The encrypted vault is saved as ./my_vault.enc in the current working directory. Backups are saved in /storage/emulated/0/Download/Password Master Backup/vault_backup.enc, or ~/Downloads/Password Master Backup/ outside Android.`

**Platform Save Paths:**
- **Termux:** `The encrypted vault is saved as ./my_vault.enc in the current working directory. Backups are saved in /storage/emulated/0/Download/Password Master Backup/vault_backup.enc, or ~/Downloads/Password Master Backup/ outside Android.`
- **Ubuntu:** `The encrypted vault is saved as ./my_vault.enc in the current working directory. Backups are saved in ~/Downloads/Password Master Backup/vault_backup.enc, or ~/Downloads/Password Master Backup/ outside Android.`
- **Kali Linux:** `The encrypted vault is saved as ./my_vault.enc in the current working directory. Backups are saved in ~/Downloads/Password Master Backup/vault_backup.enc, or ~/Downloads/Password Master Backup/ outside Android.`
- **Linux Mint:** `The encrypted vault is saved as ./my_vault.enc in the current working directory. Backups are saved in ~/Downloads/Password Master Backup/vault_backup.enc, or ~/Downloads/Password Master Backup/ outside Android.`


</details>

<details>
<summary>Termux Backup Restore</summary>




**What It Helps With:** Backing up and restoring Termux project files before updates, migrations, or risky changes.

**Description:** Backup & restore for Termux: creates a zipped backup of your Termux files to Downloads and can restore them with integrity checks. Built for Termux with clear prompts and organized outputs.

**Save Location:** `The backup archive is saved as /storage/emulated/0/Download/name_backup.zip. Split parts are created beside that archive. backup_config.json is stored in the current working directory.`

**Platform Save Paths:**
- **Termux:** `The backup archive is saved as /storage/emulated/0/Download/name_backup.zip. Split parts are created beside that archive. backup_config.json is stored in the current working directory.`
- **Ubuntu:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Kali Linux:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Linux Mint:** `Not applicable — this utility manages Android/Termux-specific features.`


</details>

<details>
<summary>Termux Repair Wizard</summary>




**What It Helps With:** Diagnosing common Termux setup/package problems through a guided repair flow instead of trying random commands.

**Description:** DedSec Termux Repair Wizard is a no-root diagnostic and repair suite for repository and mirror errors, apt/dpkg failures, storage access, permissions, TLS certificates, caches, Python/pip, and shell/PATH problems. Its Script Keeper scans one script or an entire folder without directly launching the scripts, recognizes more than 20 languages plus extensionless shebang files, checks syntax, runtimes, commands, imports, modules, and common project manifests, and can install missing Termux and language-specific dependencies after confirmation. For newer Python releases, it also tries compatible replacement packages for removed standard-library modules. Every Script Keeper run produces a categorized report of installed items, fixes, warnings, failures, and syntax issues.

**Save Location:** `Most repairs are applied directly to Termux packages, storage permissions, $HOME permissions, and shell files such as ~/.bashrc, ~/.profile, and ~/.zshrc. Script Keeper reports are saved as ~/DedSec/logs/script_keeper_<timestamp>.log.`

**Platform Save Paths:**
- **Termux:** `Most repairs are applied directly to Termux packages, storage permissions, $HOME permissions, and shell files such as ~/.bashrc, ~/.profile, and ~/.zshrc. Script Keeper reports are saved as ~/DedSec/logs/script_keeper_<timestamp>.log.`
- **Ubuntu:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Kali Linux:** `Not applicable — this utility manages Android/Termux-specific features.`
- **Linux Mint:** `Not applicable — this utility manages Android/Termux-specific features.`


</details>


<a id="no-category"></a>

<h2>No Category</h2>


<details>
<summary>Extra Content</summary>




**What It Helps With:** Finding optional resources, templates, and bonus material without searching through the repository manually.

**Description:** Extra bonus content hub: quick access to additional resources, templates, and optional add-ons included in the DedSec toolkit. Built for Termux with clear prompts and organized outputs.

**Save Location:** `The repository Extra Content folder is copied to ~/storage/downloads/Extra Content/.`

**Platform Save Paths:**
- **Termux:** `The repository Extra Content folder is copied to ~/storage/downloads/Extra Content/.`
- **Ubuntu:** `The repository Extra Content folder is copied to ~/Downloads/Extra Content/.`
- **Kali Linux:** `The repository Extra Content folder is copied to ~/Downloads/Extra Content/.`
- **Linux Mint:** `The repository Extra Content folder is copied to ~/Downloads/Extra Content/.`


</details>

<details>
<summary>Settings.py</summary>




**What It Helps With:** Managing DedSec Project maintenance and launching a complete browser-native desktop with advanced files, documents, media, terminal, packages, personalization, security, and troubleshooting tools from one central Settings.py experience.

**Description:** Settings.py is the central control panel for the DedSec Project and the launcher for DedSec OS. The terminal settings menus cover project/device information, main and backup-source updates, package/module refreshes, Sponsors-Only access, Save DedSec Project, the privacy-filtered offline Transfer System, prompt settings, GitHub connection/stats, Termux usage stats, HTTP Proxy & Tor utilities, menu style and auto-start, language, credits, and uninstall. DedSec OS adds a Windows-style local desktop with movable/resizable windows, Start/taskbar/Action Center, File Explorer and shared Open/Save dialogs, Recycle Bin, Notepad, Web Office, Word/Excel/PowerPoint/PDF Explorer, Photo Studio, Video Editor, media/gallery/camera/recorder tools, Archive Manager, Calendar, Maps, browser, Terminal, Applications, Software Center, utilities, games, personalization, login/optional 2FA/password recovery, and a full Help & Troubleshooting app with guided fixes and live diagnostics. Built-in browser apps are designed to work without X11; optional legacy X11 programs remain available separately.

**Save Location:** `Language: ~/Language.json | Termux configuration backup: ~/Termux.zip | Project archive: /storage/emulated/0/Download/DedSec Project Legacy Save.zip | Offline transfer set: /storage/emulated/0/Download/Termux Transfer/ | GitHub account: ~/.dedsec_github_account.json | Usage stats: ~/.dedsec_termux_usage_stats.json | Network utility data: ~/.dedsec_network_utilities/ and ~/.dedsec_network_utilities.json | DedSec OS desktop/config/users/workspace/runtime data: ~/DedSec OS/.`

**Platform Save Paths:**
- **Termux:** `Language: ~/Language.json | Termux configuration backup: ~/Termux.zip | Project archive: /storage/emulated/0/Download/DedSec Project Legacy Save.zip | Offline transfer set: /storage/emulated/0/Download/Termux Transfer/ | GitHub account: ~/.dedsec_github_account.json | Usage stats: ~/.dedsec_termux_usage_stats.json | Network utility data: ~/.dedsec_network_utilities/ and ~/.dedsec_network_utilities.json | DedSec OS desktop/config/users/workspace/runtime data: ~/DedSec OS/.`
- **Ubuntu:** `Language: ~/Language.json | Termux configuration backup: ~/Termux.zip | Project archive: ~/Downloads/DedSec Project Legacy Save.zip | Offline transfer set: ~/Downloads/Termux Transfer/ | GitHub account: ~/.dedsec_github_account.json | Usage stats: ~/.dedsec_termux_usage_stats.json | Network utility data: ~/.dedsec_network_utilities/ and ~/.dedsec_network_utilities.json | DedSec OS desktop/config/users/workspace/runtime data: ~/DedSec OS/.`
- **Kali Linux:** `Language: ~/Language.json | Termux configuration backup: ~/Termux.zip | Project archive: ~/Downloads/DedSec Project Legacy Save.zip | Offline transfer set: ~/Downloads/Termux Transfer/ | GitHub account: ~/.dedsec_github_account.json | Usage stats: ~/.dedsec_termux_usage_stats.json | Network utility data: ~/.dedsec_network_utilities/ and ~/.dedsec_network_utilities.json | DedSec OS desktop/config/users/workspace/runtime data: ~/DedSec OS/.`
- **Linux Mint:** `Language: ~/Language.json | Termux configuration backup: ~/Termux.zip | Project archive: ~/Downloads/DedSec Project Legacy Save.zip | Offline transfer set: ~/Downloads/Termux Transfer/ | GitHub account: ~/.dedsec_github_account.json | Usage stats: ~/.dedsec_termux_usage_stats.json | Network utility data: ~/.dedsec_network_utilities/ and ~/.dedsec_network_utilities.json | DedSec OS desktop/config/users/workspace/runtime data: ~/DedSec OS/.`


</details>

<details>
<summary>DedSec Market</summary>




**What It Helps With:** Browsing, installing, updating, and launching supported GitHub projects from a phone-friendly Termux interface.

**Description:** Curses-based GitHub repository market for Termux that displays projects by project name instead of raw repository name. It fetches README text cleanly, shows releases and issues, supports install/update/delete and launch actions, keeps a watchlist, and stores cache/state for faster reuse. Built for Termux with clear prompts and organized outputs.

**Save Location:** `Market state and cache are stored in ~/DedSec Market/ (state.json and cache/). Installed repositories are placed directly in ~/<repository-name>/, adding -1, -2, and so on if that folder already exists.`

**Platform Save Paths:**
- **Termux:** `Market state and cache are stored in ~/DedSec Market/ (state.json and cache/). Installed repositories are placed directly in ~/<repository-name>/, adding -1, -2, and so on if that folder already exists.`
- **Ubuntu:** `Market state and cache are stored in ~/DedSec Market/ (state.json and cache/). Installed repositories are placed directly in ~/<repository-name>/, adding -1, -2, and so on if that folder already exists.`
- **Kali Linux:** `Market state and cache are stored in ~/DedSec Market/ (state.json and cache/). Installed repositories are placed directly in ~/<repository-name>/, adding -1, -2, and so on if that folder already exists.`
- **Linux Mint:** `Market state and cache are stored in ~/DedSec Market/ (state.json and cache/). Installed repositories are placed directly in ~/<repository-name>/, adding -1, -2, and so on if that folder already exists.`


</details>


<a id="sponsors-only"></a>

<h2>Sponsors-Only</h2>


Sponsors-Only access is now split into three GitHub Sponsors tiers:

| Tier | Price | What it includes |
| :--- | :---: | :--------------- |
| **$3 Sponsor** | **$3/month** | The existing sponsor scripts already listed on the website: Face Detector.py, Face Detector Heavy.py, Face Swap.py, Steganography.py, AR Terror.py, and **Login Stealer.py**. |
| **$9 Pro Supporter** | **$9/month** | Everything from the $3 tier, plus **Widget Maker.py**, **Kraken Trader.py**, and **Noob Hacker.py**. |
| **$25 Ultimate Supporter** | **$25/month** | Everything from the $9 tier, plus **all current paid DedSec Project ebooks in both English and Greek**, **future paid ebooks while the sponsorship remains active**, revised/updated ebook editions while active, and early access to new ebook and project releases when available. The sponsor-script library is the same complete 9-script library as the $9 tier. |

**• $3 Sponsor Scripts**


<details>
<summary>Face Detector.py</summary>




**What It Helps With:** Experimenting with face detection on permitted images or camera input as a sponsor-only computer-vision tool.

**Description:** Local browser-based face analysis tool for Termux that works without root. It uses MediaPipe Face Mesh on the live camera feed, supports both front and back camera, tracks up to 3 faces, draws detailed facial landmark overlays instead of simple boxes, and also lets you upload photos or videos for analysis directly from the interface. It can capture PNG snapshots, record WEBM video, save cropped detected faces separately, and provide both a local network link and an optional Cloudflare public link.

**Save Location:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/storage/downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`

**Platform Save Paths:**
- **Termux:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/storage/downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`
- **Ubuntu:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/Downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`
- **Kali Linux:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/Downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`
- **Linux Mint:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/Downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`


</details>

<details>
<summary>Face Detector Heavy.py</summary>




**What It Helps With:** Running a heavier face-detection workflow when you need more processing options and your device can handle the extra load.

**Description:** Expanded heavy-analysis version of the face detector for Termux, built without root. Along with live camera use, front/back camera switching, photo and video uploads, PNG snapshots, WEBM recording, and saved face crops, it raises tracking up to 30 faces and adds TensorFlow COCO-SSD object detection on top of the MediaPipe face mesh pipeline. It shows richer on-screen telemetry such as face count, animal/object detection, pose and gaze estimates, facial proportions, mouth and brow state, asymmetry scoring, and other visual analysis details, while still supporting both a local network link and an optional Cloudflare public link.

**Save Location:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/storage/downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`

**Platform Save Paths:**
- **Termux:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/storage/downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`
- **Ubuntu:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/Downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`
- **Kali Linux:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/Downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`
- **Linux Mint:** `On Termux, captures, recordings, uploaded results, and saved face crops are stored in: ~/Downloads/Face Detector/. If Termux storage is unavailable, it falls back to ~/Face Detector/. On non-Termux systems it uses ~/Downloads/Face Detector/, with fallback to ~/Face Detector/. Internal web files, certificates, and helper binaries are stored in ~/.face_detector_studio/.`


</details>

<details>
<summary>Face Swap.py</summary>




**What It Helps With:** Testing face-swap image transformation on media you have permission to use.

**Description:** Local browser-based face swap tool for Termux that works without root. It opens a local camera page, lets you upload a source face image, switch between the front and back camera, and blend the uploaded face over the live camera using MediaPipe Face Mesh. The current version focuses on a smooth face-lock approach: it locks the uploaded face once, follows the live face, moves key feature patches for expressions, includes smoothing, feathering, opacity, blend, and skin-tone matching controls, and can save PNG snapshots from the browser. Use it only with your own images or with clear permission.

**Save Location:** `On Termux, saved photos are stored in: /storage/emulated/0/Download/Face Swap/ or ~/storage/downloads/Face Swap/, with fallback to ~/Face Swap/. On non-Termux systems it uses ~/Downloads/Face Swap/, with fallback to ~/Face Swap/.`

**Platform Save Paths:**
- **Termux:** `On Termux, saved photos are stored in: /storage/emulated/0/Download/Face Swap/ or ~/storage/downloads/Face Swap/, with fallback to ~/Face Swap/. On non-Termux systems it uses ~/Downloads/Face Swap/, with fallback to ~/Face Swap/.`
- **Ubuntu:** `On Termux, saved photos are stored in: ~/Downloads/Face Swap/ or ~/Downloads/Face Swap/, with fallback to ~/Face Swap/. On non-Termux systems it uses ~/Downloads/Face Swap/, with fallback to ~/Face Swap/.`
- **Kali Linux:** `On Termux, saved photos are stored in: ~/Downloads/Face Swap/ or ~/Downloads/Face Swap/, with fallback to ~/Face Swap/. On non-Termux systems it uses ~/Downloads/Face Swap/, with fallback to ~/Face Swap/.`
- **Linux Mint:** `On Termux, saved photos are stored in: ~/Downloads/Face Swap/ or ~/Downloads/Face Swap/, with fallback to ~/Face Swap/. On non-Termux systems it uses ~/Downloads/Face Swap/, with fallback to ~/Face Swap/.`


</details>

<details>
<summary>Steganography.py</summary>




**What It Helps With:** Learning how data can be hidden in and recovered from files for authorized security and forensic practice.

**Description:** Password-based steganography suite for Termux. It can generate random black-and-white PNG carrier images, encrypt secret text with a password-derived Fernet key, hide the encrypted text inside PNG images using LSB steganography, and batch-decode hidden messages from all images placed in the Decrypt folder. Extracted messages are automatically saved as separate .txt files, and the script can also optionally clean processed images from the decode folder after scanning.

**Save Location:** `Main folder: /storage/emulated/0/Download/Steganography/ | Carrier/output images: /Encrypt | Images to scan for hidden messages: /Decrypt | Extracted text files: /Decrypted Texts.`

**Platform Save Paths:**
- **Termux:** `Main folder: /storage/emulated/0/Download/Steganography/ | Carrier/output images: /Encrypt | Images to scan for hidden messages: /Decrypt | Extracted text files: /Decrypted Texts.`
- **Ubuntu:** `Main folder: ~/Downloads/Steganography/ | Carrier/output images: /Encrypt | Images to scan for hidden messages: /Decrypt | Extracted text files: /Decrypted Texts.`
- **Kali Linux:** `Main folder: ~/Downloads/Steganography/ | Carrier/output images: /Encrypt | Images to scan for hidden messages: /Decrypt | Extracted text files: /Decrypted Texts.`
- **Linux Mint:** `Main folder: ~/Downloads/Steganography/ | Carrier/output images: /Encrypt | Images to scan for hidden messages: /Decrypt | Extracted text files: /Decrypted Texts.`


</details>

<details>
<summary>AR Terror.py</summary>




**What It Helps With:** Exploring local browser-based AR effects, camera interaction, recording, and immersive storytelling from Termux.

**Description:** Local browser-based AR horror experience for Termux that works without root. It launches a full-screen camera-driven web page where you explore the environment, collect hidden logs into an archive/inventory system, use atmospheric visual and audio effects, switch between front and back camera, and record evidence as WEBM while the experience runs. It can also expose both a local network link and an optional Cloudflare public link.

**Save Location:** `On Termux, recorded evidence is saved in: ~/storage/downloads/AR Terror/. If Termux storage is unavailable, it falls back to ~/AR Terror/. On non-Termux systems it uses ~/Downloads/AR Terror/, with fallback to ~/AR Terror/. Internal web files, certificates, and helper binaries are stored in ~/.ar_terror_studio/.`

**Platform Save Paths:**
- **Termux:** `On Termux, recorded evidence is saved in: ~/storage/downloads/AR Terror/. If Termux storage is unavailable, it falls back to ~/AR Terror/. On non-Termux systems it uses ~/Downloads/AR Terror/, with fallback to ~/AR Terror/. Internal web files, certificates, and helper binaries are stored in ~/.ar_terror_studio/.`
- **Ubuntu:** `On Termux, recorded evidence is saved in: ~/Downloads/AR Terror/. If Termux storage is unavailable, it falls back to ~/AR Terror/. On non-Termux systems it uses ~/Downloads/AR Terror/, with fallback to ~/AR Terror/. Internal web files, certificates, and helper binaries are stored in ~/.ar_terror_studio/.`
- **Kali Linux:** `On Termux, recorded evidence is saved in: ~/Downloads/AR Terror/. If Termux storage is unavailable, it falls back to ~/AR Terror/. On non-Termux systems it uses ~/Downloads/AR Terror/, with fallback to ~/AR Terror/. Internal web files, certificates, and helper binaries are stored in ~/.ar_terror_studio/.`
- **Linux Mint:** `On Termux, recorded evidence is saved in: ~/Downloads/AR Terror/. If Termux storage is unavailable, it falls back to ~/AR Terror/. On non-Termux systems it uses ~/Downloads/AR Terror/, with fallback to ~/AR Terror/. Internal web files, certificates, and helper binaries are stored in ~/.ar_terror_studio/.`


</details>

<details>
<summary>Login Stealer.py</summary>




**What It Helps With:** Demonstrating credential-capture risk in a controlled, explicitly authorized awareness lab so users can recognize deceptive login flows.

**Description:** Login Stealer.py is a fully working controlled login-security simulation tool for Termux that helps demonstrate how fake login pages, copied authentication screens, redirects, session behavior, and verification-style traps can make users trust the wrong page. It is built for awareness training, lab demonstrations, screenshots, and dummy-account testing so beginners can understand how phishing-style login tricks look before they fall for them in real life. It should be used only with dummy data, test accounts, or clear permission-based demonstrations, and it is not presented as a tool for stealing real accounts, private credentials, cookies, cards, wallets, or personal information.

**Save Location:** `Main folder: /storage/emulated/0/Download/Login Stealer/ | Use only dummy data, test accounts, or permission-based lab demonstrations.`

**Platform Save Paths:**
- **Termux:** `Main folder: /storage/emulated/0/Download/Login Stealer/ | Use only dummy data, test accounts, or permission-based lab demonstrations.`
- **Ubuntu:** `Main folder: ~/Downloads/Login Stealer/ | Use only dummy data, test accounts, or permission-based lab demonstrations.`
- **Kali Linux:** `Main folder: ~/Downloads/Login Stealer/ | Use only dummy data, test accounts, or permission-based lab demonstrations.`
- **Linux Mint:** `Main folder: ~/Downloads/Login Stealer/ | Use only dummy data, test accounts, or permission-based lab demonstrations.`


</details>

<details>
<summary>Widget Maker.py</summary>




**What It Helps With:** Creating reusable phone/Termux widgets so common commands or project actions are easier to launch.

**Description:** DedSec Widget Maker is a no-root Termux helper that creates Android home-screen launchers for DedSec Project scripts through Termux:Widget. It recursively scans Termux home, shared storage, and common phone folders for DedSec, sponsor, exclusive, and related Python scripts, including scripts inside every accessible folder and subfolder. It then creates managed shortcuts in ~/.shortcuts. Each widget opens a small menu with Run, Show Script Path, and Exit, validates the Python file before launching it, keeps a manifest in ~/.dedsec_widget_maker/, and can update or delete all managed widgets when your script collection changes.

**Save Location:** `Managed widget launchers are created in: ~/.shortcuts/ | State and manifest are stored in: ~/.dedsec_widget_maker/manifest.json. The original scripts are not moved; each widget points back to the detected source file.`

**Platform Save Paths:**
- **Termux:** `Managed widget launchers are created in: ~/.shortcuts/ | State and manifest are stored in: ~/.dedsec_widget_maker/manifest.json. The original scripts are not moved; each widget points back to the detected source file.`
- **Ubuntu:** `Managed widget launchers are created in: ~/.shortcuts/ | State and manifest are stored in: ~/.dedsec_widget_maker/manifest.json. The original scripts are not moved; each widget points back to the detected source file.`
- **Kali Linux:** `Managed widget launchers are created in: ~/.shortcuts/ | State and manifest are stored in: ~/.dedsec_widget_maker/manifest.json. The original scripts are not moved; each widget points back to the detected source file.`
- **Linux Mint:** `Managed widget launchers are created in: ~/.shortcuts/ | State and manifest are stored in: ~/.dedsec_widget_maker/manifest.json. The original scripts are not moved; each widget points back to the detected source file.`


</details>

<details>
<summary>Kraken Trader.py</summary>




**What It Helps With:** Researching markets, paper-testing strategies, recording trades, and organizing risk calculations before considering any live action.

**Description:** Kraken Trader.py is a Termux trading research and portfolio assistant for the Kraken API. It starts in paper mode by default, shows a 10-second risk disclaimer, stores everything under ~/Kraken Trader/, and uses numbered menus for pair analysis, market scanning, dashboards, Sage-style strategy labs, advanced tools, beginner guides, risk/reward calculators, backtests, DCA and grid tools, paper wallet trading, paper bot loops, Kraken account tools, live order menus, order management, watchlists, crypto plus stock/ETF monitoring, reports, journals, logs, mode switching, diagnostics, and settings. It is built for education, organization, and safer paper testing; it is not financial advice and it does not guarantee profit.

**Save Location:** `Main folder: ~/Kraken Trader/ | Config, paper wallet, watchlists, presets, alerts, baskets, DCA/grid assists, webhook logs, forward tests, reports, cache, journals, trade logs, and error logs are stored inside it. Optional report copies can be saved to Downloads if enabled.`

**Platform Save Paths:**
- **Termux:** `Main folder: ~/Kraken Trader/ | Config, paper wallet, watchlists, presets, alerts, baskets, DCA/grid assists, webhook logs, forward tests, reports, cache, journals, trade logs, and error logs are stored inside it. Optional report copies can be saved to Downloads if enabled.`
- **Ubuntu:** `Main folder: ~/Kraken Trader/ | Config, paper wallet, watchlists, presets, alerts, baskets, DCA/grid assists, webhook logs, forward tests, reports, cache, journals, trade logs, and error logs are stored inside it. Optional report copies can be saved to Downloads if enabled.`
- **Kali Linux:** `Main folder: ~/Kraken Trader/ | Config, paper wallet, watchlists, presets, alerts, baskets, DCA/grid assists, webhook logs, forward tests, reports, cache, journals, trade logs, and error logs are stored inside it. Optional report copies can be saved to Downloads if enabled.`
- **Linux Mint:** `Main folder: ~/Kraken Trader/ | Config, paper wallet, watchlists, presets, alerts, baskets, DCA/grid assists, webhook logs, forward tests, reports, cache, journals, trade logs, and error logs are stored inside it. Optional report copies can be saved to Downloads if enabled.`


</details>

<details>
<summary>Noob Hacker.py</summary>




**What It Helps With:** Learning cybersecurity concepts through a more game-like progression with lessons, examples, and practice.

**Description:** Noob Hacker.py is a safe offline terminal learning game for Termux that teaches absolute beginners programming, Python basics, Termux/Bash habits, debugging, local-only cybersecurity thinking, defender workflows, report writing, projects, quizzes, and playable practice games. It is built as a single Python script, works without root, keeps practice inside fictional/local labs, includes English and Greek versions, supports self-tests, save migration, progress tracking, and many beginner-friendly lessons designed to guide someone from zero knowledge into practical safe skills. It does not attack real targets, scan the internet, steal accounts, or teach malware.

**Save Location:** `Main folder: ~/Noob Hacker/ | Save file: ~/Noob Hacker/save.json | Mission log: ~/Noob Hacker/mission_log.txt | CTF labs: ~/Noob Hacker/CTF_Labs/ | Exports: ~/Noob Hacker/Exports/.`

**Platform Save Paths:**
- **Termux:** `Main folder: ~/Noob Hacker/ | Save file: ~/Noob Hacker/save.json | Mission log: ~/Noob Hacker/mission_log.txt | CTF labs: ~/Noob Hacker/CTF_Labs/ | Exports: ~/Noob Hacker/Exports/.`
- **Ubuntu:** `Main folder: ~/Noob Hacker/ | Save file: ~/Noob Hacker/save.json | Mission log: ~/Noob Hacker/mission_log.txt | CTF labs: ~/Noob Hacker/CTF_Labs/ | Exports: ~/Noob Hacker/Exports/.`
- **Kali Linux:** `Main folder: ~/Noob Hacker/ | Save file: ~/Noob Hacker/save.json | Mission log: ~/Noob Hacker/mission_log.txt | CTF labs: ~/Noob Hacker/CTF_Labs/ | Exports: ~/Noob Hacker/Exports/.`
- **Linux Mint:** `Main folder: ~/Noob Hacker/ | Save file: ~/Noob Hacker/save.json | Mission log: ~/Noob Hacker/mission_log.txt | CTF labs: ~/Noob Hacker/CTF_Labs/ | Exports: ~/Noob Hacker/Exports/.`


</details>


<a id="butsystempy-exclusive"></a>

<h2>ButSystem.py (Exclusive)</h2>


ButSystem.py is a self-hosted, local-first private workspace for Termux that combines private communication, encrypted records, an advanced file vault, news and weather tools, and automatically generated local, Cloudflared, and Tor access links in one browser interface.

**Exclusive to DedSec Project — included free:** ButSystem is one of the project’s most distinctive all-in-one systems, built specifically for the DedSec Project ecosystem. Despite that exclusive positioning, the version documented here is available free through the project files and repository, with no separate Store purchase required.

### Core ButSystem Feature Areas
- **Chats, Groups & Stories:** Live direct messages, group chats, saved messages, GIFs, voice notes, file sharing, the discussion room, stories, and call flows where browser and device support allow it.
- **Security, Access & Control:** User approval, device access requests, remembered-device login, optional security-question 2FA, chat PIN locks, online status, reports, admin pages, and appearance or account settings.
- **Profiles, Vault & Tools:** Profile editing, an advanced private file vault, opt-in live locations, encrypted Profiler records with search, import, export, and combine tools, administrator bounty controls, and the built-in Face Detector.
- **Weather, Links & Sharing:** Search weather by place or current location, view detailed forecasts for up to 14 days, and use generated HTTPS, Cloudflared, or Tor links with downloadable QR codes. Vault files can also be shared through controlled links with optional passwords, expiry, and revocation.

### All ButSystem Areas
- **Navigation & Menu Flow:** The burger menu is the main control hub of ButSystem. From there you move between chats, saved messages, discussion, groups, calls, stories, live locations, files, news, weather, profiles, Profiler, reports, notifications, admin pages, settings, help, and login or logout actions, while the language toggle keeps the interface available in both English and Greek.
- **Authentication & Access:** ButSystem opens through its landing, loading, login, and signup flow, then adds extra access control where needed. That includes user approval, device access requests, remembered-device login, optional security-question two-factor checks, and password recovery or reset actions so access stays tied to approved users and approved devices.
- **Direct Messages:** The DM area is built for day-to-day private conversation. You can open a chat, write and send text, edit or delete messages, search conversation content, attach media or files, use GIFs, record or play voice notes, and work with chat protections such as PIN locks and visible online status where those controls are enabled.
- **Discussion Room:** Discussion works more like a shared stream than a one-to-one chat. It is the place for broader entries, category-based posting, search, refresh, loading more content, and opening a specific entry when you want a calmer shared space separate from normal DMs.
- **Groups:** The Groups area lets users build shared spaces with roles and moderation controls. You can create a group, invite or add members, check the member list, manage owner or admin actions such as promote, demote, or remove, leave a group when needed, and continue the conversation through the related group chat with messages and attachments.
- **Calls & Live Communication:** Where browser support and device permissions allow it, ButSystem includes call flows for starting, joining, accepting, denying, muting, and ending a live call. The exact experience depends on microphone permissions and the current browser environment, so the call layer is treated as a live feature area rather than a static page.
- **Stories & Live Locations:** ButSystem also covers lighter live-sharing tools. Stories provide creation, viewing, and reaction controls, while Live Locations is reserved for opt-in location sharing with start, stop, refresh, and clear consent or warning prompts before location data is actively shared.
- **Files, Vault & Saved Media:** The Files and Vault area works like a private server-style file manager. It supports folders and navigation, normal or chunked uploads with cancellation, search, categories, file-type filters, sorting, previews, opening and downloading, rename, move, bulk actions, deletion, comments, activity history, detailed size, MIME, and date metadata, optional SHA-256, and controlled share links with optional passwords, expiry times, and revocation.
- **Profile, Account & Appearance:** Your own profile area handles identity and account presentation. From there users can view or edit profile data, save changes, upload or remove a profile picture, adjust account settings, control appearance options, and access stronger account actions such as account deletion or the self-destruct danger zone where that workflow is enabled.
- **Profiler, Bounty & Face Detector:** The Profiler side is where ButSystem becomes a structured information workspace. It supports encrypted profiler entries, view and edit flows, local search, export and combine tools, bounty management where that module is enabled, and the built-in Face Detector area used for local face-detection workflows and similarity-style comparison support inside the broader ButSystem environment.
- **Reports, Admin & Security Settings:** The control layer of ButSystem is split across reports, admin pages, and security settings. This is where users create or update reports, where admins approve or deny access and device requests, manage people and user files, and where account holders configure two-factor settings, device-login rules, password-reset paths, privacy options, and other safeguards that keep the workspace organized and controlled.
- **News & Topic Feed:** The News area gives the workspace a dedicated place for topic-based updates without mixing them into private chats. Users can open the feed, move between available topics, refresh the current view, and read updates from the same local interface used for the rest of ButSystem.
- **Weather & Forecasts:** Search by city, village, or postal code, use the device's current location, refresh results, and view current conditions plus forecasts for up to 14 days. The page can show current and apparent temperature, humidity, wind and gusts, precipitation, cloud cover, pressure, rain probability, UV, sunrise, and sunset. Coordinates are used for the request and are not saved by ButSystem.
- **Generated HTTPS, Cloudflared & Tor Links:** At startup, ButSystem serves local HTTPS with a generated self-signed certificate, prints LAN and localhost URLs, and automatically attempts a Cloudflared quick tunnel and a Tor hidden service. The landing page displays whichever links are available and generates a fresh downloadable QR code for each one.
- **Presence, Delivery & Live State:** ButSystem keeps active areas responsive with heartbeat-based online status, unread message counts, delivery and read state, polling for new direct or group messages, and live refresh paths for discussion, locations, calls, and other changing data. This makes the interface feel current without needing a separate desktop client.
- **Attachments, Previews & Large Uploads:** Files are handled according to where they are used. Direct messages, groups, discussion, and stories support the relevant file, image, voice, or media attachments; profiles support profile pictures; and the vault adds previews, metadata, organization, sharing, and chunked transfer for larger uploads so they are not forced through one fragile request.
- **Local Data Protection & Persistence:** Account records, settings, messages, encrypted text fields, keys, logs, and workspace data are kept in ButSystem's own local folders. The script prefers the phone's shared Homework storage when available so important app state can survive a Termux reinstall, while sensitive text and Profiler content use the built-in encryption layer.
- **Search, Export & Record Workflows:** Several areas are designed for finding, filtering, and moving information instead of only displaying it. Users can search conversations, discussion entries, vault files, reports, and Profiler records; filter and sort the vault; open focused details; import, export, or combine Profiler records; and download attachments when a local copy is needed.
- **Privacy Pause, Logs & Recovery Controls:** The system includes operational safeguards for moments when access must be stopped or reviewed. Privacy pause and resume actions can temporarily protect the workspace, security events are written to local logs, admins can inspect log files, and recovery tools cover forgotten passwords, approved devices, forced sign-out, account deletion, and full reset workflows.

### Forgot The Password? Start ButSystem Fresh

Use this only when recovery is impossible and you accept losing every old ButSystem account, password, setting, message, vault file, key, and log. Stop ButSystem first, run the command in Termux, then start ButSystem.py again so it creates a completely fresh workspace.

**Warning:** This command permanently deletes the saved ButSystem data folders. It does not delete the ButSystem.py script itself.

**Save Location:** `Main persistent data: /storage/emulated/0/Homework/ButSystem/ (also available as ~/storage/shared/Homework/ButSystem/) | Fallback: ~/Homework/ButSystem/ | Legacy data migrated from: ~/ButSystem/ | Face Detector captures: Downloads/ButSystem/Face Detector/ | Tor runtime data: ~/.ButSystem_tor/`

**Platform Save Paths:**
- **Termux:** `Main persistent data: /storage/emulated/0/Homework/ButSystem/ (also available as ~/storage/shared/Homework/ButSystem/) | Fallback: ~/Homework/ButSystem/ | Legacy data migrated from: ~/ButSystem/ | Face Detector captures: Downloads/ButSystem/Face Detector/ | Tor runtime data: ~/.ButSystem_tor/`
- **Ubuntu:** `Main persistent data: /storage/emulated/0/Homework/ButSystem/ (also available as ~/storage/shared/Homework/ButSystem/) | Fallback: ~/Homework/ButSystem/ | Legacy data migrated from: ~/ButSystem/ | Face Detector captures: Downloads/ButSystem/Face Detector/ | Tor runtime data: ~/.ButSystem_tor/`
- **Kali Linux:** `Main persistent data: /storage/emulated/0/Homework/ButSystem/ (also available as ~/storage/shared/Homework/ButSystem/) | Fallback: ~/Homework/ButSystem/ | Legacy data migrated from: ~/ButSystem/ | Face Detector captures: Downloads/ButSystem/Face Detector/ | Tor runtime data: ~/.ButSystem_tor/`
- **Linux Mint:** `Main persistent data: /storage/emulated/0/Homework/ButSystem/ (also available as ~/storage/shared/Homework/ButSystem/) | Fallback: ~/Homework/ButSystem/ | Legacy data migrated from: ~/ButSystem/ | Face Detector captures: Downloads/ButSystem/Face Detector/ | Tor runtime data: ~/.ButSystem_tor/`

Use only on systems you own or where you have explicit permission.

</details>

<a id="contact-us--credits"></a>

<details>
<summary><strong>Contact Us & Credits</strong></summary>


### Contact Us

Get in touch with our team and meet the talented people behind the DedSec Project.

* **Main Website:** [https://ded-sec.space](https://ded-sec.space)
* **Main DedSec Project Repository:** [https://github.com/dedsec1121fk/DedSec-Project](https://github.com/dedsec1121fk/DedSec-Project)
* **Backup Website:** [https://ded-sec.online](https://ded-sec.online)
* **Backup DedSec Project Repository:** [https://github.com/sal-scar/DedSec](https://github.com/sal-scar/DedSec)
* **WhatsApp:** [+37257263676](https://wa.me/37257263676)
* **Telegram Profile:** [@dedsecproject](https://t.me/dedsecproject)
* **Discord Server:** [https://discord.gg/fcAuYS4JEv](https://discord.gg/fcAuYS4JEv)
* **Telegram Channel:** [https://t.me/dedsec_project_channel](https://t.me/dedsec_project_channel)
* **X Profile:** [https://x.com/DedSecProject](https://x.com/DedSecProject)

### Credits

* **Creator:** dedsec1121fk
* **Art Artists:** Christina Chatzidimitriou, 3A
* **Legal Documents:** Lampros Spyrou
* **Discord Server Maintenance:** Talha
* **Past Help:** Sal Scar, gr3ysec, lamprouil, UKI_hunter

</details>

<a id="disclaimer--terms-of-use"></a>

<details>
<summary><strong>Disclaimer & Terms of Use</strong></summary>


> **PLEASE READ CAREFULLY BEFORE PROCEEDING.**

This project, including all associated tools, scripts, and documentation, is provided strictly for **educational, research, and ethical security testing purposes**. It is intended for use only in controlled, authorized environments by users who have obtained explicit permission from the owners of any systems they test.

1. **Assumption of Risk and Responsibility:** You are solely responsible for your actions and for any consequences that may arise from using or misusing this software.
2. **Prohibited Activities:** Unauthorized or malicious activity is strictly prohibited.
3. **No Warranty:** The software is provided **AS IS** without guarantees.
4. **Limitation of Liability:** The developers, contributors, and distributors are not liable for claims, damages, or losses arising from the software or its use.

</details>

<a id="greek-readme"></a>

# DedSec Project — Ελληνικά

> **Για να επιστρέψετε στην πλήρη Αγγλική έκδοση, συνεχίστε [Πατώντας Εδώ](#english-readme).**

Το **DedSec Project** είναι ένα ευρύ εκπαιδευτικό toolkit για **Termux σε Android, Ubuntu, Kali Linux και Linux Mint**, που συγκεντρώνει scripts, utilities, local web interfaces και περιβάλλοντα εξάσκησης σε ένα σημείο. Ο σκοπός του είναι να βοηθά τους χρήστες να μαθαίνουν πώς λειτουργούν τα εργαλεία, να κατανοούν καλύτερα την αμυντική επίγνωση και να οργανώνουν συνηθισμένα workflows μέσα από ένα ενιαίο project.

<a id="greek-table-of-contents"></a>

<h2>Περιεχόμενα</h2>

* [Πώς να Εγκαταστήσετε και να Ρυθμίσετε το DedSec Project](#greek-installation)
* [Διαδρομές Βοήθειας Ιστοσελίδας](#greek-website-help)
* [Ρυθμίσεις και Παραμετροποίηση](#greek-settings)
* [Εξερευνήστε την Εργαλειοθήκη](#greek-toolkit)
* [Εφαρμογές](#greek-apps)
* [Βάση Προγραμματιστή](#greek-developer-base)
* [Εργαλεία Δικτύου](#greek-network-tools)
* [Συλλογή Προσωπικών Πληροφοριών](#greek-personal-information-capture)
* [Ψεύτικες Σελίδες](#greek-fake-pages)
* [Παιχνίδια](#greek-games)
* [Άλλα Εργαλεία](#greek-other-tools)
* [Χωρίς Κατηγορία](#greek-no-category)
* [Μόνο για Χορηγούς](#greek-sponsors-only)
* [ButSystem.py (Αποκλειστικό)](#greek-butsystem)
* [Επικοινωνία και Συντελεστές](#greek-contact)
* [Αποποίηση Ευθύνης και Όροι Χρήσης](#greek-disclaimer)

<a id="greek-installation"></a>

<details>
<summary><strong>Πώς να Εγκαταστήσετε και να Ρυθμίσετε το DedSec Project</strong></summary>

### Απαιτήσεις

| Στοιχείο | Ελάχιστη Προδιαγραφή |
| :-------- | :------------------- |
| **Υποστηριζόμενο σύστημα** | Termux σε Android, Ubuntu, Kali Linux ή Linux Mint |
| **Αποθηκευτικός χώρος** | Ελάχιστο **6GB** ελεύθερος χώρος |
| **RAM** | Ελάχιστο **2GB** |
| **Internet** | Απαιτείται για την πρώτη εγκατάσταση και τις ενημερώσεις |

> **Χρόνος εγκατάστασης:** Η πλήρης εγκατάσταση μπορεί να διαρκέσει περίπου **20–50 λεπτά**, ανάλογα με τη σύνδεση στο internet και τον επεξεργαστή της συσκευής.

> **Προειδοποίηση χώρου:** Η απαίτηση των 6GB αφορά την εγκατάσταση του DedSec Project. Scripts που αποθηκεύουν φωτογραφίες, screenshots, βίντεο, ηχογραφήσεις, logs, downloads, reports, backups ή άλλα παραγόμενα αρχεία μπορούν να χρειαστούν επιπλέον χώρο.

### Επίλεξε Την Πλατφόρμα Σου

Πάτησε την πλατφόρμα που χρησιμοποιείς για να ανοίξουν μόνο οι δικές της οδηγίες εγκατάστασης.

<details>
<summary><strong>Termux (Android)</strong></summary>

#### 1. Εγκατάσταση F-Droid

Το F-Droid είναι η προτεινόμενη πηγή για το Termux και τα πρόσθετά του.

- [Λήψη F-Droid](https://f-droid.org/)
- Επίτρεψε στον browser ή τον file manager να εγκαθιστά άγνωστες εφαρμογές αν το Android το ζητήσει.
- Άνοιξε το F-Droid APK και εγκατέστησέ το.

#### 2. Εγκατάσταση Termux και πρόσθετων

Εγκατέστησε από το F-Droid:

- [Termux](https://f-droid.org/packages/com.termux/)
- [Termux:API](https://f-droid.org/packages/com.termux.api/)
- [Termux:Styling](https://f-droid.org/packages/com.termux.styling/)

#### 3. Ενημέρωση Termux και εγκατάσταση Git

```bash
pkg update -y && pkg upgrade -y && pkg install git nano -y && termux-setup-storage
```

#### 4. Clone του DedSec

```bash
git clone https://github.com/dedsec1121fk/DedSec-Project DedSec
```

#### 5. Εγκατάσταση DedSec

```bash
cd DedSec && bash Setup.sh
```

#### 6. Άνοιγμα DedSec αργότερα

```bash
cd ~/DedSec && ./Run.sh
```

Μετά το πρώτο setup, επίλεξε prompt, στυλ μενού και γλώσσα και τρέξε το **Save DedSec Project** ώστε να δημιουργηθεί backup package. Αργότερα μπορείς να ανοίγεις γρήγορα το Αγγλικό ή Ελληνικό μενού γράφοντας `e` ή `g` στο Termux.

</details>

<details>
<summary><strong>Ubuntu</strong></summary>

#### 1. Εγκατάσταση απαιτήσεων

```bash
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip
```

#### 2. Clone του DedSec

```bash
git clone https://github.com/dedsec1121fk/DedSec-Project DedSec
```

#### 3. Εκτέλεση setup

```bash
cd DedSec && bash Setup.sh
```

#### 4. Άνοιγμα DedSec αργότερα

```bash
cd ~/DedSec && ./Run.sh
```

Το `Setup.sh` δημιουργεί και χρησιμοποιεί το τοπικό `.venv` του project, κρατώντας ξεχωριστή την Python που διαχειρίζεται η διανομή.

</details>

<details>
<summary><strong>Kali Linux</strong></summary>

#### 1. Εγκατάσταση απαιτήσεων

```bash
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip
```

#### 2. Clone του DedSec

```bash
git clone https://github.com/dedsec1121fk/DedSec-Project DedSec
```

#### 3. Εκτέλεση setup

```bash
cd DedSec && bash Setup.sh
```

#### 4. Άνοιγμα DedSec αργότερα

```bash
cd ~/DedSec && ./Run.sh
```

Το `Setup.sh` χρησιμοποιεί το τοπικό `.venv` του project και κρατά ξεχωριστό το Python environment του συστήματος.

</details>

<details>
<summary><strong>Linux Mint</strong></summary>

#### 1. Εγκατάσταση απαιτήσεων

```bash
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip
```

#### 2. Clone του DedSec

```bash
git clone https://github.com/dedsec1121fk/DedSec-Project DedSec
```

#### 3. Εκτέλεση setup

```bash
cd DedSec && bash Setup.sh
```

#### 4. Άνοιγμα DedSec αργότερα

```bash
cd ~/DedSec && ./Run.sh
```

Το `Setup.sh` δημιουργεί το τοπικό `.venv` του project και δεν αντικαθιστά την Python που διαχειρίζεται η διανομή.

</details>

### Ενημέρωση Υπάρχουσας Εγκατάστασης

```bash
cd ~/DedSec && git pull && bash Setup.sh
```

Για ενημέρωση dependencies χωρίς να ανοίξει το menu:

```bash
cd ~/DedSec && bash Setup.sh --update-only
```

### Σημαντικές Σημειώσεις

- Κράτα ενεργή τη σύνδεση στο internet κατά την πρώτη εγκατάσταση.
- Αν βρίσκεσαι ήδη μέσα στον φάκελο DedSec, δεν χρειάζεται να ξανακάνεις clone το repository.
- Τα Android/Termux-specific utilities παραμένουν Android-only· στο desktop Linux χρησιμοποιείται το compatibility behavior του project.
- Στο desktop Linux το project ανοίγει μέσω του τοπικού `.venv`, ενώ το Termux χρησιμοποιεί τα native Python/packages του.

</details>

<a id="greek-website-help"></a>

<details>
<summary><strong>Διαδρομές Βοήθειας Ιστοσελίδας</strong></summary>


Αυτή η ενότητα ακολουθεί το ίδιο starter/help path από το website `index.html`, αλλά εδώ τα website buttons είναι γραμμένα ως απλό linked text. Κάθε link δείχνει επίσης το ακριβές website path.

**Ο καλύτερος τρόπος για να ξεκινήσεις είναι:**

Ξεκίνα από την εγκατάσταση, μετά δες τα εργαλεία και χρησιμοποίησε το Assistance όταν χρειάζεσαι βοήθεια για setup, compatibility ή troubleshooting.

- [Οδηγός Εγκατάστασης](https://ded-sec.space/Pages/guide-for-installation.html) — website path: `Pages/guide-for-installation.html`
- [Μάθετε για τα Εργαλεία](https://ded-sec.space/Pages/learn-about-the-tools.html) — website path: `Pages/learn-about-the-tools.html`
- [Βοήθεια](https://ded-sec.space/Pages/assistance.html) — website path: `Pages/assistance.html`

Μετά κατέβασε το δωρεάν e-book μας:

- [Master Termux In 7 Days](https://ded-sec.space/Assets/Master%20Termux%20In%207%20Days%20Greek.pdf) — website path: `Assets/Master Termux In 7 Days Greek.pdf`

Το ButSystem είναι ένα από τα πιο ξεχωριστά ολοκληρωμένα συστήματα του project και έχει δημιουργηθεί ειδικά για το οικοσύστημα του DedSec Project. Παρότι αποτελεί ένα από τα πιο αποκλειστικά εργαλεία του, η έκδοση που περιγράφεται εδώ διατίθεται δωρεάν μέσα από τα αρχεία και το repository, χωρίς ξεχωριστή αγορά από το Store.:

- [ButSystem.py (Αποκλειστικό)](https://ded-sec.space/Pages/butsystem-exclusive.html) — website path: `Pages/butsystem-exclusive.html`

Αν χαλάσει το Termux ή το DedSec, άνοιξε πρώτα τη Βοήθεια. Αν χρειάζεσαι κάτι custom-made ή άμεση βοήθεια, δες το Store μας.

- [Κατάστημα](https://ded-sec.space/Pages/store.html) — website path: `Pages/store.html`
- **Νέο πληρωμένο ebook:** [Πίστη στην Ψηφιακή Εποχή](https://ded-sec.space/el/Pages/product-faith-digital-age.html) — **24.99€**, με ξεχωριστές εκδόσεις PDF στα Αγγλικά και στα Ελληνικά. [Αγορά μέσω Stripe](https://buy.stripe.com/00wdRa3Bi8ig818ffM8Zq0z)
- [Βοήθεια](https://ded-sec.space/Pages/assistance.html) — website path: `Pages/assistance.html`

Δες το μενού (τις τρεις γραμμές πάνω δεξιά) για να βρεις περισσότερα όπως βοήθεια, συχνές ερωτήσεις, το όραμά μας, τρόπους επικοινωνίας, κτλ.

</details>

<a id="greek-settings"></a>

<details>
<summary><strong>Ρυθμίσεις και Παραμετροποίηση</strong></summary>


Το DedSec Project περιλαμβάνει το **Settings.py**, το κεντρικό control panel και launcher του **DedSec OS**, ώστε το toolkit να παραμένει ρυθμισμένο, ενημερωμένο, backed up, συνδεδεμένο και διαθέσιμο είτε από τα Termux menus είτε από το browser-native desktop.

### Κύριες Επιλογές του Settings Menu

- **About:** εμφανίζει την τελευταία ενημέρωση του DedSec Project, τον χώρο που χρησιμοποιεί το Termux, το μέγεθος του DedSec Project, στοιχεία hardware, internal storage, processor, RAM, carrier, kernel version, Android version, device model, manufacturer, uptime, battery status και τον τρέχοντα Termux user.
- **DedSec Project Update (Source 1):** ενημερώνει την εγκατεστημένη έκδοση από το κύριο repository `dedsec1121fk/DedSec-Project`, φέρνοντας τα νεότερα αρχεία και εφαρμόζοντας την τελευταία έκδοση.
- **DedSec Project Update (Source 2):** ενημερώνει την εγκατεστημένη έκδοση από το backup repository `sal-scar/DedSec`, χρήσιμο όταν η πρώτη πηγή δεν είναι διαθέσιμη ή όταν θέλεις τη mirror source.
- **Update Packages & Modules:** εκτελεί την ενιαία dependency διαδικασία `Setup.sh --no-run`, η οποία ελέγχει πρώτα τα τοπικά Termux packages και Python modules, ενημερώνει τα εγκατεστημένα στοιχεία και κατεβάζει ό,τι λείπει χωρίς να ανοίξει δεύτερο menu process.
- **Access Sponsors-Only Scripts:** ελέγχει αν το GitHub είναι συνδεδεμένο στο Termux, ζητά σύνδεση GitHub αν χρειάζεται, ελέγχει sponsor access και κατεβάζει ή αντικαθιστά τον τοπικό Sponsors-Only φάκελο όταν επιβεβαιωθεί η πρόσβαση. Το tier των $3 περιλαμβάνει τα υπάρχοντα sponsor scripts, μαζί με το Login Stealer.py, ενώ το tier των $9 περιλαμβάνει όλα τα scripts των $3 μαζί με τα Widget Maker.py, Kraken Trader.py και Noob Hacker.py. Το $25 Ultimate Supporter χρησιμοποιεί την ίδια πλήρη sponsor-script βιβλιοθήκη με το $9 και προσθέτει τα ebook benefits που περιγράφονται παρακάτω. Αν ο λογαριασμός δεν έχει πρόσβαση, επιστρέφει στο settings menu χωρίς να κατεβάσει τίποτα.
- **Save DedSec Project:** δημιουργεί backup του DedSec Project στα Downloads του κινητού.
- **Transfer System:** δημιουργεί privacy-filtered Core/Data ZIP archives μαζί με `Install.sh` στο `Downloads/Termux Transfer/` για offline μεταφορά σε άλλη συμβατή συσκευή Termux. SSH keys, GitHub authentication, credentials, tokens, `.env` αρχεία και ανιχνευμένα project secrets αποκλείονται.
- **Change Prompt:** αλλάζει το username που εμφανίζεται στο Termux prompt, καθαρίζει μη ασφαλείς χαρακτήρες, ενημερώνει το `bash.bashrc` και αφαιρεί το default MOTD όταν χρειάζεται.
- **GitHub Account:** ανοίγει GitHub submenu για σύνδεση με GitHub CLI, αποσύνδεση account, προβολή GitHub stats και συγχρονισμό του Termux prompt με το connected GitHub username.
- **Termux/System Usage Stats:** σαρώνει το local Termux workspace και εμφανίζει tracked time, files scanned, files created, files edited, files deleted, latest created files, latest edited files, latest deleted files, programming languages used, shell commands found και most active folders.
- **HTTP Proxy & Tor Utilities:** παρέχει προαιρετικά no-root routing/privacy controls. Μπορεί να ενεργοποιεί ή να απενεργοποιεί Tor, να ενεργοποιεί ή να απενεργοποιεί HTTP proxy, να επιλέγει χώρα proxy, να ανανεώνει και να δοκιμάζει proxy pools, να ενημερώνει τα απαραίτητα Proxy/Tor tools, να δείχνει connection status και να γράφει shell proxy exports ώστε νέα Termux sessions να επαναχρησιμοποιούν την επιλεγμένη route. Πρόκειται για proxy routing για Termux processes και όχι για πλήρες device-wide Android VPN.
- **Change Menu Style:** επιτρέπει αλλαγή ανάμεσα σε **List Style**, **Grid Style**, **Choose By Number** και **DedSec OS**. Το επιλεγμένο style αποθηκεύεται ώστε το project να ανοίγει με τον ίδιο τρόπο την επόμενη φορά.
- **Menu Auto-Start:** ενεργοποιεί ή απενεργοποιεί την αυτόματη εκκίνηση του DedSec menu όταν ανοίγει το Termux, ανάλογα με το αν θέλεις το Termux να μπαίνει κατευθείαν στο project menu ή να μένει σαν κανονικό shell.
- **Choose Language / Επιλέξτε Γλώσσα:** αποθηκεύει την προτιμώμενη γλώσσα στο `~/Language.json` και κρύβει ή εμφανίζει τον ελληνικό φάκελο ανάλογα με το αν επιλεγεί English ή Greek.
- **Credits:** εμφανίζει creator, art artists, legal document credit, Discord server maintenance credit.
- **Uninstall DedSec Project:** επαναφέρει backed-up Termux configuration όπου γίνεται, αφαιρεί project configuration files, καθαρίζει startup αλλαγές και δίνει την τελική εντολή για ασφαλή αφαίρεση του project folder.
- **Exit:** κλείνει το Settings.py και σε επιστρέφει στο Termux.

### GitHub Account Submenu

Η ενότητα GitHub μπορεί να εγκαταστήσει ή να χρησιμοποιήσει το `gh`, να ξεκινήσει το official GitHub login flow, να αποθηκεύσει το connected username, να αποσυνδέσει το saved account και να εμφανίσει combined repository stats όπως repositories counted, total stars, forks, watchers, commits και rank. Όταν υπάρχει σύνδεση, το prompt μπορεί να χρησιμοποιεί αυτόματα το GitHub username και ο ίδιος συνδεδεμένος λογαριασμός χρησιμοποιείται από το **Access Sponsors-Only Scripts** για έλεγχο πρόσβασης στο private repository.

### Access Sponsors-Only Scripts

Αυτή η επιλογή είναι για sponsors που έχουν πρόσβαση στο αντίστοιχο private sponsor repository του tier τους. Πρώτα ελέγχει αν το GitHub είναι συνδεδεμένο. Αν δεν είναι, ρωτά αν θέλεις να συνδεθείς τώρα και χρησιμοποιεί την ίδια ροή GitHub CLI login με τα GitHub stats. Μετά από επιτυχημένη σύνδεση, ελέγχει πρόσβαση στο repository και κατεβάζει τα Sponsors-Only scripts στο home storage του Termux. Το tier των $3 περιλαμβάνει τα υπάρχοντα sponsor scripts, μαζί με το Login Stealer.py. Το tier των $9 περιλαμβάνει κάθε script των $3 μαζί με τα Widget Maker.py, Kraken Trader.py και Noob Hacker.py. Το $25 Ultimate Supporter χρησιμοποιεί την ίδια πλήρη sponsor-script βιβλιοθήκη με το $9 και προσθέτει τα ebook benefits που περιγράφονται στην ενότητα Sponsors-Only. Αν υπάρχει παλιότερο τοπικό αντίγραφο, αντικαθίσταται μόνο αφού επιβεβαιωθεί η πρόσβαση.

### Termux Usage Stats

Η ενότητα usage stats δημιουργεί local activity snapshot του Termux workspace. Σε επόμενα scans συγκρίνει τις αλλαγές και αναφέρει τι δημιουργήθηκε, επεξεργάστηκε ή διαγράφηκε. Επίσης εντοπίζει programming language usage από file extensions, ελέγχει shell history commands, εμφανίζει πρόσφατη δραστηριότητα αρχείων και δείχνει τους πιο ενεργούς φακέλους.

### HTTP Proxy & Tor Utilities

Η ενότητα network utilities παρέχει προαιρετικά no-root controls για Tor και HTTP proxy routing. Το Tor και το HTTP proxy μπορούν να ενεργοποιούνται ή να απενεργοποιούνται ανεξάρτητα. Η πλευρά του proxy μπορεί να χρησιμοποιεί επιλεγμένη χώρα, να ανανεώνει/δοκιμάζει το proxy pool, να θυμάται το working proxy και να ενημερώνει shell exports ώστε νέα Termux sessions να επαναχρησιμοποιούν την επιλεγμένη route. Η οθόνη status δείχνει αν είναι ενεργά το Tor και το HTTP proxy routing, αν τρέχει το Tor, ποια χώρα είναι επιλεγμένη και ποιο proxy είναι ενεργό. Αυτά τα controls επηρεάζουν Termux processes που χρησιμοποιούν τα exported proxy variables· δεν είναι device-wide Android VPN.

### DedSec OS Mode

Το **DedSec OS** είναι το browser-native desktop workspace μέσα στο Settings.py. Προσφέρει Windows-style Start menu, taskbar, Action Center, desktop shortcuts, movable/resizable/maximizable windows, snap/tile/cascade/task-view controls, full-screen και phone-landscape layouts, themes/personalization και local session security. Το File Explorer δίνει πρόσβαση σε Termux, DedSec workspace και readable phone storage με recursive search, κοινά Open/Save dialogs, Open With, copy/cut/paste, duplicate, rename, properties, archive actions και Recycle Bin recovery. Τα built-in file apps περιλαμβάνουν Notepad, Web Office, Word/Excel/PowerPoint Explorer με richer editing, undo/redo, find/replace, print/export και DOCX/XLSX/PPTX/ODT/ODS/ODP/CSV workflows, ενώ το PDF Explorer ανοίγει υπάρχοντα PDFs και δημιουργεί/εκτυπώνει νέα documents. Το desktop περιλαμβάνει επίσης Photo Studio, Video Editor, Media Player, Gallery, Camera, Recorder, Archive Manager, Calendar, Maps, Web Browser, Terminal, Applications, Software Center, Calculator, Clock, Games, My Computer, Control Center και Help & Troubleshooting με searchable guidance, guided fixes, live diagnostics και recovery tools. Τα built-in browser apps δεν χρειάζονται X11· τα legacy X11 programs παραμένουν προαιρετικά. Η ασφάλεια περιλαμβάνει lock/login, password recovery μέσω τριών security questions και optional authenticator-style 2FA, ενώ τα project/menu controls παραμένουν διαθέσιμα από το Settings μέσα στο desktop.

### Έμφαση στην Πρώτη Ρύθμιση

Μετά την εγκατάσταση, οι πιο σημαντικές ρυθμίσεις είναι:

1. διάλεξε την προτιμώμενη γλώσσα
2. διάλεξε menu style
3. άλλαξε το prompt αν θέλεις
4. τρέξε το **Save DedSec Project** στο πρώτο σου άνοιγμα και χρησιμοποίησέ το ξανά όποτε θέλεις να ανανεώσεις το backup σου
5. σύνδεσε GitHub μόνο αν θέλεις GitHub stats, prompt syncing ή Sponsors-Only access
6. ενεργοποίησε ή απενεργοποίησε το menu auto-start ανάλογα με το πώς χρησιμοποιείς το Termux
7. χρησιμοποίησε το **Update Packages & Modules** όταν χρειάζεται ανανέωση dependencies
8. χρησιμοποίησε το **HTTP Proxy & Tor Utilities** μόνο όταν θέλεις αυτά τα προαιρετικά network controls

### Υπενθύμιση Αποθήκευσης

Το `Setup.sh` εγκαθιστά και ελέγχει τα dependencies του project, αλλά δεν δημιουργεί backup αυτόματα. Χρησιμοποίησε το **Save DedSec Project** από τα Settings στο πρώτο σου άνοιγμα και ξανά όποτε θέλεις να ανανεώσεις το backup στα Downloads του κινητού σου. Η αποθήκευση μπορεί να πάρει λίγη ώρα ανάλογα με τη σύνδεσή σου στο internet και το terminal μπορεί να μένει κενό μέχρι να ολοκληρωθεί.

</details>

<a id="greek-toolkit"></a>

<details>
<summary><strong>Εξερευνήστε την Εργαλειοθήκη</strong></summary>


Αυτή η σελίδα είναι ο χάρτης του project: τι κάνει κάθε εργαλείο, γιατί υπάρχει και ποιο πραγματικό πρόβλημα με έσπρωξε να το φτιάξω. Ξεκίνα από τη λίστα, άνοιξε ό,τι σου τραβάει το μάτι και άσε τα εργαλεία να εξηγήσουν μόνα τους το project.

> **ΚΡΙΣΙΜΗ ΣΗΜΕΙΩΣΗ:** Τα παρακάτω scripts περιλαμβάνονται μόνο για **εκπαιδευτικούς και αμυντικούς σκοπούς**. Ο ρόλος τους είναι να βοηθούν τους χρήστες να κατανοούν πώς λειτουργούν εργαλεία, lures και simulations, ώστε να βελτιώνουν την επίγνωση, την πειθαρχία στις δοκιμές και την αυτοπροστασία τους μέσα σε ελεγχόμενα περιβάλλοντα.

### Σύνοψη Toolkit

- **Developer Base:** 13 εργαλεία
- **Network Tools:** 10 εργαλεία
- **Other Tools:** 5 εργαλεία
- **Games:** 6 εργαλεία
- **Personal Information Capture:** 17 εργαλεία
- **Social Media / Fake Pages:** 25 εργαλεία
- **No Category:** 4 εργαλεία
- **Sponsors-Only:** 6 εργαλεία στο $3 tier / 9 εργαλεία στα $9 και $25 tiers· το $25 Ultimate tier περιλαμβάνει επιπλέον τα ebook benefits που αναφέρονται παρακάτω

**Συνολικά καταχωρημένα στη σελίδα εργαλείων:** 89 εργαλεία

---
<a id="greek-apps"></a>

<h2>Εφαρμογές</h2>

[Πλήρης κατάλογος εφαρμογών](Apps/README.md#greek)

Κατέβασε τα αρχεία απευθείας από το DedSec-Project. Η συμβατότητα διαφέρει ανά συσκευή και ορισμένες εφαρμογές υποστηρίζουν μόνο μέρος των λειτουργιών του αρχικού script. Ο launcher χρησιμοποιεί πιστοποιητικό υπογραφής προέκδοσης.

[Εκδόσεις](https://github.com/dedsec1121fk/DedSec-Project/releases/tag/apps-v3.3.140-test-51932764743) · [SHA-256](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/SHA256SUMS.txt)



[ARM64 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARM64.apk) · [ARMv7 APK](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARMv7.apk) · [DedSec Terminal](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Terminal-0.1.apk) · [Φορητό Linux](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSecDesktop-Linux.tar.gz) · [Linux runtime](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-desktop-runtime_0.2.6_amd64.deb) · [Linux launcher](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-desktop_0.2.6_all.deb) · [Τι ελέγχθηκε](https://github.com/dedsec1121fk/DedSec-Project/blob/main/Apps/Release-Notes/3.3.140-tests.md)

Υπογεγραμμένη δοκιμαστική έκδοση για Android 8 ή νεότερο. Επίλεξε ARM64 για λειτουργικό ARM 64 bit ή ARMv7 για λειτουργικό ARM 32 bit, ακόμη και σε κινητό 64 bit. Σε σφάλμα μη έγκυρου πακέτου, έλεγξε μέγεθος αρχείου, SHA-256, ελεύθερο χώρο και αν η εγκατεστημένη εφαρμογή έχει την ίδια υπογραφή. Κράτησε αντίγραφα πριν από επανεγκατάσταση.

Άνοιξε Ρυθμίσεις Launcher → Χρόνος οθόνης και παύση εφαρμογών για παύση 15, 30 ή 60 λεπτών ή μέχρι τα μεσάνυχτα. Τα ημερήσια όρια εγκατεστημένων εφαρμογών χρειάζονται πρόσβαση χρήσης. Ισχύουν μόνο για εκκινήσεις μέσω DedSec. Οι ανοιχτές εφαρμογές συνεχίζουν να λειτουργούν. Ο φάκελος Termux Family παραμένει διαθέσιμος.

#### Android

[Αλλαγές στον Launcher 3.3.140](https://github.com/dedsec1121fk/DedSec-Project/releases/tag/apps-v3.3.140-test-51932764743) · Υπογεγραμμένη δοκιμαστική έκδοση ARM. Τα [προαιρετικά APK του F-Droid](https://github.com/dedsec1121fk/DedSec-Project/tree/main/Apps/F-Droid) περιλαμβάνουν Fennec, Thunderbird, HeliBoard, Unstoppable Wallet και πέντε πακέτα Termux.

Κράτησε πατημένο ένα widget για να το μετακινήσεις. Για αλλαγή μεγέθους σύρε μία από τις λαβές του.

**Λείπει η συντόμευση του Unstoppable Wallet;** Επίλεξε **Ρυθμίσεις → Επαναφορά θέσεων εικονιδίων**. Η συντόμευση επιστρέφει στα Αγαπημένα, στις Προεγκατεστημένες εφαρμογές και στον φάκελο F-Droid Apps. Τα εικονίδια αλλάζουν θέση, αλλά διατηρείς τα υπόλοιπα αγαπημένα και τους φακέλους σου. Η **Επαναφορά αρχικής και συρταριού** επαναφέρει επίσης τη συντόμευση, δημιουργεί ξανά τη διάταξη και εμφανίζει τις κρυφές εφαρμογές. Καμία επιλογή δεν εγκαθιστά το πορτοφόλι.

Το CELL δείχνει ταχύτητα λήψης και αποστολής σε byte ανά δευτερόλεπτο. Οι πέντε συντομεύσεις Termux βρίσκονται στο **Termux Family**. Στον φάκελο **F-Droid Apps** θα βρεις F-Droid, Thunderbird, HeliBoard και Unstoppable Wallet. Το πορτοφόλι είναι προαιρετικό. Πάτησε τη συντόμευση για εγκατάσταση από το αποθετήριο ή το F-Droid ή επίλεξε **Απεγκατάσταση** για να αφαιρέσεις τη συντόμευση.

Ο έλεγχος γίνεται κάθε Κυριακή στις 00:00 τοπική ώρα και επαναλαμβάνεται αν χαθεί. Επίλεξε Λήψη, Όχι ή Αργότερα χωριστά για launcher, τοπικό ιστότοπο και Save DedSec Project. Η υπενθύμιση έρχεται περίπου σε 24 ώρες. Αν έκλεισες τις ειδοποιήσεις, δες τις εκκρεμείς λήψεις στις ρυθμίσεις. Η εγκατάσταση APK χρειάζεται επιβεβαίωση. Τα Fennec, ButSystem και File Explorer παραμένουν έξω από τους προεπιλεγμένους φακέλους. Η απεγκατάσταση από γκρι εικονίδιο αφαιρεί τη συντόμευση μετά από επιβεβαίωση. Επαναφορά από τις ρυθμίσεις του launcher. Αν μια αυτόνομη εφαρμογή έχει διαφορετική υπογραφή, κράτησε αντίγραφο των δεδομένων σου πριν αλλάξεις έκδοση.

<details>
<summary>DedSec Launcher</summary>

**Τι Βοηθά Να Λύσετε** — Προσάρμοσε την αρχική οθόνη, οργάνωσε τις εφαρμογές και κατέβασε μόνο όσες επιλέγεις.

**Περιγραφή** — Για Android 8+ με ARM 64 bit. Όρισε παύσεις εφαρμογών, άλλαξε ώρα και ημερομηνία ή άνοιξε το DedSec Terminal από τα DedSec Tools. Το Linux συνεχίζει την τελευταία αποθήκευση εκτός σύνδεσης.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 3.3.140 — ARM64

**Λήψη** — [DedSec-Launcher-3.3.140-ARM64.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARM64.apk) · [ZIP](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARM64.zip)

**SHA-256** — `a64d1d95f51503a18aa2e4dd03b2fb708452999f6831e8fc6000bbf7e21ff83a`

</details>

<details>
<summary>DedSec Launcher · ARMv7</summary>

Προσάρμοσε την αρχική οθόνη, οργάνωσε τις εφαρμογές και κατέβασε μόνο όσες επιλέγεις.

Επίλεξε αυτή την έκδοση για Android 8+ ARM 32 bit (armeabi-v7a), ακόμη και με επεξεργαστή 64 bit που τρέχει σύστημα 32 bit.

Android · 3.3.140 · [DedSec-Launcher-3.3.140-ARMv7.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Launcher-3.3.140-ARMv7.apk)

**SHA-256** — `a9fae20f7ea75264f29bdf62b0d82d104a12315f4744b5757868d206e9786621`

</details>

<details>
<summary>DedSec Terminal</summary>

Εκτέλεσε τοπικές εντολές Android και συμβατά σενάρια χωρίς root.

Κέλυφος γραμμής εντολών Android με ιστορικό συνεδρίας, ρολόι, μικρό παράθυρο και δικό σου φόντο. Το Termux και τα πρόσθετά του παραμένουν ξεχωριστά. Χωρίς διαχειριστή πακέτων Termux ή διαδραστικό TTY.

Android · 0.1 · [DedSec-Terminal-0.1.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Terminal-0.1.apk)

**SHA-256** — `baf3f271f65cacb246b7406337d1f65d2b9d16377582515c29702c58e812e2d6`

</details>

<details>
<summary>Εξερεύνηση αρχείων</summary>

**Τι Βοηθά Να Λύσετε** — Βρες, αντέγραψε, μετακίνησε και οργάνωσε αρχεία στο Android.

**Περιγραφή** — Δημιούργησε αρχεία ZIP και 7z, δες τα περιεχόμενα και εξήγαγε επιλεγμένα στοιχεία. Έλεγξε αρχεία TAR, GZIP, XZ και BZIP2 χωρίς αποθήκευση των περιεχομένων τους.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 1.29

**Λήψη** — [File-Explorer-1.29.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/File-Explorer-1.29.apk)

**SHA-256** — `5ed98dd0cdeaf7d53fba735289c0e09066b8e129e4b1be4350396680cb2ad5aa`

</details>

<details>
<summary>Android Savior</summary>

**Τι Βοηθά Να Λύσετε** — Έλεγξε το αντίγραφο ασφαλείας πριν μεταφέρεις τα αρχεία σε άλλη συσκευή.

**Περιγραφή** — Κράτησε αντίγραφα επιλεγμένων αρχείων και φακέλων, έλεγξε τα αθροίσματα SHA-256 και παρακολούθησε την επαναφορά σε ξεχωριστό φάκελο. Η εγκατάσταση APK γίνεται χειροκίνητα. Τα απλά ZIP δεν είναι κρυπτογραφημένα.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 0.5

**Λήψη** — [Android-Savior-0.5.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/Android-Savior-0.5.apk)

**SHA-256** — `989db2f7265f67ef801bad292182fc29c489b8a7eaf9ecf1e2d693c807254a7b`

</details>

<details>
<summary>Αναγνώστης script DedSec</summary>

**Τι Βοηθά Να Λύσετε** — Διάβασε το υλικό αναφοράς άνετα σε μικρή οθόνη.

**Περιγραφή** — Διάβασε τις ενσωματωμένες σελίδες χωρίς σύνδεση. Μεγέθυνε το κείμενο με δύο δάχτυλα ή άλλαξε το μέγεθος γραμματοσειράς του συστήματος. Ο αναγνώστης αποκλείει τα αιτήματα δικτύου.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 1.3

**Λήψη** — [DedSec-Scripts-Reader-1.3.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSec-Scripts-Reader-1.3.apk)

**SHA-256** — `39d644fea7396b33b8408d594deb881eeb41ce550398c9818b0f3153f7d9d6d6`

</details>

<details>
<summary>Anti-Virus</summary>

**Τι Βοηθά Να Λύσετε** — Δες τι ελέγχθηκε, τι παραλείφθηκε και ποια στοιχεία χρειάζονται προσοχή.

**Περιγραφή** — Έλεγξε τοπικά δικαιώματα ορατών εφαρμογών και επιλεγμένα αρχεία. Η πρόοδος δείχνει ποιο αρχείο ελέγχεται. Τα ευρήματα αποτελούν ενδείξεις προς αξιολόγηση και δεν εγγυώνται απουσία κακόβουλου λογισμικού.

**Υποστήριξη Πλατφόρμας** — Android — APK

**Έκδοση** — 0.2

**Λήψη** — [Anti-Virus-0.2.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/Anti-Virus-0.2.apk)

**SHA-256** — `54dd1d2a27575f3fddaf229678b5acc978b6134ed13fa2b689d975ca35347b68`

</details>

<details>
<summary>ButSystem</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση τοπικού χώρου εργασίας και χρήση εργαλείων ιστού χωρίς εξάρτηση από εξωτερική υπηρεσία.

**Περιγραφή:** Τοπικός χώρος εργασίας για οργάνωση περιεχομένου και χρήση των ενσωματωμένων βοηθητικών εργαλείων ιστού του project.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [ButSystem.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/ButSystem.apk)

**SHA-256:** `f2d812f95ddfda646870bde85da53058839413afe43c23952e9fc127fbf7bb84`

</details>

<details>
<summary>Connections</summary>

**Τι Βοηθά Να Λύσετε:** Επικοινωνία και κοινή χρήση αρχείων σε αυτοφιλοξενούμενο, εξουσιοδοτημένο χώρο.

**Περιγραφή:** Τοπικό περιβάλλον επικοινωνίας και κοινής χρήσης αρχείων που βασίζεται στο Connections. Χρήση μόνο με συναινούντες συμμετέχοντες και εξουσιοδοτημένα δίκτυα.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [Connections.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/Connections.apk)

**SHA-256:** `5bfd5fb3ba931ccf4a8c24ade187cf3d2062e13520079a47a552bd03bf1f247f`

</details>

<details>
<summary>Dead Man's Switch</summary>

**Τι Βοηθά Να Λύσετε:** Προετοιμασία ρυθμισμένης εφεδρικής διαδικασίας για περίπτωση παράλειψης προγραμματισμένου ελέγχου.

**Περιγραφή:** Τοπικό εργαλείο για διαδικασίες έκτακτης ανάγκης που ρυθμίζει ο χρήστης και επαφές εμπιστοσύνης. Απαιτεί προσεκτική ρύθμιση και δοκιμή· δεν αποτελεί πιστοποιημένη υπηρεσία έκτακτης ανάγκης.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DeadMansSwitch.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DeadMansSwitch.apk)

**SHA-256:** `ac7f80d0d4bfb757b8e0e4daab1ddad416749977919ae8f80a184a414a5abf3f`

</details>

<details>
<summary>DedSec's Server</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση και κοινή χρήση αρχείων μέσω τοπικού διακομιστή που ελέγχετε.

**Περιγραφή:** Βοηθητικά εργαλεία τοπικού διακομιστή και διαχείρισης αρχείων που βασίζονται στο αρχικό project. Χρησιμοποιείτε ελέγχους πρόσβασης και διανέμετε μόνο αρχεία για τα οποία έχετε άδεια.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DedSecsServer.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSecsServer.apk)

**SHA-256:** `2bb35a02c60f5569a3d2afc444394e283543e26441c9e4ecc42088e35577bb86`

</details>

<details>
<summary>Devices Finder</summary>

**Τι Βοηθά Να Λύσετε:** Εντοπισμός συσκευών σε τοπικό δίκτυο που σας ανήκει ή επιτρέπεται να ελέγξετε.

**Περιγραφή:** Ανακάλυψη και αναγνώριση συσκευών τοπικού δικτύου για την κατανόηση του εξοπλισμού που συνδέεται σε εξουσιοδοτημένο δίκτυο.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DevicesFinder.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DevicesFinder.apk)

**SHA-256:** `cc1cb9136729bda68271593ac2897059eb7d6ce8f8e1381661281c31b6f571ea`

</details>

<details>
<summary>Digital Footprint Finder</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση έρευνας δημόσιων πηγών και τεκμηρίων σε εξουσιοδοτημένη έρευνα.

**Περιγραφή:** Εργαλεία έρευνας και εξέτασης δημόσια διαθέσιμων πληροφοριών. Σεβασμός στην ιδιωτικότητα, τη νομοθεσία και τα όρια εξουσιοδότησης.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DigitalFootprintFinder.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DigitalFootprintFinder.apk)

**SHA-256:** `21f94d7ec37640ca4a445a7b2747b953f96858987beb5807374e838b9355baf8`

</details>

<details>
<summary>Simple Websites Creator</summary>

**Τι Βοηθά Να Λύσετε:** Δημιουργία απλής ιστοσελίδας και τοπική προεπισκόπηση της διάταξής της.

**Περιγραφή:** Καθοδηγούμενη δημιουργία HTML και τοπική προεπισκόπηση για προσωπικές ιστοσελίδες, χαρτοφυλάκια και άλλα νόμιμα project.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [SimpleWebsitesCreator.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/SimpleWebsitesCreator.apk)

**SHA-256:** `bcd947fefca900032a3d85cd90c5faac819ba2378aac6404bc2e292bd0a804bd`

</details>

<details>
<summary>DedSec's Network</summary>

**Τι Βοηθά Να Λύσετε:** Εκτέλεση συνηθισμένων διαγνωστικών σε εξουσιοδοτημένα δίκτυα.

**Περιγραφή:** Διαγνωστικά δικτύου και συνδεσιμότητας για την κατανόηση της συμπεριφοράς του δικτύου. Χρήση αποκλειστικά σε συστήματα που σας ανήκουν ή επιτρέπεται να ελέγξετε.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [DedSecsNetwork-debug.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSecsNetwork-debug.apk)

**SHA-256:** `45e0c296cbf0877fe8b80180d42a50b29db57f7e342ef9507756391c2fb1676d`

</details>

<details>
<summary>Πληροφορίες κινητού</summary>

**Τι Βοηθά Να Λύσετε:** Έλεγχος πληροφοριών υλικού και λειτουργικού συστήματος του κινητού.

**Περιγραφή:** Προβολή πληροφοριών συσκευής εκτός σύνδεσης για εξέταση διαθέσιμων χαρακτηριστικών υλικού και λειτουργικού συστήματος.

**Υποστήριξη Πλατφόρμας:** Android — αυτόνομο APK

**Έκδοση:** Προηγούμενη έκδοση (αυτόνομο APK)

**Λήψη:** [PhoneSpecs-debug.apk](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/PhoneSpecs-debug.apk)

**SHA-256:** `fd555ec3caa99f8cc7633b214867f82b528952e32218f9167e487c943fa38999`

</details>

<details>
<summary>ButSystem v1.0.0 — Παλαιότερο Universal APK</summary>

**Περιγραφή:** Το υπάρχον παλαιότερο αρχείο APK μεταφέρθηκε χωρίς αλλαγή από τον καταργημένο φάκελο στον νέο φάκελο Apps. Δεν αποτελεί μέρος της τρέχουσας έκδοσης.

[Λήψη παλαιότερου APK](https://github.com/dedsec1121fk/DedSec-Project/raw/refs/heads/main/Apps/Android/Legacy/ButSystem-v1.0.0-universal.apk)

</details>

#### Linux

Τα μεμονωμένα πακέτα DEB χρειάζονται το κοινό runtime amd64 έκδοσης 0.2.6. Η φορητή έκδοση παρέχεται χωριστά.

<details>
<summary>DedSec Desktop — φορητή έκδοση</summary>

**Τι Βοηθά Να Λύσετε:** Εκτέλεση της σουίτας Linux από ένα ενιαίο αρχείο λήψης.

**Περιγραφή:** Αποσυμπίεσε τη φορητή σουίτα amd64 για 14 εργαλεία υπολογιστή, όπως Transfer, Αντίγραφα Savior, Offline Survival και ανάγνωση σεναρίων.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [DedSecDesktop-Linux.tar.gz](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/DedSecDesktop-Linux.tar.gz)

**SHA-256:** `de498224271d927849490cd46a2dfaf18d9e01f960ad5beaa631d46417128fef`

</details>

<details>
<summary>Κοινό runtime amd64</summary>

**Τι Βοηθά Να Λύσετε:** Παροχή των κοινών στοιχείων που χρειάζονται οι μεμονωμένες εφαρμογές Linux.

**Περιγραφή:** Κοινή εξάρτηση των πακέτων DEB 0.2.6. Εγκατάσταση μαζί με τα επιθυμητά πακέτα εφαρμογών· δεν είναι αυτόνομη εφαρμογή χρήστη.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-desktop-runtime_0.2.6_amd64.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-desktop-runtime_0.2.6_amd64.deb)

**SHA-256:** `b93fbf774adb2184fea5e8ce7345935c31847492c2cee0e6386d111f713008cf`

</details>

<details>
<summary>DedSec Desktop Launcher</summary>

**Τι Βοηθά Να Λύσετε:** Άνοιγμα των εργαλείων Linux από ένα ενιαίο περιβάλλον επιφάνειας εργασίας.

**Περιγραφή:** Κεντρικό περιβάλλον εκκίνησης της σουίτας DedSec Linux. Απαιτεί το αντίστοιχο κοινό runtime amd64.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-desktop_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-desktop_0.2.6_all.deb)

**SHA-256:** `da36576c9498013cd072d7c5ba8031c6ffc967890cc38ebeec812f7d8ce688cb`

</details>

<details>
<summary>DedSec's Network</summary>

**Τι Βοηθά Να Λύσετε:** Εκτέλεση συνηθισμένων διαγνωστικών σε εξουσιοδοτημένα δίκτυα.

**Περιγραφή:** Διαγνωστικά δικτύου και συνδεσιμότητας για την κατανόηση της συμπεριφοράς του δικτύου. Χρήση αποκλειστικά σε συστήματα που σας ανήκουν ή επιτρέπεται να ελέγξετε.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-network_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-network_0.2.6_all.deb)

**SHA-256:** `720b146cd610a59d55803be6c7744a765d467cd6955cb389a7a8e53d1237b708`

</details>

<details>
<summary>ButSystem</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση τοπικού χώρου εργασίας και χρήση εργαλείων ιστού χωρίς εξάρτηση από εξωτερική υπηρεσία.

**Περιγραφή:** Τοπικός χώρος εργασίας για οργάνωση περιεχομένου και χρήση των ενσωματωμένων βοηθητικών εργαλείων ιστού του project.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-butsystem_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-butsystem_0.2.6_all.deb)

**SHA-256:** `394a457ff48b31379da1244369ecaf2e67185f239dd4a0365e3bd4a4e4f92010`

</details>

<details>
<summary>Connections</summary>

**Τι Βοηθά Να Λύσετε:** Επικοινωνία και κοινή χρήση αρχείων σε αυτοφιλοξενούμενο, εξουσιοδοτημένο χώρο.

**Περιγραφή:** Τοπικό περιβάλλον επικοινωνίας και κοινής χρήσης αρχείων που βασίζεται στο Connections. Χρήση μόνο με συναινούντες συμμετέχοντες και εξουσιοδοτημένα δίκτυα.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-connections_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-connections_0.2.6_all.deb)

**SHA-256:** `f4f0fb55d91899005d9e054bc0bfc96ecab7b7c01a130ab4b30e5c0b3a226cbd`

</details>

<details>
<summary>Dead Man's Switch</summary>

**Τι Βοηθά Να Λύσετε:** Προετοιμασία ρυθμισμένης εφεδρικής διαδικασίας για περίπτωση παράλειψης προγραμματισμένου ελέγχου.

**Περιγραφή:** Τοπικό εργαλείο για διαδικασίες έκτακτης ανάγκης που ρυθμίζει ο χρήστης και επαφές εμπιστοσύνης. Απαιτεί προσεκτική ρύθμιση και δοκιμή· δεν αποτελεί πιστοποιημένη υπηρεσία έκτακτης ανάγκης.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-deadmansswitch_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-deadmansswitch_0.2.6_all.deb)

**SHA-256:** `bdf832cd0a54b352b19dc3c180a813119e37b336adbcbf17a2209a10cd05cd02`

</details>

<details>
<summary>DedSec's Server</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση και κοινή χρήση αρχείων μέσω τοπικού διακομιστή που ελέγχετε.

**Περιγραφή:** Βοηθητικά εργαλεία τοπικού διακομιστή και διαχείρισης αρχείων που βασίζονται στο αρχικό project. Χρησιμοποιείτε ελέγχους πρόσβασης και διανέμετε μόνο αρχεία για τα οποία έχετε άδεια.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-server_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-server_0.2.6_all.deb)

**SHA-256:** `a7b8cc25f0d5b0645b029a605f1dc2168cfe659a806249076d1ac22d540c6e59`

</details>

<details>
<summary>Devices Finder</summary>

**Τι Βοηθά Να Λύσετε:** Εντοπισμός συσκευών σε τοπικό δίκτυο που σας ανήκει ή επιτρέπεται να ελέγξετε.

**Περιγραφή:** Ανακάλυψη και αναγνώριση συσκευών τοπικού δικτύου για την κατανόηση του εξοπλισμού που συνδέεται σε εξουσιοδοτημένο δίκτυο.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-devices_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-devices_0.2.6_all.deb)

**SHA-256:** `506ca405b51ba43a088e7739f2aaf3bce77a53f909ca5aaebd5c4cf2f157b17f`

</details>

<details>
<summary>Digital Footprint Finder</summary>

**Τι Βοηθά Να Λύσετε:** Οργάνωση έρευνας δημόσιων πηγών και τεκμηρίων σε εξουσιοδοτημένη έρευνα.

**Περιγραφή:** Εργαλεία έρευνας και εξέτασης δημόσια διαθέσιμων πληροφοριών. Σεβασμός στην ιδιωτικότητα, τη νομοθεσία και τα όρια εξουσιοδότησης.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-footprint_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-footprint_0.2.6_all.deb)

**SHA-256:** `267795e1d1074b0de72402df6dd5512f0f3bc5c868ba559480d8198e2bbb79e5`

</details>

<details>
<summary>Simple Websites Creator</summary>

**Τι Βοηθά Να Λύσετε:** Δημιουργία απλής ιστοσελίδας και τοπική προεπισκόπηση της διάταξής της.

**Περιγραφή:** Καθοδηγούμενη δημιουργία HTML και τοπική προεπισκόπηση για προσωπικές ιστοσελίδες, χαρτοφυλάκια και άλλα νόμιμα project.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-webcreator_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-webcreator_0.2.6_all.deb)

**SHA-256:** `c06638c5c1c83dbcbfc0233158360aeb33e933ae320950c82ba2cb1d9f172634`

</details>

<details>
<summary>Πληροφορίες υπολογιστή</summary>

**Τι Βοηθά Να Λύσετε:** Εξέταση πληροφοριών υλικού και λειτουργικού συστήματος του υπολογιστή.

**Περιγραφή:** Δες τα στοιχεία του υπολογιστή, αναγνώρισε τύπους αρχείων και υπολόγισε το SHA-256 τοπικά.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-phonespecs_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-phonespecs_0.2.6_all.deb)

**SHA-256:** `620c0b7067cde67d36eb02b137a4b442baf935970bf66a33711421a7112a0fae`

</details>

<details>
<summary>Βοηθός FK</summary>

**Τι Βοηθά Να Λύσετε:** Πρόσβαση στο περιβάλλον του βοηθού της σουίτας επιφάνειας εργασίας.

**Περιγραφή:** Τοπικό περιβάλλον βοηθού για αλληλεπίδραση με τη σουίτα DedSec· δεν πιστοποιείται πλήρης ισοδυναμία με άλλους φωνητικούς βοηθούς.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-fk_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-fk_0.2.6_all.deb)

**SHA-256:** `3f940e8ed8d2261bdbcaf3145f8cd1e80be5dd84710d6ce2611d3bdb7dd77c43`

</details>

<details>
<summary>DedSec Transfer</summary>

**Τι Βοηθά Να Λύσετε:** Μεταφορά αρχείων μεταξύ εξουσιοδοτημένων συσκευών.

**Περιγραφή:** Βοηθητικό εργαλείο μεταφοράς αρχείων μεταξύ συσκευών που ελέγχει ο χρήστης ή με την άδεια του παραλήπτη.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-transfer_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-transfer_0.2.6_all.deb)

**SHA-256:** `36596b076547d312ae4681962a8a92db90bada8cea07cf36f25523411aa79c1d`

</details>

<details>
<summary>Offline Survival Project</summary>

**Τι Βοηθά Να Λύσετε:** Πρόσβαση σε πληροφορίες αναφοράς χωρίς σύνδεση στο διαδίκτυο.

**Περιγραφή:** Δίγλωσση βάση γνώσεων εκτός σύνδεσης και τοπικό Command Center με πλοήγηση και αναζήτηση. Το υλικό αναφοράς δεν αντικαθιστά τις οδηγίες επαγγελματιών σε έκτακτες ανάγκες.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-survival_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-survival_0.2.6_all.deb)

**SHA-256:** `95003d7a120d2a65f9c9282e88f73e29eb5900f8bfc653f742748421d364cfc2`

</details>

<details>
<summary>DedSec Scripts Reader</summary>

**Τι Βοηθά Να Λύσετε:** Μελέτησε τον κώδικα και τις επεξηγήσεις DedSec σε Linux.

**Περιγραφή:** Εφαρμογή υπολογιστή για τον κατάλογο scripts DedSec και τις διαθέσιμες εκδόσεις πηγής εκτός σύνδεσης. Χρειάζεται το αντίστοιχο runtime 0.2.6.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-reader_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-reader_0.2.6_all.deb)

**SHA-256:** `cefee9bb1a9a3a2bac9dddac667612dba6fc8cb5821a015a03bbb2e0443ef669`

</details>

<details>
<summary>Αντίγραφα Savior</summary>

**Τι Βοηθά Να Λύσετε:** Επαλήθευσε ή επανάφερε φορητά αντίγραφα και ετοίμασε επαναλαμβανόμενες εργασίες.

**Περιγραφή:** Εφαρμογή υπολογιστή για φορητά αντίγραφα ασφαλείας και ροές εργασιών αντιγράφων. Χρειάζεται το αντίστοιχο runtime 0.2.6.

**Υποστήριξη Πλατφόρμας:** Linux amd64

**Έκδοση:** 0.2.6

**Λήψη:** [dedsec-savior_0.2.6_all.deb](https://github.com/dedsec1121fk/DedSec-Project/releases/download/apps-v3.3.140-test-51932764743/dedsec-savior_0.2.6_all.deb)

**SHA-256:** `79156da1d9d3ffffb54e0ecea03320b5090f605e21277a47fa50fbe4842af404`

</details>

---
<a id="greek-developer-base"></a>

<h2>Βάση Προγραμματιστή</h2>


<details>
<summary>File Converter</summary>




**Τι Βοηθά Να Λύσεις:** Μετατροπή εικόνων, εγγράφων, ήχου, βίντεο και archives απευθείας στο Android, όταν η μεταφορά της δουλειάς σε υπολογιστή θα σε καθυστερούσε.

**Περιγραφή:** Ένας ισχυρός μετατροπέας αρχείων που υποστηρίζει 40+ μορφές. Οργανώνει τις Λήψεις. Προηγμένος διαδραστικός μετατροπέας αρχείων για Termux χρησιμοποιώντας διεπαφή curses. Υποστηρίζει 40 διαφορετικές μορφές αρχείων σε εικόνες, έγγραφα, ήχο, βίντεο και αρχεία. Διαθέτει αυτόματη εγκατάσταση εξαρτήσεων, οργανωμένη δομή φακέλων και ολοκληρωμένες δυνατότητες μετατροπής. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Τα αρχεία που έχουν μετατραπεί αποθηκεύονται στο /storage/emulated/0/Download/File Converter/, μέσα σε φακέλους ανά μορφή όπως JPG, PNG, PDF, MP3, MP4, ZIP, TXT και άλλα.`


</details>

<details>
<summary>File Type Checker</summary>




**Τι Βοηθά Να Λύσεις:** Αναγνώριση του πραγματικού τύπου ενός αρχείου και έλεγχος ύποπτων χαρακτηριστικών πριν το εμπιστευτείς ή το ανοίξεις.

**Περιγραφή:** Προηγμένος αναλυτής αρχείων και σαρωτής ασφαλείας που εντοπίζει τύπους αρχείων, εξάγει μεταδεδομένα, υπολογίζει κρυπτογραφικά hashes και αναγνωρίζει πιθανές απειλές. Διαθέτει ανίχνευση magic byte, ανάλυση εντροπίας, ανίχνευση steganography, σάρωση ιών μέσω VirusTotal API και αυτόματη καραντίνα ύποπτων αρχείων. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Τα αρχεία ελέγχονται στο /sdcard/Download/File Type Checker/ στο Termux ή στο ~/Downloads/File Type Checker/ εκτός Termux. Τα αρχεία που τέθηκαν σε καραντίνα μένουν στον ίδιο φάκελο και μετονομάζονται με κατάληξη .dangerous.`


</details>

<details>
<summary>Mobile Desktop</summary>




**Τι Βοηθά Να Λύσεις:** Χρήση περιβάλλοντος Linux τύπου desktop μέσα από Termux χωρίς root, όταν οι εφαρμογές μόνο τερματικού δεν αρκούν.

**Περιγραφή:** Διαχειριστής Linux Desktop για Termux (χωρίς root): στήνει proot-distro περιβάλλον με επιλογές VNC/X11 και πρόγραμμα διαχείρισης εφαρμογών (install/update/remove). Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Οι ρυθμίσεις του διαχειριστή αποθηκεύονται στο ~/.termux_linux_vnc_manager/config.json. Οι εκκινητές που δημιουργούνται εγκαθίστανται στο $PREFIX/bin/ ως vnc-<system>. Οι διανομές Linux διαχειρίζονται από το proot-distro.`


</details>

<details>
<summary>Android Savior</summary>

[Android Savior.py](Scripts/Ελληνική%20Έκδοση/Βάση%20Προγραμματιστή/Android%20Savior.py) · v0.5

Στο Termux, χρησιμοποίησε το `backup` για επιλεγμένα αρχεία, το `verify` για έλεγχο και το `restore` για εξαγωγή σε νέο φάκελο. Το απλό ZIP δεν είναι κρυπτογραφημένο. Φύλαξε τα διαπιστευτήρια χωριστά.

```sh
python "Android Savior.py" --help
```

</details>

<details>
<summary>Mobile Developer Setup</summary>




**Τι Βοηθά Να Λύσεις:** Δημιουργία επαναλήψιμου περιβάλλοντος ανάπτυξης από κινητό αντί για χειροκίνητη εγκατάσταση και ρύθμιση κάθε εξάρτησης.

**Περιγραφή:** Δημιουργεί και διαχειρίζεται ένα ολοκληρωμένο περιβάλλον ανάπτυξης στο Termux με έμφαση στη χρήση από κινητό. Ανανεώνει και αναβαθμίζει τα πακέτα Termux, εγκαθιστά βασικά και πρόσθετα developer packages, πακέτα TUR όπως MongoDB, Python developer tools και global npm tools, ρυθμίζει Zsh με Oh My Zsh, plugins, aliases, history/completion, προσαρμοσμένο όνομα prompt και Powerlevel10k, διαμορφώνει το Termux UI, εγκαθιστά το επίσημο NvChad starter configuration για Neovim και παρέχει ξεχωριστές λειτουργίες εγκατάστασης, ενημέρωσης, επιδιόρθωσης, backup, επαναφοράς, αφαίρεσης, πληροφοριών και επαναρύθμισης prompt/Powerlevel10k.

**Τοποθεσία Αποθήκευσης:** `State, logs και backups αποθηκεύονται στο ~/.mobile-dev-setup/· τα managed helper/tool αρχεία χρησιμοποιούν το ~/.mobile-dev-setup-tools/· οι ρυθμίσεις Zsh/Oh My Zsh και plugins βρίσκονται στο Termux home· τα αρχεία εμφάνισης Termux στο ~/.termux/· και το managed Neovim/NvChad configuration στο ~/.config/nvim/.`


</details>

<details>
<summary>Simple Websites Creator</summary>




**Τι Βοηθά Να Λύσεις:** Δημιουργία απλών websites από κινητό όταν θέλεις καθοδηγούμενη αρχική δομή αντί να φτιάχνεις κάθε αρχείο χειροκίνητα.

**Περιγραφή:** Ένας ολοκληρωμένος δημιουργός ιστοσελίδων που δημιουργεί ανταποκρινόμενες HTML ιστοσελίδες με προσαρμόσιμη διάταξη, χρώματα, γραμματοσειρές και ρυθμίσεις SEO. Χαρακτηριστικά περιλαμβάνουν πολλαπλούς οδηγούς φιλοξενίας, προεπισκόπηση σε πραγματικό χρόνο, φιλικά για κινητά σχέδια και επαγγελματικά πρότυπα. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Οι ιστοσελίδες που δημιουργούνται αποθηκεύονται στο /storage/emulated/0/Download/Websites/.`


</details>

<details>
<summary>Smart Notes</summary>




**Τι Βοηθά Να Λύσεις:** Οργάνωση τεχνικών σημειώσεων, ιδεών, εντολών και πληροφοριών project όταν δουλεύεις από κινητό.

**Περιγραφή:** Εφαρμογή σημειώσεων terminal με υπενθυμίσεις. Προηγμένη εφαρμογή σημειώσεων με λειτουργικότητα υπενθύμισης, που διαθέτει τόσο TUI (Διεπαφή Κειμένου) όσο και υποστήριξη CLI. Περιλαμβάνει εξελιγμένο σύστημα υπενθυμίσεων με ημερομηνίες λήξης, αυτόματη εκτέλεση εντολών, ενσωμάτωση εξωτερικού επεξεργαστή και ολοκληρωμένες δυνατότητες οργάνωσης σημειώσεων. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Σημειώσεις: ~/.smart_notes.json | Ρυθμίσεις: ~/.smart_notes_config.json | Αρχείο καταγραφής σφαλμάτων: ~/.smart_notes_error.log.`


</details>

<details>
<summary>Dead Man's Switch</summary>




**Τι Βοηθά Να Λύσεις:** Προετοιμασία επιβεβαιωμένης από τον χρήστη ροής έκτακτης ανάγκης με έμπιστες επαφές, αρχεία κατάστασης και προαιρετικά δεδομένα συσκευής όταν δεν γίνει προγραμματισμένο check-in.

**Περιγραφή:** Emergency/SOS εργαλείο για Termux που βασίζεται στη λειτουργία I Need Help. Μετά το first-time setup και καθαρές επιβεβαιώσεις από τον χρήστη, μπορεί να κάνει public το dead-mans-switch GitHub repository, να δημιουργήσει GitHub Pages emergency website, να ανεβάσει οργανωμένα emergency αρχεία, να τραβήξει διαθέσιμες φωτογραφίες από κάμερες, ηχογραφήσεις μικροφώνου και location updates σε ρυθμιζόμενα χρονικά διαστήματα μέσω Termux:API δικαιώματα, και να στείλει SMS alerts με το website/repository link σε configured trusted contacts. Περιλαμβάνει επίσης create/update uploads, overwrite sync, visibility controls, legacy repository migration, previous-history αντίγραφα ασφαλείας, logs και kill/cleanup option.

**Τοποθεσία Αποθήκευσης:** `Κύριος τοπικός φάκελος: ~/storage/downloads/Dead Man's Switch/ (κανονικά ο φάκελος Download του τηλεφώνου, με εναλλακτική διαδρομή /storage/emulated/0/Download/Dead Man's Switch/). Ρυθμίσεις: ~/.dead_switch_settings.json. Τα logs και τα προηγούμενα αντίγραφα ασφαλείας του αποθετηρίου αποθηκεύονται μέσα στον κύριο φάκελο στα Logs/ και History/.`


</details>

<details>
<summary>Tree Explorer</summary>




**Τι Βοηθά Να Λύσεις:** Γρήγορη κατανόηση μεγάλων δομών φακέλων και projects ώστε να βρίσκεις το αρχείο ή directory που πραγματικά χρειάζεσαι.

**Περιγραφή:** Εξερευνητής αρχείων για Termux: περιήγηση φακέλων, αναζήτηση αρχείων, εύρεση διπλότυπων με hash και καθαρισμός άδειων φακέλων με ασφαλείς επιλογές. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Το Tree Explorer δεν δημιουργεί default φάκελο αποτελεσμάτων. Οι εξαγωγές γράφονται μόνο στη διαδρομή που επιλέγεις με --export FILE ή από τη διαδραστική επιλογή εξαγωγής. Η εγκατάσταση της εντολής το αντιγράφει από προεπιλογή στο $PREFIX/bin/supertree.`


</details>

<details>
<summary>Devices Finder</summary>




**Τι Βοηθά Να Λύσεις:** Εντοπισμός και ταξινόμηση συσκευών σε τοπικό δίκτυο που σου ανήκει ή έχεις άδεια να ελέγξεις, χωρίς να απαιτείται root.

**Περιγραφή:** Εργαλείο ανακάλυψης συσκευών τοπικού δικτύου για Termux που λειτουργεί χωρίς root. Διαχωρίζει τον εντοπισμό ενεργών συσκευών από τη σάρωση υπηρεσιών για να μειώνει τα λανθασμένα θετικά αποτελέσματα, αναγνωρίζει τύπους συσκευών με βάση θύρες, στοιχεία υπηρεσιών, ονόματα συσκευών και ενδείξεις κατασκευαστή, περιλαμβάνει διαδραστικά προφίλ σάρωσης και φίλτρα τύπου, και προαιρετικά εμπλουτίζει τα αποτελέσματα με mDNS, UPnP, SNMP και ενδείξεις NetBIOS. Εξάγει αναφορές JSON, TXT, CSV και HTML. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Οι αναφορές αποθηκεύονται στο ~/storage/downloads/Devices Finder/ ως devices_scan_<timestamp>.json, .txt, .csv και .html. Οι εναλλακτικές διαδρομές είναι ~/downloads/Devices Finder/ και μετά ./Devices Finder Output/.`


</details>

<details>
<summary>Free Internet</summary>




**Τι Βοηθά Να Λύσεις:** Οργάνωση browsing, αποθηκευμένων σελίδων, αναζήτησης, screenshots και ιδιωτικών δεδομένων vault σε μία local-first ροή Termux.

**Περιγραφή:** Browser με τοπική αποθήκευση ως προτεραιότητα και ασφαλές θησαυροφυλάκιο για Termux. Συνδυάζει πολλαπλές μηχανές αναζήτησης, σελιδοδείκτες, ιστορικό, αποθηκευμένες σελίδες, καθαρισμό διαφημίσεων και ιχνηλάτες, ελαφριά λειτουργία, δρομολόγηση μέσω διακομιστή μεσολάβησης ανά χώρα με smart/strict/direct modes, προαιρετική υποστήριξη Tor, κρυπτογραφημένες εγγραφές θησαυροφυλακίου μέσω OpenSSL και ενσωματωμένο εργαλείο στιγμιότυπα ολόκληρων ιστοσελίδων. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Στο Termux όλα τα δεδομένα αποθηκεύονται στον φάκελο ~/Free Internet/, ενώ σε άλλα συστήματα χρησιμοποιείται το ~/.free_internet/. Τα δεδομένα περιήγησης βρίσκονται στο browser/, οι αποθηκευμένες σελίδες στο browser/saved/, τα στιγμιότυπα οθόνης στο Tools/screenshots/ και η κρυπτογραφημένη βάση του θησαυροφυλακίου στο vault/vault.db.`


</details>


<details>
<summary>DedSec's Server</summary>




**Τι Βοηθά Να Λύσεις:** Κοινή χρήση και διαχείριση μεγάλων αρχείων από Termux μέσω ελεγχόμενου local/self-hosted server αντί για τρίτη υπηρεσία φιλοξενίας.

**Περιγραφή:** Πλατφόρμα φιλοξενίας και διαχείρισης αρχείων πολλαπλών διακομιστών για Termux. Δημιουργεί ξεχωριστά προφίλ server με όνομα, ανοιχτή πρόσβαση επισκεπτών ή προστασία μόνο για διαχειριστές, πολλαπλούς λογαριασμούς διαχειριστών, μεταφορτώσεις έως 30 GB με ζωντανή τμηματική πρόοδο, δημιουργία φακέλων και λήψεις ZIP, μετακινήσεις, μετονομασίες και διαγραφές αρχείων, κατηγορίες, αναζήτηση, φίλτρα, ταξινόμηση, λεπτομέρειες, σχόλια, συνεδρίες χρηστών και πλήρη αρχεία καταγραφής δραστηριότητας και ασφάλειας. Κάθε server ξεκινά πρόσβαση μέσω localhost και τοπικού δικτύου και προσπαθεί αυτόματα να δημιουργήσει συνδέσμους Cloudflare και Tor. Περιλαμβάνει επίσης φωτεινό και σκοτεινό θέμα, ξεχωριστές αγγλικές και ελληνικές εκδόσεις, επιβεβαιώσεις για αλλαγές, περιορισμό αποτυχημένων προσπαθειών, προστασία CSRF, ελέγχους ασφαλείας αποθηκευτικού χώρου και αυτόματη εγκατάσταση εξαρτήσεων. Σχεδιασμένο για το Termux, με σαφείς επιλογές και οργανωμένη αποθήκευση.

**Τοποθεσία Αποθήκευσης:** `Όλα τα δεδομένα αποθηκεύονται κάτω από το ~/DedSec's Server/. Οι αγγλικές και ελληνικές εκδόσεις χρησιμοποιούν ξεχωριστούς φακέλους English/ και Greek/. Τα αρχεία κάθε server αποθηκεύονται στο <edition>/Servers/<server-id>/, οι ρυθμίσεις στο <edition>/Config/config.json, τα προσωρινά δεδομένα συνεδρίας στο <edition>/Runtime/, τα σχόλια στο <edition>/Comments/ και τα αρχεία καταγραφής κάθε server στον κρυφό φάκελο .dedsec-server/logs/ του server.`


</details>



<details>
<summary>Trojan.py</summary>




**Τι Βοηθά Να Λύσεις:** Κατανόηση του τι μπορεί να συλλέξει ένα non-root Termux trojan και πώς μπορούν να λειτουργήσουν phishing, persistence και data exfiltration στο Android.

**Περιγραφή:** Εκπαιδευτικό non-root Termux trojan sample. Συλλέγει προσβάσιμα αρχεία shared storage μαζί με location, φωτογραφίες κάμερας, microphone audio, clipboard, contacts, SMS, sensors, battery, Wi-Fi/network, phone και device information. Μπορεί επίσης να επιδείξει phishing links/notifications, clipboard replacement, recurring execution, προαιρετικό payload download και ρυθμισμένο SSH upload.

**Τοποθεσία Αποθήκευσης:** `Κύριος φάκελος: /sdcard/Download/Troy/· fallback: ~/Troy/. Τα αντιγραμμένα αρχεία αποθηκεύονται στο stolen/, το archive είναι stolen_archive.zip και κάθε run αποθηκεύει timestamped harvest_*.json report. Camera και microphone captures αποθηκεύονται ως photo.jpg και audio.m4a.`


</details>

<a id="greek-network-tools"></a>

<h2>Εργαλεία Δικτύου</h2>


<details>
<summary>Bug Hunter</summary>




**Τι Βοηθά Να Λύσεις:** Οργάνωση εξουσιοδοτημένου web-security reconnaissance και ελέγχων misconfiguration σε μία επαναλήψιμη ροή audit.

**Περιγραφή:** Bug Hunter (χωρίς root) — εξουσιοδοτημένο εργαλείο αναγνώρισης web ασφάλειας και ελέγχου κακής ρύθμισης. Ελέγχει security headers και cookie flags, ανιχνεύει τεχνολογίες, κάνει DNS ελέγχους (SPF/DMARC/CAA), αναλύει TLS/λήξη πιστοποιητικού, ελέγχει CORS και HTTP μεθόδους, βρίσκει εκτεθειμένα ευαίσθητα αρχεία, κάνει crawl στο site και αναλύει JavaScript για endpoints και πιθανές διαρροές μυστικών. Υποστηρίζει προαιρετικό directory discovery και Wayback recon, και παράγει απο-διπλοποιημένες αναφορές (JSON/CSV/HTML/PDF). Χρησιμοποίησέ το μόνο σε συστήματα που σου ανήκουν ή έχεις ρητή άδεια να ελέγξεις.

**Τοποθεσία Αποθήκευσης:** `Ο προεπιλεγμένος φάκελος αποτελεσμάτων είναι το ./bughunter_out/ μέσα στον κατάλογο εκτέλεσης του script. Με την επιλογή --output PATH μπορείς να ορίσεις διαφορετικό φάκελο. Οι αναφορές περιλαμβάνουν τα report.json, report.csv και report.html, καθώς και προαιρετικά αρχεία report.pdf, ζωντανής παρακολούθησης και σημείων επαναφοράς.`


</details>

<details>
<summary>Dark</summary>




**Τι Βοηθά Να Λύσεις:** Συλλογή και οργάνωση δημόσιου Tor/.onion OSINT σε εξουσιοδοτημένη έρευνα χωρίς χειροκίνητη καταγραφή κάθε αποτελέσματος.

**Περιγραφή:** Ένα εξειδικευμένο εργαλείο OSINT και crawler για το Dark Web, σχεδιασμένο για ανάλυση δικτύου Tor. Διαθέτει αυτοματοποιημένη σύνδεση Tor, ενσωμάτωση αναζήτησης Ahmia και αναδρομικό crawler για ιστοσελίδες .onion. Το εργαλείο χρησιμοποιεί ένα αρθρωτό σύστημα πρόσθετων για την εξαγωγή συγκεκριμένων τύπων δεδομένων (Email, διευθύνσεις BTC/XMR, κλειδιά PGP, Τηλέφωνα) και υποστηρίζει την αποθήκευση στιγμιότυπων. Προσφέρει λειτουργία Curses TUI και CLI, με αποτελέσματα εξαγώγιμα σε JSON, CSV και TXT. Χρησιμοποίησέ το μόνο σε συστήματα που σου ανήκουν ή έχεις ρητή άδεια να ελέγξεις.

**Τοποθεσία Αποθήκευσης:** `Τα αποτελέσματα αποθηκεύονται στο /sdcard/Download/DarkNet/ με εναλλακτική διαδρομή στο ~/DarkNet/. JSON, CSV, TXT, snapshots και αποτελέσματα πρόσθετων γράφονται εκεί, ενώ τα πρόσθετα αποθηκεύονται στον υποφάκελο plugins/.`


</details>

<details>
<summary>DedSec's Network</summary>




**Τι Βοηθά Να Λύσεις:** Συνδυασμός συνηθισμένων network diagnostics, OSINT, downloading και εξουσιοδοτημένων web-audit εργασιών ώστε να μη χρειάζεσαι ξεχωριστό script για κάθε έλεγχο.

**Περιγραφή:** Μια προηγμένη εργαλειοθήκη δικτύου χωρίς root. Διαθέτει αναδρομικό πρόγραμμα λήψης ιστοσελίδων με υποστήριξη ZIP, πολυνηματικό σαρωτή θυρών, δοκιμή ταχύτητας internet και εργαλεία OSINT (WHOIS, DNS, Reverse IP). Περιλαμβάνει σαρωτές ελέγχου ιστού για SQLi, XSS, ανίχνευση CMS και SSH brute-force. Διατηρεί τοπικό αρχείο καταγραφής ελέγχου SQLite. Χρησιμοποίησέ το μόνο σε συστήματα που σου ανήκουν ή έχεις ρητή άδεια να ελέγξεις.

**Τοποθεσία Αποθήκευσης:** `Τα config, audit_results.db και wordlists αποθηκεύονται στο ~/DedSec's Network/ στο Termux ή στο ./DedSec's Network/ αλλού. Οι ιστοσελίδες που έχουν ληφθεί μπαίνουν στο /storage/emulated/0/Download/Websites/<domain>/, με εναλλακτικές διαδρομές τα /sdcard/Download/Websites/, ~/DedSec's Network/Websites/ ή ~/Downloads/Websites/ εκτός Termux.`


</details>

<details>
<summary>Digital Footprint Finder</summary>




**Τι Βοηθά Να Λύσεις:** Διερεύνηση δημόσιου digital footprint από ένα στοιχείο και οργάνωση σχετικών δημόσιων accounts, domains, URLs, emails, IPs, ονομάτων, αριθμών τηλεφώνου και αρχείων σε ένα case.

**Περιγραφή:** Toolkit δημόσιων πηγών OSINT με Easy Mode, SQLite cases, χαρτογράφηση entities και relationships, evidence hashing, correlation και timeline analysis, bounded crawling, username/profile checks, passive network enrichment και keyless public APIs με προαιρετικά API credentials του χρήστη. Υποστηρίζει domains, URLs, usernames, emails, IPs, ονόματα, αριθμούς τηλεφώνου και τοπικά αρχεία και εξάγει Markdown, JSON, CSV, GraphML, STIX 2.1, raw evidence, ZIP packages και self-contained HTML reports.

**Τοποθεσία Αποθήκευσης:** `Τα αποτελέσματα κάθε case αποθηκεύονται στο ~/storage/downloads/Digital Footprint Finder/<Case Name>/files/ στο Termux. Εκτός Termux χρησιμοποιείται το ~/Downloads/Digital Footprint Finder/<Case Name>/files/ όταν είναι διαθέσιμο, με fallback το ~/Digital Footprint Finder/results/. App data, SQLite database, settings, cache, logs, dependencies, session data και προαιρετικά API keys αποθηκεύονται στο ~/Digital Footprint Finder/.`


</details>

<details>
<summary>Connections.py</summary>




**Τι Βοηθά Να Λύσεις:** Λειτουργία δικού σου πιστοποιημένου χώρου chat, video call και κοινής χρήσης αρχείων από το Termux, με έλεγχο ιδιοκτησίας μηνυμάτων και δικαιωμάτων πρόσβασης από τον server.

**Περιγραφή:** Αυτοφιλοξενούμενος server Connections για Termux που συνδυάζει chat σε πραγματικό χρόνο, κλήσεις βίντεο WebRTC, μεταφορά αρχείων σε τμήματα και το DedSec's Database σε ένα ενιαίο περιβάλλον με πιστοποίηση. Υποστηρίζει αρχεία έως 150 MB, ισχυρό αυτόματα δημιουργημένο μυστικό κλειδί μίας χρήσης, πρόσβαση μέσω Cloudflare και Tor, περιορισμό ρυθμού αιτημάτων, ενέργειες Database με προστασία CSRF, ταυτότητες και ιδιοκτησία μηνυμάτων που ελέγχονται από τον server, καθώς και δικαιώματα moderator όπου ο πρώτος χρήστης που συνδέεται μπορεί να διαγράφει οποιοδήποτε μήνυμα, ενώ οι υπόλοιποι μπορούν να διαγράφουν ή να επεξεργάζονται μόνο τα δικά τους. Τα αρχεία του chat μεταφέρονται σε προστατευμένα τμήματα αντί για υπερβολικά μεγάλα Socket.IO/Base64 μηνύματα και η πρόσβαση μέσω LAN είναι απενεργοποιημένη από προεπιλογή, εκτός αν ενεργοποιηθεί ρητά. Χρησιμοποίησέ το μόνο σε συστήματα και δίκτυα που σου ανήκουν ή έχεις άδεια να διαχειρίζεσαι.

**Τοποθεσία Αποθήκευσης:** `Τα κοινόχρηστα αρχεία αποθηκεύονται στο ~/Downloads/DedSec's Database/. Αν ο φάκελος δεν μπορεί να δημιουργηθεί, το fallback είναι ./DedSec_Database_Files/ στον τρέχοντα κατάλογο. Τα δεδομένα λειτουργίας του Tor αποθηκεύονται ξεχωριστά στο ~/.foxchat_tor/.`


</details>

<details>
<summary>Link Shield</summary>




**Τι Βοηθά Να Λύσεις:** Έλεγχος redirects, HTTPS, domains και ύποπτων URL patterns πριν ανοίξεις έναν άγνωστο σύνδεσμο.

**Περιγραφή:** Εργαλείο ελέγχου συνδέσμων: ακολουθεί redirects, ελέγχει HTTPS/SSL, εντοπίζει ύποπτα domains/μοτίβα και βγάζει αναφορά ρίσκου πριν ανοίξεις σύνδεσμο. Χρησιμοποίησέ το μόνο σε συστήματα που σου ανήκουν ή έχεις ρητή άδεια να ελέγξεις.

**Τοποθεσία Αποθήκευσης:** `Δεν δημιουργείται ξεχωριστός φάκελος αποτελεσμάτων. Το linkshield_config_en.json, τα user-named JSON/Markdown αναφορές και τα linkshield_batch_report.json/.csv αποθηκεύονται στον τρέχοντα κατάλογο.`


</details>

<details>
<summary>Masker</summary>




**Τι Βοηθά Να Λύσεις:** Δημιουργία καθαρών test links και έλεγχος redirect behavior για δικά σου demos και εξουσιοδοτημένα awareness workflows.

**Περιγραφή:** URL helper για καθαρά, ευανάγνωστους δοκιμαστικούς συνδέσμους και έλεγχο συμπεριφορά ανακατεύθυνσης στα δικά σου workflows. Παρουσιάζεται μόνο για οργάνωση, demos και εξουσιοδοτημένη εκπαίδευση ευαισθητοποίησης, ποτέ για να κρύψει κακόβουλα links ή να ξεγελάσει κόσμο.

**Τοποθεσία Αποθήκευσης:** `Δεν αποθηκεύονται αρχεία. Το URL που δημιουργήθηκε εμφανίζεται στο terminal.`


</details>

<details>
<summary>QR Code Generator</summary>




**Τι Βοηθά Να Λύσεις:** Μετατροπή κειμένου ή links σε QR codes γρήγορα από Termux για sharing, testing ή έντυπες ροές.

**Περιγραφή:** Δημιουργός κωδικού QR βασισμένος σε Python που δημιουργεί κωδικούς QR για URLs και τους αποθηκεύει στο φάκελο Downloads/QR Codes. Διαθέτει αυτόματη εγκατάσταση εξαρτήσεων, φιλική προς τον χρήστη διεπαφή και χειρισμό σφαλμάτων για αξιόπιστη λειτουργία. Χρησιμοποίησέ το μόνο σε συστήματα που σου ανήκουν ή έχεις ρητή άδεια να ελέγξεις.

**Τοποθεσία Αποθήκευσης:** `Τα εικόνες PNG που δημιουργούνται αποθηκεύονται στο ~/storage/downloads/QR Codes/.`


</details>

<details>
<summary>Sod</summary>




**Τι Βοηθά Να Λύσεις:** Μέτρηση της συμπεριφοράς εφαρμογής που ελέγχεις υπό φορτίο ώστε να εντοπίζονται performance limits πριν τα συναντήσουν πραγματικοί χρήστες.

**Περιγραφή:** Ένα ολοκληρωμένο εργαλείο δοκιμής φόρτου για εφαρμογές web, με πολλαπλές μεθόδους δοκιμής (HTTP, WebSocket, προσομοίωση βάσης δεδομένων, μεταφόρτωση αρχείων, μικτό φόρτο εργασίας), μετρήσεις σε πραγματικό χρόνο και αυτόματη εγκατάσταση εξαρτήσεων. Προηγμένο πλαίσιο δοκιμής απόδοσης με ρεαλιστική προσομοίωση συμπεριφοράς χρήστη. Χρησιμοποίησέ το μόνο σε συστήματα που σου ανήκουν ή έχεις ρητή άδεια να ελέγξεις.

**Τοποθεσία Αποθήκευσης:** `Το αρχείο ρυθμίσεων load_test_config.json αποθηκεύεται στον τρέχοντα κατάλογο. Τα αποτελέσματα δοκιμών εμφανίζονται στο terminal και δεν γράφονται σε αρχείο αναφοράς.`


</details>

<details>
<summary>Store Scrapper</summary>




**Τι Βοηθά Να Λύσεις:** Εξαγωγή και οργάνωση δημόσιων δεδομένων προϊόντων/κατηγοριών από stores που επιτρέπεται να αναλύσεις αντί για χειροκίνητη συλλογή ανά σελίδα.

**Περιγραφή:** Μονοαρχείο Python store scrapper για Termux που λειτουργεί χωρίς root. Δοκιμάζει πολλούς τρόπους για να βρίσκει κατηγορίες και προϊόντα σε απλές HTML σελίδες αλλά και σε πολλά JS-style stores, διαβάζοντας HTML, JSON-LD, embedded JSON, sitemaps, Shopify endpoints, WooCommerce APIs, generic product cards, breadcrumbs, OpenGraph/meta tags και εσωτερικούς συνδέσμους. Αποθηκεύει όσο τρέχει, ξεκινά πλήρες scraping προϊόντος μόλις βρεθεί κάθε προϊόν, δείχνει live κατάσταση στο terminal, χρησιμοποιεί το Enter ως προεπιλογή στα prompts και οργανώνει τα αποτελέσματα σε φακέλους store/category/product με κατεβασμένες εικόνες. Χρησιμοποίησέ το μόνο σε συστήματα που σου ανήκουν ή έχεις ρητή άδεια να ελέγξεις.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα προϊόντων αποθηκεύονται στο ~/storage/downloads/Store Scrapper/<Store>/<Category>/<Product>/. Αν το Termux Downloads δεν είναι διαθέσιμο, χρησιμοποιείται το ~/downloads/Store Scrapper/. Οι φάκελοι προϊόντων μπορούν να περιέχουν FOUND.txt, metadata.json, summary.txt, description.txt, images/ και images.json, ενώ τα αρχεία εντοπισμού και κατάστασης εκτέλεσης μένουν στη δομή αποτελεσμάτων του καταστήματος.`


</details>


<a id="greek-personal-information-capture"></a>

<h2>Συλλογή Προσωπικών Πληροφοριών (Μόνο για Εκπαιδευτική Χρήση)</h2>


Αυτά τα scripts είναι training simulations που έχουν στόχο να βοηθούν τους χρήστες να κατανοούν πώς μπορεί να παρουσιάζονται παραπλανητικές σελίδες συλλογής προσωπικών δεδομένων, ώστε να τις αναγνωρίζουν και να αμύνονται καλύτερα απέναντί τους σε ελεγχόμενα περιβάλλοντα.

<details>
<summary>Fake Back Camera Page</summary>




**Τι Βοηθά Να Λύσεις:** Εκτέλεση εξουσιοδοτημένων awareness demos που δείχνουν πώς παραπλανητικές σελίδες μπορεί να ζητούν πρόσβαση στην κάμερα, ώστε να αναγνωρίζονται ευκολότερα permission prompts και social-engineering risks.

**Περιγραφή:** Το Fake Back Camera Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Back Camera. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Οι καταγεγραμμένες εικόνες της πίσω κάμερας και τα σχετικά δεδομένα κειμένου αποθηκεύονται στο ~/storage/downloads/Camera-Phish-Back/.`


</details>

<details>
<summary>Fake Back Camera Video Page</summary>




**Τι Βοηθά Να Λύσεις:** Εκτέλεση εξουσιοδοτημένων awareness demos που δείχνουν πώς παραπλανητικές σελίδες μπορεί να ζητούν πρόσβαση στην κάμερα, ώστε να αναγνωρίζονται ευκολότερα permission prompts και social-engineering risks.

**Περιγραφή:** Το Fake Back Camera Video Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Back Camera Video. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα καταγεγραμμένα βίντεο WEBM της πίσω κάμερας και τα σχετικά δεδομένα κειμένου αποθηκεύονται στο ~/storage/downloads/Back Camera Videos/.`


</details>

<details>
<summary>Fake Card Details Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake Card Details Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Card Details. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα υποβληθέντα δεδομένα ενεργοποίησης κάρτας αποθηκεύονται στο ~/storage/downloads/CardActivations/.`


</details>

<details>
<summary>Fake Chrome Verification Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake Chrome Verification Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Chrome Verification. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα επαλήθευσης του Chrome, μαζί με τα σχετικά αρχεία καταγραφής και τις συνοπτικές αναφορές, αποθηκεύονται στον φάκελο ~/storage/downloads/Chrome Verification/.`


</details>

<details>
<summary>Fake Data Grabber Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake Data Grabber Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Data Grabber. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα collected application information αποθηκεύονται στο ~/storage/downloads/Peoples_Lives/, μαζί με το application_info.txt.`


</details>

<details>
<summary>Fake Discord Verification Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake Discord Verification Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Discord Verification. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα επαλήθευσης του Discord, μαζί με τα σχετικά αρχεία καταγραφής και τις συνοπτικές αναφορές, αποθηκεύονται στον φάκελο ~/storage/downloads/Discord Verification/.`


</details>

<details>
<summary>Fake Facebook Verification Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake Facebook Verification Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Facebook Verification. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα επαλήθευσης του Facebook, μαζί με τα σχετικά αρχεία καταγραφής και τις συνοπτικές αναφορές, αποθηκεύονται στον φάκελο ~/storage/downloads/Facebook Verification/.`


</details>

<details>
<summary>Fake Front Camera Page</summary>




**Τι Βοηθά Να Λύσεις:** Εκτέλεση εξουσιοδοτημένων awareness demos που δείχνουν πώς παραπλανητικές σελίδες μπορεί να ζητούν πρόσβαση στην κάμερα, ώστε να αναγνωρίζονται ευκολότερα permission prompts και social-engineering risks.

**Περιγραφή:** Το Fake Front Camera Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Front Camera. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Οι καταγεγραμμένες εικόνες της μπροστινής κάμερας και τα σχετικά δεδομένα κειμένου αποθηκεύονται στο ~/storage/downloads/Camera-Phish-Front/.`


</details>

<details>
<summary>Fake Front Camera Video Page</summary>




**Τι Βοηθά Να Λύσεις:** Εκτέλεση εξουσιοδοτημένων awareness demos που δείχνουν πώς παραπλανητικές σελίδες μπορεί να ζητούν πρόσβαση στην κάμερα, ώστε να αναγνωρίζονται ευκολότερα permission prompts και social-engineering risks.

**Περιγραφή:** Το Fake Front Camera Video Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Front Camera Video. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα καταγεγραμμένα βίντεο WEBM της μπροστινής κάμερας και τα σχετικά δεδομένα κειμένου αποθηκεύονται στο ~/storage/downloads/Front Camera Videos/.`


</details>

<details>
<summary>Fake Google Location Page</summary>




**Τι Βοηθά Να Λύσεις:** Εκτέλεση εξουσιοδοτημένων awareness demos που δείχνουν πώς παραπλανητικές σελίδες μπορεί να ζητούν ή να εκθέτουν δεδομένα τοποθεσίας.

**Περιγραφή:** Το Fake Google Location Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Google Location. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αρχεία τοποθεσίας JSON αποθηκεύονται στον φάκελο ~/storage/downloads/Locations/.`


</details>

<details>
<summary>Fake Instagram Verification Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake Instagram Verification Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Instagram Verification. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα επαλήθευσης του Instagram, μαζί με τα σχετικά αρχεία καταγραφής και τις συνοπτικές αναφορές, αποθηκεύονται στον φάκελο ~/storage/downloads/Instagram Verification/.`


</details>

<details>
<summary>Fake Location Page</summary>




**Τι Βοηθά Να Λύσεις:** Εκτέλεση εξουσιοδοτημένων awareness demos που δείχνουν πώς παραπλανητικές σελίδες μπορεί να ζητούν ή να εκθέτουν δεδομένα τοποθεσίας.

**Περιγραφή:** Το Fake Location Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Location. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αρχεία τοποθεσίας JSON αποθηκεύονται στον φάκελο ~/storage/downloads/Locations/.`


</details>

<details>
<summary>Fake Microphone Page</summary>




**Τι Βοηθά Να Λύσεις:** Εκτέλεση εξουσιοδοτημένων awareness demos που δείχνουν πώς παραπλανητικές σελίδες μπορεί να ζητούν πρόσβαση στο μικρόφωνο.

**Περιγραφή:** Το Fake Microphone Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Microphone. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα καταγεγραμμένα audio, τα converted WAV files και τα σχετικά δεδομένα κειμένου αποθηκεύονται στο ~/storage/downloads/Recordings/.`


</details>

<details>
<summary>Fake OnlyFans Verification Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake OnlyFans Verification Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από OnlyFans Verification. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα επαλήθευσης του OnlyFans, μαζί με τα σχετικά αρχεία καταγραφής και τις συνοπτικές αναφορές, αποθηκεύονται στον φάκελο ~/storage/downloads/OnlyFans Verification/.`


</details>

<details>
<summary>Fake Steam Verification Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake Steam Verification Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Steam Verification. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα επαλήθευσης του Steam, μαζί με τα σχετικά αρχεία καταγραφής και τις συνοπτικές αναφορές, αποθηκεύονται στον φάκελο ~/storage/downloads/Steam Verification/.`


</details>

<details>
<summary>Fake Twitch Verification Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake Twitch Verification Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από Twitch Verification. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα επαλήθευσης του Twitch, μαζί με τα σχετικά αρχεία καταγραφής και τις συνοπτικές αναφορές, αποθηκεύονται στον φάκελο ~/storage/downloads/Twitch Verification/.`


</details>

<details>
<summary>Fake YouTube Verification Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο lab του πώς fake verification/data-entry flows μπορούν να πιέσουν χρήστες να μοιραστούν ευαίσθητες πληροφορίες, ώστε αυτά τα patterns να αναγνωρίζονται ευκολότερα.

**Περιγραφή:** Το Fake YouTube Verification Page είναι εκπαιδευτική επίδειξη ευαισθητοποίησης με συναίνεση για να δείχνει πώς παραπλανητικά permission prompts μπορούν να πιέσουν κάποιον να μοιραστεί ευαίσθητη πρόσβαση γύρω από YouTube Verification. Χρησιμοποίησέ το μόνο σε ελεγχόμενο εργαστήριο, με δοκιμαστικά δεδομένα, screenshots ή καθαρή άδεια από συμμετέχοντες. Δεν παρουσιάζεται ως εργαλείο κλοπής πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα επαλήθευσης του YouTube, μαζί με τα σχετικά αρχεία καταγραφής και τις συνοπτικές αναφορές, αποθηκεύονται στον φάκελο ~/storage/downloads/YouTube Verification/.`


</details>


<a id="greek-fake-pages"></a>

<h2>Ψεύτικες Σελίδες (Μόνο για Εκπαιδευτική Χρήση)</h2>


Αυτά τα scripts είναι εκπαιδευτικά simulations που έχουν στόχο να βοηθούν τους χρήστες να αναγνωρίζουν social-engineering patterns, ψεύτικες reward pages, ψεύτικες verification flows και imitation brand pages που συχνά χρησιμοποιούνται για να πιέζουν ανθρώπους σε μη ασφαλείς ενέργειες.

<details>
<summary>Fake Apple iCloud Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Apple iCloud Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Apple iCloud προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Apple iCloud/.`


</details>

<details>
<summary>Fake Discord Nitro Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Discord Nitro Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Discord Nitro προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Discord Nitro/.`


</details>

<details>
<summary>Fake Epic Games Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Epic Games Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Epic Games προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Epic Games/.`


</details>

<details>
<summary>Fake Facebook Friends Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Facebook Friends Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Facebook Friends προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Facebook Friends/.`


</details>

<details>
<summary>Fake Free Robux Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Free Robux Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Free Robux προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Roblox Robux/.`


</details>

<details>
<summary>Fake GitHub Pro Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake GitHub Pro Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες GitHub Pro προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/GitHub Pro/.`


</details>

<details>
<summary>Fake Google Free Money Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Google Free Money Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Google Free Money προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Google Free Money/.`


</details>

<details>
<summary>Fake Instagram Followers Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Instagram Followers Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Instagram Followers προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Instagram Followers/.`


</details>

<details>
<summary>Fake MetaMask Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake MetaMask Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες MetaMask προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/MetaMask/.`


</details>

<details>
<summary>Fake Microsoft 365 Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Microsoft 365 Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Microsoft 365 προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Microsoft 365/.`


</details>

<details>
<summary>Fake OnlyFans Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake OnlyFans Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες OnlyFans προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/OnlyFans/.`


</details>

<details>
<summary>Fake PayPal Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake PayPal Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες PayPal προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας και της κάρτας γράφονται στον φάκελο ~/storage/downloads/PayPal/.`


</details>

<details>
<summary>Fake Pinterest Pro Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Pinterest Pro Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Pinterest Pro προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Pinterest Pro/.`


</details>

<details>
<summary>Fake PlayStation Network Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake PlayStation Network Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες PlayStation Network προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/PlayStation Network/.`


</details>

<details>
<summary>Fake Reddit Karma Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Reddit Karma Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Reddit Karma προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Reddit Karma/.`


</details>

<details>
<summary>Fake Snapchat Friends Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Snapchat Friends Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Snapchat Friends προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Snapchat Friends/.`


</details>

<details>
<summary>Fake Steam Games Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Steam Games Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Steam Games προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Steam Games/.`


</details>

<details>
<summary>Fake Steam Wallet Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Steam Wallet Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Steam Wallet προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Steam Wallet/.`


</details>

<details>
<summary>Fake TikTok Followers Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake TikTok Followers Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες TikTok Followers προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/TikTok Followers/.`


</details>

<details>
<summary>Fake Trust Wallet Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Trust Wallet Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Trust Wallet προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Trust Wallet/.`


</details>

<details>
<summary>Fake Twitch Subs Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Twitch Subs Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Twitch Subs προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Twitch Subs/.`


</details>

<details>
<summary>Fake Twitter Followers Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Twitter Followers Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Twitter Followers προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Twitter Followers/.`


</details>

<details>
<summary>Fake What's Up Dude Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake What's Up Dude Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες What's Up Dude προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/WhatsUp Dude/.`


</details>

<details>
<summary>Fake Xbox Live Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake Xbox Live Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες Xbox Live προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/Xbox Live/.`


</details>

<details>
<summary>Fake YouTube Subscribers Page</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη σε εξουσιοδοτημένο phishing-awareness lab του πώς μια πειστική look-alike προσφορά ή login page μπορεί να παραπλανήσει χρήστες.

**Περιγραφή:** Το Fake YouTube Subscribers Page είναι mock phishing-awareness page για να δείχνει πώς ψεύτικες YouTube Subscribers προσφορές, giveaways, upgrades ή login prompts χειραγωγούν την εμπιστοσύνη. Χρησιμοποίησέ το μόνο για εκπαίδευση, screenshots ή consent-based training με dummy accounts. Ποτέ για συλλογή πραγματικών credentials, καρτών, wallets ή προσωπικών πληροφοριών.

**Τοποθεσία Αποθήκευσης:** `Τα αποθηκευμένα δεδομένα της φόρμας γράφονται στον φάκελο ~/storage/downloads/YouTube Subscribers/.`


</details>


<a id="greek-games"></a>

<h2>Παιχνίδια</h2>


<details>
<summary>Buzz</summary>




**Τι Βοηθά Να Λύσεις:** Εξάσκηση σε λογική προγραμματισμού, terminal interaction και δομή project μέσα από ένα playable local experience.

**Περιγραφή:** Ένα text-only παιχνίδι trivia για Termux με ενσωματωμένη σταθερή βάση 15.000 ερωτήσεων (χωρίς δημιουργία κατά την εκτέλεση). Υποστηρίζει 1–2 παίκτες (pass-and-play), πολλούς τύπους γύρων, φίλτρο δυσκολίας (Όλες/Εύκολες/Μέτριες/Δύσκολες), προφίλ, ρυθμίσεις και πίνακες βαθμολογίας. Ελαφρύ παιχνίδι τερματικού με γρήγορους χειρισμούς και δυνατότητα επανάληψης.

**Τοποθεσία Αποθήκευσης:** `Όλα τα δεδομένα του παιχνιδιού αποθηκεύονται στο ~/Buzz/data/: questions_en.jsonl.gz, highscores.json, profiles.json και settings.json.`


</details>

<details>
<summary>CTF God</summary>




**Τι Βοηθά Να Λύσεις:** Εξάσκηση σε λογική προγραμματισμού, terminal interaction και δομή project μέσα από ένα playable local experience.

**Περιγραφή:** Πλήρες CTF παιχνίδι για Termux σε fullscreen Curses, με story mode, αποστολές, daily challenges, τυχαία boss levels, κατάστημα hints, achievements & ranks, εισαγωγή/εξαγωγή challenge packs, tournament mode και anti‑cheat/integrity checks. Περιλαμβάνει ενσωματωμένο level editor. Ελαφρύ παιχνίδι τερματικού με γρήγορους χειρισμούς και δυνατότητα επανάληψης.

**Τοποθεσία Αποθήκευσης:** `Οι χώροι εργασίας των προκλήσεων αποθηκεύονται στο /storage/emulated/0/Download/CTF God/, με εναλλακτικές διαδρομές τα ~/storage/downloads/CTF God/ και ~/CTF God/. Τα προφίλ, πρόοδος, πακέτα και προσαρμοσμένες προκλήσεις αποθηκεύονται στο ~/.ctf_god/ (state.json, custom.json, packs/).`


</details>

<details>
<summary>Detective</summary>




**Τι Βοηθά Να Λύσεις:** Εξάσκηση σε λογική προγραμματισμού, terminal interaction και δομή project μέσα από ένα playable local experience.

**Περιγραφή:** Ένα story-driven παιχνίδι ντετέκτιβ για Termux στο terminal με διευρυμένη σταθερή βιβλιοθήκη υποθέσεων, πλουσιότερα lore dossiers, φήμες περιοχών, side stories και επιπλέον story threads. Παρακολουθήστε στοιχεία, ανακρίνετε υπόπτους, δείτε suspect rosters, χτίστε ASCII case board και timeline και διαχειριστείτε την πρόοδο με 3 save slots και autosave. Περιλαμβάνει 4 δυσκολίες, notes/evidence tracking, checkpoint hints και γρήγορες εντολές όπως :help, :guide, :lore, :suspects, :board, :timeline, :hint και :save.

**Τοποθεσία Αποθήκευσης:** `Όλες οι αποθηκεύσεις αποθηκεύονται στο ~/Detective/: player.json, highscores.json και savegame_slot1.json έως savegame_slot3.json.`


</details>

<details>
<summary>Tamagotchi</summary>




**Τι Βοηθά Να Λύσεις:** Εξάσκηση σε λογική προγραμματισμού, terminal interaction και δομή project μέσα από ένα playable local experience.

**Περιγραφή:** Ένα πλήρως χαρακτηριστικό παιχνίδι κατοικίδιου terminal. Τρέφετε, παίζετε, καθαρίζετε και εκπαιδεύετε το κατοικίδιό σας. Μην το αφήσετε να πεθάνει. Προηγμένο παιχνίδι προσομοίωσης εικονικού κατοικίδιου με ολοκληρωμένο σύστημα διαχείρισης. Χαρακτηριστικά περιλαμβάνουν εξέλιξη κατοικίδιου μέσα από στάδια ζωής, χαρακτηριστικά προσωπικότητας, ανάπτυξη δεξιοτήτων, μίνι παιχνίδια, σύστημα εργασίας και συνταξιοδότηση κληρονομιάς. Ελαφρύ παιχνίδι τερματικού με γρήγορους χειρισμούς και δυνατότητα επανάληψης.

**Τοποθεσία Αποθήκευσης:** `Η αποθήκευση του Tamagotchi αποθηκεύεται στο ~/.termux_tamagotchi_v8.json.`


</details>

<details>
<summary>Pet Friends</summary>




**Τι Βοηθά Να Λύσεις:** Εξάσκηση σε λογική προγραμματισμού, terminal interaction και δομή project μέσα από ένα playable local experience.

**Περιγραφή:** Το Pet Friends.py είναι ένα fullscreen idle παιχνίδι εικονικών συντρόφων για Termux με πάνω από 160 πραγματικά, θρυλικά και μυθικά κατοικίδια. Υιοθέτησε, τάισε, χάιδεψε, πλύνε, εκπαίδευσε, δέσου, μετονόμασε, άλλαξε χρώμα και εξέλιξε τους συντρόφους σου, ολοκληρώνοντας quests, contracts, expeditions, achievements, festivals, adventure-board progress και crates με διαφορετικές σπανιότητες. Περιλαμβάνει animated ASCII pets, τοπικά παραγόμενα sound effects και συνεχή background music, εκπαιδευτικά facts για κάθε είδος με τη μυθολογία καθαρά επισημασμένη, economy και upgrades, care requests, local-network battles και trades, καθώς και μόνιμη αποθήκευση προόδου χωρίς third-party Python packages.

**Τοποθεσία Αποθήκευσης:** `Η πρόοδος του παιχνιδιού αποθηκεύεται στο ~/Pet Friends/petfriends_save.json. Τα παραγόμενα sound effects και η background music αποθηκεύονται στο ~/Pet Friends/sounds/.`


</details>

<details>
<summary>Terminal Arcade</summary>




**Τι Βοηθά Να Λύσεις:** Εξάσκηση σε λογική προγραμματισμού, terminal interaction και δομή project μέσα από ένα playable local experience.

**Περιγραφή:** Πακέτο arcade για τερματικό με πολλά mini-games σε ένα script. Αποθηκεύει δεδομένα στο ~/Terminal Arcade/ και τρέχει ομαλά σε Termux/Linux. Ελαφρύ παιχνίδι τερματικού με γρήγορους χειρισμούς και δυνατότητα επανάληψης.

**Τοποθεσία Αποθήκευσης:** `Τα δεδομένα του arcade αποθηκεύονται στο ~/Terminal Arcade/. Τα υψηλότερες βαθμολογίες και το πρόσφατο ιστορικό βαθμολογιών αποθηκεύονται στο ~/Terminal Arcade/highscores.json.`


</details>


<a id="greek-other-tools"></a>

<h2>Άλλα Εργαλεία</h2>


<details>
<summary>Android App Launcher</summary>




**Τι Βοηθά Να Λύσεις:** Εκκίνηση και οργάνωση Android εφαρμογών από Termux-centered workflow όταν θέλεις γρηγορότερη πρόσβαση από το terminal.

**Περιγραφή:** Βοηθητικό πρόγραμμα για διαχείριση εφαρμογών Android απευθείας από το terminal. Μπορεί να εκκινήσει εφαρμογές, να εξάγει αρχεία APK, να απεγκαταστήσει εφαρμογές και να αναλύσει δικαιώματα ασφαλείας. Προηγμένο εργαλείο διαχείρισης εφαρμογών Android και ανάλυσης ασφαλείας. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Τα αρχεία APK που εξάγονται αποθηκεύονται στον φάκελο ~/storage/shared/Download/Extracted APK's/. Οι αναφορές ασφαλείας αποθηκεύονται στο ~/storage/shared/Download/App_Security_Reports/ με όνομα <app>_security_report.txt.`


</details>

<details>
<summary>Loading Screen</summary>




**Τι Βοηθά Να Λύσεις:** Προσθήκη επαναχρησιμοποιήσιμου loading/transition experience σε local projects ώστε τα μεγάλα startup βήματα να είναι πιο ξεκάθαρα στον χρήστη.

**Περιγραφή:** Εξατομίκευση εκκίνησης Termux με ASCII art loading screens. Υποστηρίζει custom art, καθυστέρηση και αυτόματο setup/cleanup για εμφάνιση μία φορά. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Δεν δημιουργείται ξεχωριστός φάκελος αποτελεσμάτων. Το επιλεγμένη οθόνη φόρτωσης γράφεται απευθείας στο ~/.bash_profile.`


</details>

<details>
<summary>Password Master</summary>




**Τι Βοηθά Να Λύσεις:** Δημιουργία και διαχείριση ισχυρότερων ροών password generation/checking αντί για εύκολα απομνημονεύσιμα αλλά αδύναμα patterns.

**Περιγραφή:** Ολοκληρωμένο σύνολο διαχείρισης κωδικών πρόσβασης με κρυπτογραφημένη αποθήκευση θησαυροφυλακίου, δημιουργία κωδικών, ανάλυση ισχύος και εργαλεία βελτίωσης. Περιλαμβάνει AES-256 κρυπτογραφημένο θησαυροφυλάκιο με προστασία κύριου κωδικού πρόσβασης, γεννήτρια τυχαίων κωδικών, γεννήτρια φράσεων πρόσβασης, αναλυτή ισχύος κωδικού και προτάσεις βελτίωσης κωδικών. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Το encrypted vault αποθηκεύεται ως ./my_vault.enc στον τρέχοντα κατάλογο. Τα αντίγραφα ασφαλείας αποθηκεύονται στο /storage/emulated/0/Download/Password Master Backup/vault_backup.enc ή στο ~/Downloads/Password Master Backup/ εκτός Android.`


</details>

<details>
<summary>Termux Backup Restore</summary>




**Τι Βοηθά Να Λύσεις:** Δημιουργία και επαναφορά backups αρχείων Termux πριν από updates, migrations ή αλλαγές με ρίσκο.

**Περιγραφή:** Δημιουργία και επαναφορά αντιγράφων ασφαλείας για Termux: δημιουργεί συμπιεσμένο αντίγραφο ασφαλείας των αρχείων σου στα Downloads και μπορεί να τα επαναφέρει με ελέγχους ακεραιότητας. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Το αρχείο αντιγράφου ασφαλείας αποθηκεύεται ως /storage/emulated/0/Download/name_backup.zip. Τα τμήματα διαχωρισμένου αρχείου δημιουργούνται δίπλα στο archive. Το backup_config.json αποθηκεύεται στον τρέχοντα κατάλογο.`


</details>

<details>
<summary>Termux Repair Wizard</summary>




**Τι Βοηθά Να Λύσεις:** Διάγνωση συνηθισμένων προβλημάτων setup/packages στο Termux μέσω καθοδηγούμενης ροής αντί για τυχαίες εντολές.

**Περιγραφή:** Το DedSec Termux Repair Wizard είναι ένα πακέτο διάγνωσης και επιδιόρθωσης χωρίς root για σφάλματα αποθετηρίων και mirrors, αποτυχίες apt/dpkg, πρόσβαση στον αποθηκευτικό χώρο, δικαιώματα, TLS certificates, προσωρινά αρχεία, Python/pip και προβλήματα shell/PATH. Η λειτουργία Script Keeper σαρώνει ένα script ή ολόκληρο φάκελο χωρίς να εκτελεί άμεσα τα scripts, αναγνωρίζει περισσότερες από 20 γλώσσες μαζί με αρχεία χωρίς επέκταση που περιέχουν shebang, ελέγχει σύνταξη, περιβάλλοντα εκτέλεσης, εντολές, imθύρες, modules και συνηθισμένα αρχεία manifest έργων, και μπορεί μετά από επιβεβαίωση να εγκαταστήσει εξαρτήσεις που λείπουν από Termux ή από τα αντίστοιχα διαχειριστές πακέτων κάθε γλώσσας. Για νεότερες εκδόσεις Python δοκιμάζει επίσης συμβατά εναλλακτικά πακέτα για modules της βασικής βιβλιοθήκης που έχουν αφαιρεθεί. Κάθε εκτέλεση του Script Keeper δημιουργεί κατηγοριοποιημένη αναφορά με εγκαταστάσεις, διορθώσεις, προειδοποιήσεις, αποτυχίες και συντακτικά προβλήματα.

**Τοποθεσία Αποθήκευσης:** `Οι περισσότερες επιδιορθώσεις εφαρμόζονται απευθείας στα πακέτα του Termux, στα δικαιώματα αποθήκευσης, στα $HOME δικαιώματα και σε αρχεία κελύφους όπως ~/.bashrc, ~/.profile και ~/.zshrc. Οι αναφορές του Script Keeper αποθηκεύονται ως ~/DedSec/logs/script_keeper_<timestamp>.log.`


</details>


<a id="greek-no-category"></a>

<h2>Χωρίς Κατηγορία</h2>


<details>
<summary>Extra Content</summary>




**Τι Βοηθά Να Λύσεις:** Εύρεση προαιρετικών resources, templates και bonus υλικού χωρίς χειροκίνητη αναζήτηση σε όλο το repository.

**Περιγραφή:** Κόμβος extra περιεχομένου: γρήγορη πρόσβαση σε πρόσθετους πόρους, templates και προαιρετικά add-ons του DedSec toolkit. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Ο φάκελος Extra Content του repository αντιγράφεται στο ~/storage/downloads/Extra Content/.`


</details>

<details>
<summary>Settings.py</summary>




**Τι Βοηθά Να Λύσεις:** Κεντρική διαχείριση του DedSec Project και εκκίνηση ενός πλήρους browser-native desktop με advanced files, documents, media, terminal, packages, personalization, security και troubleshooting tools από το ίδιο Settings.py.

**Περιγραφή:** Το Settings.py είναι το κεντρικό control panel του DedSec Project και ο launcher του DedSec OS. Τα terminal settings menus καλύπτουν πληροφορίες project/συσκευής, updates από main και backup source, ανανέωση packages/modules, Sponsors-Only access, Save DedSec Project, το privacy-filtered offline Transfer System, prompt settings, GitHub σύνδεση/stats, Termux usage stats, HTTP Proxy & Tor utilities, menu style και auto-start, γλώσσα, credits και uninstall. Το DedSec OS προσθέτει Windows-style local desktop με movable/resizable windows, Start/taskbar/Action Center, File Explorer και κοινά Open/Save dialogs, Recycle Bin, Notepad, Web Office, Word/Excel/PowerPoint/PDF Explorer, Photo Studio, Video Editor, media/gallery/camera/recorder tools, Archive Manager, Calendar, Maps, browser, Terminal, Applications, Software Center, utilities, games, personalization, login/optional 2FA/password recovery και πλήρες Help & Troubleshooting app με guided fixes και live diagnostics. Τα built-in browser apps είναι σχεδιασμένα να λειτουργούν χωρίς X11, ενώ τα optional legacy X11 programs παραμένουν διαθέσιμα ξεχωριστά.

**Τοποθεσία Αποθήκευσης:** `Γλώσσα: ~/Language.json | Backup ρυθμίσεων Termux: ~/Termux.zip | Project archive: /storage/emulated/0/Download/DedSec Project Legacy Save.zip | Offline transfer set: /storage/emulated/0/Download/Termux Transfer/ | GitHub account: ~/.dedsec_github_account.json | Usage stats: ~/.dedsec_termux_usage_stats.json | Network utility data: ~/.dedsec_network_utilities/ και ~/.dedsec_network_utilities.json | DedSec OS desktop/config/users/workspace/runtime data: ~/DedSec OS/.`


</details>

<details>
<summary>DedSec Market</summary>




**Τι Βοηθά Να Λύσεις:** Περιήγηση, εγκατάσταση, ενημέρωση και εκκίνηση υποστηριζόμενων GitHub projects από phone-friendly Termux interface.

**Περιγραφή:** Curses-based market αποθετηρίων GitHub για Termux που εμφανίζει τα projects με το όνομα του project αντί για το ακατέργαστο όνομα του repository. Καθαρίζει και εμφανίζει σωστά το κείμενο των README, δείχνει releases και issues, υποστηρίζει ενέργειες install/update/delete και launch, κρατά watchlist και αποθηκεύει cache/state για πιο γρήγορη επαναχρησιμοποίηση. Σχεδιασμένο για το Termux, με σαφείς οδηγίες και οργανωμένα αποτελέσματα.

**Τοποθεσία Αποθήκευσης:** `Το Market state και cache αποθηκεύονται στο ~/DedSec Market/ (state.json και cache/). Τα installed repositories τοποθετούνται απευθείας στο ~/<repository-name>/, με -1, -2 κ.ο.κ. αν ο φάκελος υπάρχει ήδη.`


</details>


<a id="greek-sponsors-only"></a>

<h2>Μόνο για Χορηγούς</h2>


Το Sponsors-Only access χωρίζεται πλέον σε τρία GitHub Sponsors tiers:

| Tier | Τιμή | Τι περιλαμβάνει |
| :--- | :---: | :-------------- |
| **$3 Sponsor** | **$3/μήνα** | Τα υπάρχοντα sponsor scripts που εμφανίζονται ήδη στο website: Face Detector.py, Face Detector Heavy.py, Face Swap.py, Steganography.py, AR Terror.py και **Login Stealer.py**. |
| **$9 Pro Supporter** | **$9/μήνα** | Όλα τα scripts του $3 tier, μαζί με τα **Widget Maker.py**, **Kraken Trader.py** και **Noob Hacker.py**. |
| **$25 Ultimate Supporter** | **$25/μήνα** | Όλα όσα περιλαμβάνει το $9 tier, μαζί με **όλα τα τρέχοντα πληρωμένα DedSec Project ebooks σε Αγγλικά και Ελληνικά**, **μελλοντικά πληρωμένα ebooks όσο η χορηγία παραμένει ενεργή**, revised/updated εκδόσεις των ebooks όσο το tier είναι ενεργό και πρώιμη πρόσβαση σε νέα ebook και project releases όταν είναι διαθέσιμα. Η sponsor-script βιβλιοθήκη παραμένει η ίδια πλήρης βιβλιοθήκη 9 scripts του $9 tier. |

**• Scripts Χορηγών $3**


<details>
<summary>Face Detector.py</summary>




**Τι Βοηθά Να Λύσεις:** Πειραματισμός με face detection σε επιτρεπόμενες εικόνες ή camera input ως sponsor-only εργαλείο computer vision.

**Περιγραφή:** Τοπικό browser-based εργαλείο ανάλυσης προσώπου για Termux που λειτουργεί χωρίς root. Χρησιμοποιεί MediaPipe Face Mesh στο live feed της κάμερας, υποστηρίζει μπροστινή και πίσω κάμερα, παρακολουθεί έως και 3 πρόσωπα, σχεδιάζει αναλυτικά facial landmark overlays αντί για απλά boxes και επιτρέπει επίσης upload φωτογραφιών ή βίντεο για ανάλυση απευθείας από το interface. Μπορεί να τραβά PNG snapshots, να γράφει WEBM βίντεο, να αποθηκεύει ξεχωριστά cropped detected faces και να παρέχει τόσο local network link όσο και προαιρετικό δημόσιο Cloudflare link.

**Τοποθεσία Αποθήκευσης:** `Στο Termux, τα captures, τα recordings, τα uploaded results και τα αποθηκευμένα face crops μπαίνουν στο: ~/storage/downloads/Face Detector/. Αν το storage του Termux δεν είναι διαθέσιμο, γίνεται fallback στο ~/Face Detector/. Σε συστήματα εκτός Termux χρησιμοποιείται το ~/Downloads/Face Detector/, με εναλλακτική διαδρομή στο ~/Face Detector/. Τα εσωτερικά web αρχεία, τα certificates και τα helper binaries αποθηκεύονται στο ~/.face_detector_studio/.`


</details>

<details>
<summary>Face Detector Heavy.py</summary>




**Τι Βοηθά Να Λύσεις:** Χρήση βαρύτερης ροής face detection όταν χρειάζεσαι περισσότερες processing επιλογές και η συσκευή μπορεί να σηκώσει το επιπλέον φορτίο.

**Περιγραφή:** Πιο βαριά και επεκταμένη έκδοση ανάλυσης του face detector για Termux, χωρίς ανάγκη για root. Εκτός από live χρήση κάμερας, εναλλαγή μπροστινής/πίσω κάμερας, upload φωτογραφιών και βίντεο, PNG snapshots, WEBM recording και αποθήκευση face crops, ανεβάζει την παρακολούθηση έως και σε 30 πρόσωπα και προσθέτει TensorFlow COCO-SSD object detection πάνω στο pipeline του MediaPipe face mesh. Εμφανίζει πιο πλούσιο on-screen telemetry όπως face count, animal/object detection, εκτιμήσεις pose και gaze, facial proportions, κατάσταση στόματος και φρυδιών, asymmetry scoring και άλλα visual analysis στοιχεία, ενώ συνεχίζει να υποστηρίζει local network link και προαιρετικό δημόσιο Cloudflare link.

**Τοποθεσία Αποθήκευσης:** `Στο Termux, τα captures, τα recordings, τα uploaded results και τα αποθηκευμένα face crops μπαίνουν στο: ~/storage/downloads/Face Detector/. Αν το storage του Termux δεν είναι διαθέσιμο, γίνεται fallback στο ~/Face Detector/. Σε συστήματα εκτός Termux χρησιμοποιείται το ~/Downloads/Face Detector/, με εναλλακτική διαδρομή στο ~/Face Detector/. Τα εσωτερικά web αρχεία, τα certificates και τα helper binaries αποθηκεύονται στο ~/.face_detector_studio/.`


</details>

<details>
<summary>Face Swap.py</summary>




**Τι Βοηθά Να Λύσεις:** Δοκιμή face-swap μετασχηματισμού σε media που έχεις άδεια να χρησιμοποιήσεις.

**Περιγραφή:** Τοπικό browser-based εργαλείο face swap για Termux που λειτουργεί χωρίς root. Ανοίγει μια local camera σελίδα, σου επιτρέπει να ανεβάσεις μια source face εικόνα, να αλλάξεις ανάμεσα σε μπροστινή και πίσω κάμερα και να κάνεις blend το ανεβασμένο πρόσωπο πάνω στο live camera feed με MediaPipe Face Mesh. Η τρέχουσα έκδοση εστιάζει σε smooth face-lock λογική: κλειδώνει το ανεβασμένο πρόσωπο μία φορά, ακολουθεί το live πρόσωπο, κινεί βασικά feature patches για expressions, περιλαμβάνει smoothing, feathering, opacity, blend και skin-tone matching controls και μπορεί να αποθηκεύει PNG snapshots από τον browser. Χρησιμοποίησέ το μόνο με δικές σου εικόνες ή με ξεκάθαρη άδεια.

**Τοποθεσία Αποθήκευσης:** `Στο Termux, οι αποθηκευμένες φωτογραφίες μπαίνουν στο: /storage/emulated/0/Download/Face Swap/ ή στο ~/storage/downloads/Face Swap/, με εναλλακτική διαδρομή στο ~/Face Swap/. Σε συστήματα εκτός Termux χρησιμοποιείται το ~/Downloads/Face Swap/, με εναλλακτική διαδρομή στο ~/Face Swap/.`


</details>

<details>
<summary>Steganography.py</summary>




**Τι Βοηθά Να Λύσεις:** Εκμάθηση του πώς δεδομένα μπορούν να κρύβονται και να ανακτώνται από αρχεία για εξουσιοδοτημένη πρακτική ασφάλειας και forensics.

**Περιγραφή:** Σουίτα steganography με κωδικό για Termux. Μπορεί να δημιουργεί τυχαίες ασπρόμαυρες PNG εικόνες-φορείς, να κρυπτογραφεί μυστικό κείμενο με password-derived Fernet key, να κρύβει το κρυπτογραφημένο κείμενο μέσα σε PNG εικόνες με LSB steganography και να κάνει batch αποκωδικοποίηση κρυμμένων μηνυμάτων από όλες τις εικόνες που τοποθετούνται στον φάκελο Decrypt. Τα εξαγόμενα μηνύματα αποθηκεύονται αυτόματα ως ξεχωριστά αρχεία .txt και το script μπορεί προαιρετικά να καθαρίζει τις ήδη επεξεργασμένες εικόνες από τον φάκελο αποκωδικοποίησης μετά το scan.

**Τοποθεσία Αποθήκευσης:** `Κύριος φάκελος: /storage/emulated/0/Download/Steganography/ | Carrier/output εικόνες: /Encrypt | Εικόνες για έλεγχο κρυμμένων μηνυμάτων: /Decrypt | Εξαγόμενα αρχεία κειμένου: /Decrypted Texts.`


</details>

<details>
<summary>AR Terror.py</summary>




**Τι Βοηθά Να Λύσεις:** Πειραματισμός με local browser-based AR effects, camera interaction, recording και immersive storytelling από Termux.

**Περιγραφή:** Τοπική browser-based AR horror εμπειρία για Termux που λειτουργεί χωρίς root. Εκκινεί μια full-screen camera-driven ιστοσελίδα όπου εξερευνάς το περιβάλλον, συλλέγεις κρυμμένα logs μέσα σε archive/inventory σύστημα, χρησιμοποιείς ατμοσφαιρικά visual και audio effects, αλλάζεις ανάμεσα σε μπροστινή και πίσω κάμερα και γράφεις evidence σε WEBM όσο τρέχει η εμπειρία. Μπορεί επίσης να παρέχει τόσο local network link όσο και προαιρετικό δημόσιο Cloudflare link.

**Τοποθεσία Αποθήκευσης:** `Στο Termux, το καταγεγραμμένα evidence αποθηκεύεται στο: ~/storage/downloads/AR Terror/. Αν το storage του Termux δεν είναι διαθέσιμο, γίνεται fallback στο ~/AR Terror/. Σε συστήματα εκτός Termux χρησιμοποιείται το ~/Downloads/AR Terror/, με εναλλακτική διαδρομή στο ~/AR Terror/. Τα εσωτερικά web αρχεία, τα certificates και τα helper binaries αποθηκεύονται στο ~/.ar_terror_studio/.`


</details>

<details>
<summary>Login Stealer.py</summary>




**Τι Βοηθά Να Λύσεις:** Επίδειξη του κινδύνου credential capture σε ελεγχόμενο, ρητά εξουσιοδοτημένο awareness lab ώστε οι χρήστες να αναγνωρίζουν παραπλανητικά login flows.

**Περιγραφή:** Το Login Stealer.py είναι ένα fully working controlled login-security simulation tool για Termux που δείχνει πώς ψεύτικες login σελίδες, αντιγραμμένες authentication οθόνες, redirects, session behavior και verification-style παγίδες μπορούν να κάνουν έναν χρήστη να εμπιστευτεί λάθος σελίδα. Είναι φτιαγμένο για awareness training, lab demonstrations, screenshots και dummy-account testing ώστε οι αρχάριοι να καταλαβαίνουν πώς φαίνονται τα phishing-style login tricks πριν πέσουν σε κάτι πραγματικό. Πρέπει να χρησιμοποιείται μόνο με dummy δεδομένα, test accounts ή ξεκάθαρες permission-based παρουσιάσεις και δεν παρουσιάζεται ως εργαλείο για κλοπή πραγματικών λογαριασμών, private credentials, cookies, κάρτες, wallets ή προσωπικές πληροφορίες.

**Τοποθεσία Αποθήκευσης:** `Κύριος φάκελος: /storage/emulated/0/Download/Login Stealer/ | Χρήση μόνο με dummy δεδομένα, test accounts ή permission-based lab demonstrations.`


</details>

<details>
<summary>Widget Maker.py</summary>




**Τι Βοηθά Να Λύσεις:** Δημιουργία επαναχρησιμοποιήσιμων phone/Termux widgets ώστε συνηθισμένες εντολές ή actions να ξεκινούν ευκολότερα.

**Περιγραφή:** Το DedSec Widget Maker είναι no-root helper για Termux που δημιουργεί Android home-screen launchers για scripts του DedSec Project μέσω Termux:Widget. Σαρώνει αναδρομικά το Termux home, το shared storage και συνηθισμένους φακέλους του κινητού για DedSec, sponsor, exclusive και σχετικά Python scripts, μαζί με scripts μέσα σε κάθε προσβάσιμο φάκελο και υποφάκελο. Μετά δημιουργεί managed shortcuts στο ~/.shortcuts. Κάθε widget ανοίγει μικρό menu με Run, Show Script Path και Exit, ελέγχει το Python αρχείο πριν το τρέξει, κρατά manifest στο ~/.dedsec_widget_maker/ και μπορεί να κάνει update ή delete όλα τα managed widgets όταν αλλάζει η συλλογή των scripts σου.

**Τοποθεσία Αποθήκευσης:** `Τα managed widget launchers δημιουργούνται στο: ~/.shortcuts/ | Το state και το manifest αποθηκεύονται στο: ~/.dedsec_widget_maker/manifest.json. Τα αρχικά scripts δεν μετακινούνται· κάθε widget δείχνει πίσω στο detected source file.`


</details>

<details>
<summary>Kraken Trader.py</summary>




**Τι Βοηθά Να Λύσεις:** Έρευνα αγορών, paper-testing στρατηγικών, καταγραφή trades και οργάνωση risk calculations πριν εξεταστεί οποιαδήποτε live ενέργεια.

**Περιγραφή:** Το Kraken Trader.py είναι Termux trading research και portfolio assistant για το Kraken API. Ξεκινά σε paper mode από προεπιλογή, εμφανίζει risk disclaimer με countdown 10 δευτερολέπτων, αποθηκεύει τα πάντα στο ~/Kraken Trader/ και χρησιμοποιεί numbered menus για pair analysis, market scanning, dashboards, Sage-style strategy labs, advanced tools, beginner guides, risk/reward calculators, backtests, DCA και grid tools, paper wallet trading, paper bot loops, Kraken account tools, live order menus, order management, watchlists, crypto μαζί με stock/ETF monitoring, αναφορές, journals, logs, mode switching, diagnostics και settings. Είναι φτιαγμένο για εκπαίδευση, οργάνωση και πιο ασφαλές paper testing· δεν είναι financial advice και δεν εγγυάται κέρδος.

**Τοποθεσία Αποθήκευσης:** `Κύριος φάκελος: ~/Kraken Trader/ | Στο εσωτερικό του αποθηκεύονται οι ρυθμίσεις, το δοκιμαστικό πορτοφόλι, οι λίστες παρακολούθησης, οι προεπιλογές, οι ειδοποιήσεις, τα καλάθια, τα εργαλεία DCA και grid, τα αρχεία καταγραφής webhook, οι δοκιμές προώθησης, οι αναφορές, η προσωρινή μνήμη, τα ημερολόγια συναλλαγών και τα αρχεία σφαλμάτων. Προαιρετικά, αντίγραφα των αναφορών μπορούν να αποθηκεύονται και στις Λήψεις.`


</details>

<details>
<summary>Noob Hacker.py</summary>




**Τι Βοηθά Να Λύσεις:** Εκμάθηση εννοιών κυβερνοασφάλειας μέσα από πιο game-like progression με lessons, examples και practice.

**Περιγραφή:** Το Noob Hacker.py είναι ασφαλές offline terminal learning game για Termux που μαθαίνει σε απόλυτους αρχάριους προγραμματισμό, βασικά Python, συνήθειες Termux/Bash, debugging, local-only cybersecurity thinking, defender workflows, report writing, projects, quizzes και playable practice games. Είναι φτιαγμένο ως ένα μόνο Python script, λειτουργεί χωρίς root, κρατά την εξάσκηση σε φανταστικά/local labs, περιλαμβάνει English και Greek εκδόσεις, υποστηρίζει self-tests, save migration, progress tracking και πολλά beginner-friendly μαθήματα που οδηγούν κάποιον από μηδενική γνώση σε πρακτικές ασφαλείς δεξιότητες. Δεν επιτίθεται σε πραγματικούς στόχους, δεν σαρώνει το internet, δεν κλέβει λογαριασμούς και δεν μαθαίνει malware.

**Τοποθεσία Αποθήκευσης:** `Κύριος φάκελος: ~/Noob Hacker/ | Save file: ~/Noob Hacker/save.json | Mission log: ~/Noob Hacker/mission_log.txt | CTF labs: ~/Noob Hacker/CTF_Labs/ | Εξαγωγές: ~/Noob Hacker/Exports/.`


</details>


<a id="greek-butsystem"></a>

<h2>ButSystem.py (Αποκλειστικό)</h2>


Το ButSystem.py είναι ένας αυτοφιλοξενούμενος, local-first ιδιωτικός χώρος εργασίας για Termux που συνδυάζει ιδιωτική επικοινωνία, κρυπτογραφημένες εγγραφές, προηγμένο vault αρχείων, ειδήσεις και καιρό, καθώς και αυτόματα δημιουργημένους τοπικούς συνδέσμους, Cloudflared και Tor σε ένα ενιαίο περιβάλλον browser.

**Αποκλειστικό στο DedSec Project — περιλαμβάνεται δωρεάν:** Το ButSystem είναι ένα από τα πιο ξεχωριστά ολοκληρωμένα συστήματα του project και έχει δημιουργηθεί ειδικά για το οικοσύστημα του DedSec Project. Παρότι αποτελεί ένα από τα πιο αποκλειστικά εργαλεία του, η έκδοση που περιγράφεται εδώ διατίθεται δωρεάν μέσα από τα αρχεία και το repository, χωρίς ξεχωριστή αγορά από το Store.

### Βασικοί Τομείς Λειτουργιών ButSystem
- **Συνομιλίες, Ομάδες & Stories:** Ζωντανά προσωπικά μηνύματα, ομαδικές συνομιλίες, αποθηκευμένα μηνύματα, GIFs, φωνητικές σημειώσεις, κοινή χρήση αρχείων, χώρος συζήτησης, stories και λειτουργίες κλήσεων όπου το browser και η συσκευή το υποστηρίζουν.
- **Ασφάλεια, Πρόσβαση & Έλεγχος:** Έγκριση χρηστών, αιτήματα πρόσβασης συσκευών, σύνδεση από αποθηκευμένη συσκευή, προαιρετικό 2FA με ερωτήσεις ασφαλείας, κλειδώματα συνομιλιών με PIN, κατάσταση σύνδεσης, αναφορές, σελίδες διαχείρισης και ρυθμίσεις εμφάνισης ή λογαριασμού.
- **Προφίλ, Vault & Εργαλεία:** Επεξεργασία προφίλ, προηγμένο ιδιωτικό vault αρχείων, προαιρετικές ζωντανές τοποθεσίες, κρυπτογραφημένες εγγραφές Profiler με αναζήτηση, εισαγωγή, εξαγωγή και συνδυασμό, διαχείριση bounties από administrator και το ενσωματωμένο Face Detector.
- **Καιρός, Σύνδεσμοι & Κοινή Χρήση:** Αναζήτησε καιρό βάσει τοποθεσίας ή τρέχουσας θέσης, δες αναλυτική πρόγνωση έως 14 ημερών και χρησιμοποίησε συνδέσμους HTTPS, Cloudflared ή Tor με QR κωδικούς για λήψη. Τα αρχεία του vault μπορούν επίσης να κοινοποιούνται μέσω ελεγχόμενων συνδέσμων με προαιρετικό κωδικό, λήξη και ανάκληση.

### Όλες οι Περιοχές του ButSystem
- **Πλοήγηση & Ροή Μενού:** Το μενού πλοήγησης είναι ο βασικός κόμβος ελέγχου του ButSystem. Από εκεί μετακινείσαι ανάμεσα σε συνομιλίες, αποθηκευμένα μηνύματα, συζητήσεις, ομάδες, κλήσεις, stories, ζωντανές τοποθεσίες, αρχεία, ειδήσεις, καιρό, προφίλ, Profiler, αναφορές, ειδοποιήσεις, σελίδες διαχείρισης, ρυθμίσεις, βοήθεια και ενέργειες σύνδεσης ή αποσύνδεσης. Η επιλογή γλώσσας διατηρεί το περιβάλλον διαθέσιμο στα Αγγλικά και στα Ελληνικά.
- **Ταυτοποίηση & Πρόσβαση:** Το ButSystem ανοίγει μέσα από ροή αρχικής σελίδας, φόρτωσης, σύνδεσης και εγγραφής και μετά προσθέτει επιπλέον έλεγχο πρόσβασης όπου χρειάζεται. Αυτό περιλαμβάνει έγκριση χρήστη, αιτήματα πρόσβασης συσκευών, σύνδεση από αποθηκευμένη συσκευή, προαιρετικούς ελέγχους δύο παραγόντων με ερωτήσεις ασφαλείας και ενέργειες ανάκτησης ή επαναφοράς κωδικού ώστε η πρόσβαση να μένει δεμένη με εγκεκριμένους χρήστες και συσκευές.
- **Άμεσα Μηνύματα:** Η περιοχή προσωπικών μηνυμάτων είναι σχεδιασμένη για καθημερινές ιδιωτικές συνομιλίες. Μπορείς να στείλεις, να επεξεργαστείς ή να διαγράψεις μηνύματα, να αναζητήσεις περιεχόμενο, να επισυνάψεις πολυμέσα ή αρχεία, να χρησιμοποιήσεις GIF, να ηχογραφήσεις φωνητικές σημειώσεις και να ενεργοποιήσεις προστασίες όπως κλείδωμα με PIN και ένδειξη σύνδεσης.
- **Discussion Room:** Η περιοχή «Συζήτηση» λειτουργεί ως κοινή ροή και όχι ως προσωπική συνομιλία. Προσφέρει δημοσιεύσεις ανά κατηγορία, αναζήτηση, ανανέωση, φόρτωση επιπλέον περιεχομένου και άνοιγμα συγκεκριμένων καταχωρήσεων σε έναν ήρεμο κοινόχρηστο χώρο, ξεχωριστό από τα προσωπικά μηνύματα.
- **Ομάδες:** Η περιοχή «Ομάδες» επιτρέπει τη δημιουργία κοινόχρηστων χώρων με ρόλους και εργαλεία εποπτείας. Μπορείς να δημιουργήσεις ομάδα, να προσκαλέσεις ή να προσθέσεις μέλη, να ελέγξεις τη λίστα τους, να διαχειριστείς ενέργειες ιδιοκτήτη ή διαχειριστή, να αποχωρήσεις όταν χρειάζεται και να συνεχίσεις τη συζήτηση στην αντίστοιχη ομαδική συνομιλία με μηνύματα και συνημμένα.
- **Κλήσεις & Live Επικοινωνία:** Όπου το επιτρέπουν το πρόγραμμα περιήγησης και τα δικαιώματα της συσκευής, το ButSystem υποστηρίζει έναρξη, συμμετοχή, αποδοχή, απόρριψη, σίγαση και τερματισμό ζωντανής κλήσης. Η εμπειρία εξαρτάται από την άδεια μικροφώνου και το τρέχον περιβάλλον του προγράμματος περιήγησης.
- **Stories & Live Τοποθεσίες:** Το ButSystem καλύπτει και πιο ελαφριά εργαλεία ζωντανής κοινοποίησης. Τα Stories παρέχουν χειριστήρια δημιουργίας, προβολής και αντιδράσεων, ενώ το Live Locations προορίζεται για προαιρετική κοινοποίηση τοποθεσίας με έναρξη, διακοπή, ανανέωση και σαφή μηνύματα συναίνεσης ή προειδοποίησης πριν κοινοποιηθεί ενεργά η τοποθεσία.
- **Αρχεία, Vault & Αποθηκευμένα Media:** Η περιοχή Αρχεία και Vault λειτουργεί σαν ιδιωτικός server-style file manager. Υποστηρίζει φακέλους και πλοήγηση, κανονικά ή τμηματικά uploads με ακύρωση, αναζήτηση, κατηγορίες, φίλτρα τύπου αρχείου, ταξινόμηση, προεπισκοπήσεις, άνοιγμα και λήψη, μετονομασία, μετακίνηση, μαζικές ενέργειες, διαγραφή, σχόλια, ιστορικό δραστηριότητας, αναλυτικά στοιχεία μεγέθους, MIME και ημερομηνιών, προαιρετικό SHA-256 και ελεγχόμενους συνδέσμους κοινής χρήσης με προαιρετικό κωδικό, χρόνο λήξης και ανάκληση.
- **Προφίλ, Λογαριασμός & Εμφάνιση:** Η δική σου περιοχή προφίλ διαχειρίζεται την ταυτότητα και την παρουσίαση του λογαριασμού. Από εκεί οι χρήστες μπορούν να βλέπουν ή να επεξεργάζονται δεδομένα προφίλ, να αποθηκεύουν αλλαγές, να ανεβάζουν ή να αφαιρούν εικόνα προφίλ, να ρυθμίζουν ρυθμίσεις λογαριασμού, να ελέγχουν επιλογές εμφάνισης και να έχουν πρόσβαση σε ισχυρότερα ενέργειες λογαριασμού όπως διαγραφή λογαριασμού ή το επικίνδυνη ζώνη οριστικής διαγραφής όπου αυτό το ροή εργασίας είναι ενεργό.
- **Profiler, Διαχείριση Υποθέσεων & Face Detector:** Η πλευρά του Profiler είναι εκεί όπου το ButSystem γίνεται δομημένος χώρος πληροφοριών. Υποστηρίζει κρυπτογραφημένες εγγραφές Profiler, ροές προβολής και επεξεργασίας, τοπική αναζήτηση, εργαλεία εξαγωγής και συνδυασμού, διαχείριση bounties όπου αυτό το module είναι ενεργό και την ενσωματωμένη περιοχή Face Detector που χρησιμοποιείται για τοπικές διαδικασίες ανίχνευσης προσώπου και υποστήριξη σύγκρισης ομοιότητας μέσα στο ευρύτερο περιβάλλον του ButSystem.
- **Reports, Admin & Ρυθμίσεις Ασφάλειας:** Το επίπεδο ελέγχου του ButSystem χωρίζεται σε αναφορές, σελίδες διαχείρισης και ρυθμίσεις ασφάλειας. Εδώ οι χρήστες δημιουργούν ή ενημερώνουν αναφορές, εδώ οι διαχειριστές εγκρίνουν ή απορρίπτουν αιτήματα πρόσβασης και συσκευών, διαχειρίζονται άτομα και αρχεία χρηστών και εδώ οι κάτοχοι λογαριασμού ρυθμίζουν ρυθμίσεις ελέγχου δύο παραγόντων, κανόνες σύνδεσης συσκευών, διαδικασίες επαναφοράς κωδικού, επιλογές ιδιωτικότητας και άλλες δικλείδες που κρατούν το χώρος εργασίας οργανωμένο και ελεγχόμενο.
- **Νέα & Θεματική Ροή:** Η περιοχή Ειδήσεις δίνει στο χώρος εργασίας έναν ξεχωριστό χώρο για θεματικές ενημερώσεις χωρίς να ανακατεύονται με τα ιδιωτικές συνομιλίες. Οι χρήστες μπορούν να ανοίγουν το ροή ειδήσεων, να κινούνται ανάμεσα στα διαθέσιμα θέματα, να κάνουν ανανέωση στην τρέχουσα προβολή και να διαβάζουν ενημερώσεις από το ίδιο τοπικό περιβάλλον που χρησιμοποιείται για το υπόλοιπο ButSystem.
- **Καιρός & Προβλέψεις:** Μπορείς να αναζητήσεις πόλη, χωριό ή ταχυδρομικό κώδικα, να χρησιμοποιήσεις την τρέχουσα τοποθεσία της συσκευής, να ανανεώσεις τα αποτελέσματα και να δεις τρέχουσες συνθήκες μαζί με πρόγνωση έως 14 ημερών. Η σελίδα μπορεί να εμφανίσει πραγματική και αισθητή θερμοκρασία, υγρασία, άνεμο και ριπές, βροχόπτωση, νεφοκάλυψη, πίεση, πιθανότητα βροχής, UV, ανατολή και δύση. Οι συντεταγμένες χρησιμοποιούνται για το αίτημα και δεν αποθηκεύονται από το ButSystem.
- **Αυτόματοι Σύνδεσμοι HTTPS, Cloudflared & Tor:** Κατά την εκκίνηση, το ButSystem σερβίρει τοπικό HTTPS με αυτοδημιούργητο self-signed certificate, εμφανίζει συνδέσμους LAN και localhost και δοκιμάζει αυτόματα να δημιουργήσει Cloudflared quick tunnel και Tor hidden service. Η αρχική σελίδα εμφανίζει όσους συνδέσμους είναι διαθέσιμοι και δημιουργεί νέο QR κωδικό για λήψη για καθέναν από αυτούς.
- **Παρουσία, Παράδοση & Live Κατάσταση:** Το ButSystem κρατά τις ενεργές περιοχές άμεσο και ενημερωμένο με κατάσταση σύνδεσης μέσω περιοδικού ελέγχου, μετρητές μη αναγνωσμένα μηνύματα, κατάσταση παράδοσης και ανάγνωσης, περιοδικό έλεγχο για νέα προσωπικά ή ομαδικά μηνύματα και ζωντανές διαδικασίες ανανέωσης για συζητήσεις, locations, calls και άλλα δεδομένα που αλλάζουν. Έτσι το περιβάλλον παραμένει ενημερωμένο χωρίς να χρειάζεται ξεχωριστό εφαρμογή υπολογιστή.
- **Συνημμένα, Προεπισκοπήσεις & Μεγάλα Αρχεία:** Τα αρχεία διαχειρίζονται ανάλογα με το σημείο χρήσης τους. Τα προσωπικά μηνύματα, οι ομάδες, οι συζητήσεις και τα stories υποστηρίζουν τα αντίστοιχα συνημμένα αρχεία, εικόνες, φωνητικό ή άλλο πολυμεσικό υλικό, τα προφίλ υποστηρίζουν εικόνες προφίλ και το vault προσθέτει προεπισκοπήσεις, metadata, οργάνωση, κοινή χρήση και τμηματική μεταφορά για μεγαλύτερα uploads ώστε να μην εξαρτώνται από ένα μόνο εύθραυστο αίτημα.
- **Τοπική Προστασία Δεδομένων & Μόνιμη Αποθήκευση:** Τα αρχεία λογαριασμών, ρυθμίσεις, messages, κρυπτογραφημένα πεδία κειμένου, κλειδιά, αρχεία καταγραφής και δεδομένα χώρου εργασίας διατηρούνται στους δικούς του τοπικούς φακέλους του ButSystem. Το script προτιμά το κοινόχρηστο φάκελο Homework του κινητού όταν είναι διαθέσιμο ώστε σημαντικό κατάσταση της εφαρμογής να μπορεί να επιβιώσει από επανεγκατάσταση του Termux, ενώ το ευαίσθητο κείμενο και το Profiler content χρησιμοποιούν το ενσωματωμένο επίπεδο κρυπτογράφησης.
- **Αναζήτηση, Εξαγωγή & Διαχείριση Εγγραφών:** Αρκετές περιοχές είναι σχεδιασμένες για αναζήτηση, φιλτράρισμα και μετακίνηση πληροφοριών, όχι μόνο για προβολή. Οι χρήστες μπορούν να αναζητούν συνομιλίες, καταχωρήσεις συζητήσεων, αρχεία του vault, αναφορές και εγγραφές Profiler, να φιλτράρουν και να ταξινομούν το vault, να ανοίγουν αναλυτικές προβολές, να εισάγουν, να εξάγουν ή να συνδυάζουν εγγραφές Profiler και να κατεβάζουν συνημμένα όταν χρειάζονται τοπικό αντίγραφο.
- **Παύση Απορρήτου, Αρχεία Καταγραφής & Έλεγχοι Ανάκτησης:** Το σύστημα περιλαμβάνει λειτουργικές δικλείδες ασφαλείας για στιγμές όπου η πρόσβαση πρέπει να σταματήσει ή να ελεγχθεί. Τα ενέργειες παύσης και επαναφοράς απορρήτου μπορούν να προστατεύσουν προσωρινά το χώρος εργασίας, τα συμβάντα ασφαλείας γράφονται σε τοπικά αρχεία καταγραφής, οι διαχειριστές μπορούν να επιθεωρούν αρχεία καταγραφής και τα εργαλεία ανάκτησης καλύπτουν ξεχασμένους κωδικούς, εγκεκριμένες συσκευές, υποχρεωτική αποσύνδεση, διαγραφή λογαριασμού και διαδικασίες πλήρους επαναφοράς.

### Ξέχασες Τον Κωδικό; Ξεκίνα Το ButSystem Από Την Αρχή

Χρησιμοποίησέ το μόνο όταν η ανάκτηση είναι αδύνατη και αποδέχεσαι ότι θα χαθούν όλοι οι παλιοί λογαριασμοί, κωδικοί, ρυθμίσεις, μηνύματα, αρχεία θησαυροφυλακίου, κλειδιά και αρχεία καταγραφής του ButSystem. Σταμάτησε πρώτα το ButSystem, τρέξε την εντολή στο Termux και μετά άνοιξε ξανά το ButSystem.py ώστε να δημιουργήσει ένα εντελώς νέο χώρο εργασίας.

**Προειδοποίηση:** αυτή η εντολή διαγράφει μόνιμα τους φακέλους αποθηκευμένων δεδομένων του ButSystem. Δεν διαγράφει το ίδιο το script ButSystem.py.

**Τοποθεσία Αποθήκευσης:** `Κύρια persistent data: /storage/emulated/0/Homework/ButSystem/ (διαθέσιμα επίσης ως ~/storage/shared/Homework/ButSystem/) | Fallback: ~/Homework/ButSystem/ | Legacy data που μεταφέρονται από: ~/ButSystem/ | Face Detector captures: Downloads/ButSystem/Face Detector/ | Tor runtime data: ~/.ButSystem_tor/`

Να χρησιμοποιείται μόνο σε συστήματα που σου ανήκουν ή για τα οποία έχεις ρητή άδεια.

</details>

<a id="greek-contact"></a>

<details>
<summary><strong>Επικοινωνία και Συντελεστές</strong></summary>


### Επικοινωνία

Επικοινωνήστε με την ομάδα μας και γνωρίστε τα ταλαντούχα άτομα πίσω από το DedSec Project.

* **Κύριο Website:** [https://ded-sec.space](https://ded-sec.space)
* **Κύριο Repository του DedSec Project:** [https://github.com/dedsec1121fk/DedSec-Project](https://github.com/dedsec1121fk/DedSec-Project)
* **Εφεδρικό Website:** [https://ded-sec.online](https://ded-sec.online)
* **Εφεδρικό Repository του DedSec Project:** [https://github.com/sal-scar/DedSec](https://github.com/sal-scar/DedSec)
* **WhatsApp:** [+37257263676](https://wa.me/37257263676)
* **Προφίλ Telegram:** [@dedsecproject](https://t.me/dedsecproject)
* **Discord Server:** [https://discord.gg/fcAuYS4JEv](https://discord.gg/fcAuYS4JEv)
* **Κανάλι Telegram:** [https://t.me/dedsec_project_channel](https://t.me/dedsec_project_channel)
* **Προφίλ X:** [https://x.com/DedSecProject](https://x.com/DedSecProject)

### Συντελεστές

* **Creator:** dedsec1121fk
* **Art Artists:** Christina Chatzidimitriou, 3A
* **Legal Documents:** Lampros Spyrou
* **Discord Server Maintenance:** Talha
* **Past Help:** Sal Scar, gr3ysec, lamprouil, UKI_hunter

</details>

<a id="greek-disclaimer"></a>

<details>
<summary><strong>Αποποίηση Ευθύνης και Όροι Χρήσης</strong></summary>


> **ΠΑΡΑΚΑΛΩ ΔΙΑΒΑΣΕ ΠΡΟΣΕΚΤΙΚΑ ΠΡΙΝ ΣΥΝΕΧΙΣΕΙΣ.**

Αυτό το project, μαζί με όλα τα σχετικά εργαλεία, scripts και έγγραφα, παρέχεται αυστηρά για **εκπαιδευτικούς, ερευνητικούς και ethical security testing σκοπούς**. Προορίζεται να χρησιμοποιείται μόνο σε ελεγχόμενα και εξουσιοδοτημένα περιβάλλοντα από χρήστες που έχουν λάβει ρητή άδεια από τους ιδιοκτήτες των συστημάτων που δοκιμάζουν.

1. **Ανάληψη Κινδύνου και Ευθύνης:** Είσαι αποκλειστικά υπεύθυνος για τις πράξεις σου και για οποιεσδήποτε συνέπειες μπορεί να προκύψουν από τη χρήση ή την κακή χρήση αυτού του λογισμικού.
2. **Απαγορευμένες Δραστηριότητες:** Οποιαδήποτε μη εξουσιοδοτημένη ή κακόβουλη δραστηριότητα απαγορεύεται αυστηρά.
3. **Καμία Εγγύηση:** Το λογισμικό παρέχεται **ΩΣ ΕΧΕΙ** χωρίς εγγυήσεις.
4. **Περιορισμός Ευθύνης:** Οι δημιουργοί, οι contributors και οι διανομείς δεν φέρουν ευθύνη για απαιτήσεις, ζημιές ή απώλειες που προκύπτουν από το λογισμικό ή τη χρήση του.

</details>
