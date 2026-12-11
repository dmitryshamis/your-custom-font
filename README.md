# Your custom font

Turn your own handwriting into a real font you can install on your computer and use in Word, Pages, Keynote, Canva, Figma and on the web.

You draw every letter on a printed template, scan it, and Claude Code does the rest. It traces your drawings exactly as you drew them: no smoothing, no tidying up. You get letters with several versions each, so double letters like the "ff" in "coffee" never look copy-pasted, and joins like "th" swap in automatically as you type.

Find this and other tools at [thebriefcreative.io](https://thebriefcreative.io).

**What you need**

- [Claude Code](https://claude.com/claude-code) (the Code tab in the Claude desktop app, or the terminal version), on a paid Claude plan.
- A printer, a dark felt-tip pen or marker, and a scanner (a flatbed is best; most printers' scan apps can make a PDF).
- An internet connection during setup.
- A Mac. It should also work on Windows and Linux, but it has only been tested on a Mac so far.

**How long it takes:** drawing the template is the long part. After that, Claude does the building, but expect to answer a few questions, check a proof page and redraw a letter or two. Almost everyone does a round of fixes, and that's normal.

---

## 1. Get this folder

Click the green **Code** button at the top of this page and choose **Download ZIP**. Unzip it somewhere easy to find, like your Documents folder. (If you use git, you can clone it instead.)

## 2. Print the template

Open **drawing-template.pdf** and print it:

- **Actual size** (100%). Turn off "fit to page" or "scale to fit".
- **US Letter** paper.
- Every page you filled in, single-sided. Skipped a page? Leave it out.

Page 1 has the instructions. The short version:

- Use a **dark felt-tip or marker**, not a pencil or a light ballpoint.
- **Write at your normal size.** Sit each letter on the solid baseline, as you would on lined paper. Going above or below the lines is fine if that's how you write.
- **Fill every box with a fresh version.** Don't copy the one next to it: the variety is what makes it look handwritten.
- Leave a box **blank** if you don't want that character. To throw a box away, **cross it out**.
- The joins and doubles on the last pages are optional.

## 3. Scan it

- Scan **all pages, in order, into one PDF**.
- Use **600 dpi**, black and white or greyscale.
- Keep the four black squares in the corners of each page in the scan. Claude uses them to straighten the pages.
- Save the PDF **into this folder**, next to this README. Any name is fine, like `my-template-scan.pdf`.

## 4. Open the folder in Claude Code

- **Desktop app:** open the **Code** tab, start a new session, and choose this folder as the project folder.
- **Terminal:** go into the folder (`cd` to it) and run `claude`.

Claude reads the instructions in `CLAUDE.md` automatically. You don't need to paste a prompt.

## 5. Say "make my handwriting font"

Type **make my handwriting font** and press Enter. Claude will:

1. **Set up the tools** (see below). It tells you what it's installing and why before it does anything.
2. **Check you're ready.** A quick check makes sure the tools work and your scan is usable: one PDF, every page number readable, 600 dpi, and all four black corner squares visible on each page. If anything needs fixing, Claude tells you what and walks you through it.
3. **Ask you three questions:** what to call the font, what you'll use it for, and anything you always write a certain way.
4. **Read your scan** and show you what it found: how many versions of each letter, and anything it couldn't read.
5. **Build a draft and open a proof page.** You can type in your font, and click any letter to flag a problem.
6. **Wait for you to say "approved"** before it makes the final files.

If a letter needs fixing, Claude tells you which ones. Redraw them on a fresh printout of that page, scan just that page, and drop it into the chat.

### Before setup: switch to ask-first mode

The first step installs **uv**, a small free tool, using its official installer from the internet. Claude Code's **auto mode blocks this**, even though it's safe, because it runs a program downloaded from the web. So before you start, switch to **ask-first mode** (in the desktop app, use the mode picker next to the message box) and click **Allow** when Claude asks to install uv. You can switch back to your usual mode after setup.

This folder deliberately doesn't come with settings that pre-approve anything: you approve each install yourself.

## Permissions setup asks for

Setup asks for three kinds of permission. None of them needs your password, and none changes anything system-wide.

| Permission | What it does | Where it goes |
|---|---|---|
| **Download and run uv's official installer** | Installs **uv**, a small free tool that downloads Python and the other tools for you. This is the only step that runs a program from the internet, so Claude Code asks you to click **Allow**. Auto mode blocks it, so use ask-first mode for this step. If uv is already installed, this step is skipped. | `~/.local/bin/uv` and `uvx` (in your user folder; on Windows, `.local\bin` inside your user folder) |
| **Download Python and the font tools** | uv downloads its own copy of Python 3.12 and six free tools, at the exact versions listed in `pyproject.toml`: fontTools (builds the font), potracer (traces your drawings), pypdfium2 (reads the PDF), and Pillow, numpy and OpenCV (crop and measure the scan). | Python: `~/.local/share/uv`. Tools: a hidden `.venv` folder inside this folder. uv's download cache: `~/.cache/uv`. About 320 MB in all. |
| **Run scripts and write files in this folder** | Runs the scripts that read your scan and build the font, and saves everything they make here. | This folder only |

Setup also needs an internet connection, to reach uv's website, GitHub and the Python package index (pypi.org).

**What it doesn't touch:** your shell settings (uv is told not to edit them), Homebrew, any Python you already have, and anything outside the places listed above.

**To remove it all later**, delete these: `~/.local/bin/uv`, `~/.local/bin/uvx`, `~/.local/share/uv`, `~/.cache/uv`, and the `.venv` folder in here. On Windows: `.local\bin\uv.exe` and `uvx.exe` in your user folder, `%APPDATA%\uv`, `%LOCALAPPDATA%\uv`, and the `.venv` folder. Your font keeps working after that, because an installed font doesn't need any of these tools.

**Good to know:** because your shell settings are left alone, typing `uv` in Terminal won't work on its own. Use `~/.local/bin/uv` instead. Claude already does this.

## 6. Install your font

When you approve the proof, Claude saves two files in this folder (named after your font, for example `MyFont-v0.1.otf`), plus a short `FONT-README.md` about your font:

| File | What it's for |
|---|---|
| **YourFont-v0.1.otf** | The font to install on your computer. Upload this one to Canva and Figma too. |
| **YourFont-v0.1.woff2** | The web version, for a website. You don't need it on your computer. |

**Mac:** double-click the **.otf** file, then click **Install Font** in Font Book. Quit your app and open it again so the font shows up.

**Windows:** right-click the **.otf** file and choose **Install** (or **Install for all users**). Then quit your app and open it again.

**Canva:** go to **Brand > Brand Kit > Fonts > Upload a font**, then choose the .otf file. You need Canva Pro for this.

**Figma:** in the Figma desktop app, the font works once it's installed on your computer. In the browser, install the Figma font helper first.

## Turn on the handwriting features

Your font has two features that make it look less like a font:

- **Contextual alternates:** you drew most letters several times. When the same letter appears twice in a row (as in "coffee"), the font uses a different drawing each time.
- **Ligatures:** your joins, like "th" and "Th", replace the two separate letters automatically.

Most apps turn both on by default. Where they don't:

- **Word:** select the text, open **Format > Font > Advanced**, set **Ligatures** to **Standard and Contextual**, and tick **Use Contextual Alternates**.
- **Pages and Keynote:** open **Format > Font > Advanced Options** (the gear) and set **Ligatures** to **Use Default**.
- **Canva:** select the text, open **Advanced settings** and switch on **Ligatures**. That turns on both the joins and the rotating letter versions. Kerning (the spacing between letter pairs) is already on. Canva remembers Ligatures for the rest of that design, but every new design starts with it off, so build it into the templates you reuse.
- **Canva lists:** Canva's list buttons draw their bullets in Canva's own font, so your bullet won't show there. Turn the list style off and type your bullet at the start of each line instead (Option+8 on a Mac, Alt+0149 on Windows). Wrapped lines won't indent, so keep each item to one line or give it its own text box.
- **Figma:** both are on by default. Check under **Type details > Details**.
- **Websites:** both are on by default in browsers.

Some apps don't support these features at all, so test any app you plan to use.

## Updating to a new version

When you redraw letters, Claude swaps in only those characters, shows you the proof again, and bumps the version (0.1, 0.2...). Keep the font name the same every time: only the version number in the file name changes.

1. **Remove the old version first.**
   - **Mac:** open **Font Book**, find your font, select it and press Delete.
   - **Windows:** open **Settings > Personalization > Fonts**, click your font, then **Uninstall**.
2. **Install the new file** the same way as above.
3. **Quit and reopen** every app that uses the font. Apps hold on to the old version until they restart.
4. **Website:** replace the old .woff2 file with the new one and change its file name in your website's code (the CSS), so browsers load the new file instead of an old saved copy.
5. **Canva and Figma:** upload the new .otf again.

## Set your rules

Before you use the font everywhere, ask Claude to help you write down where it goes and where it doesn't. For example: notes, asides and sign-offs only, one or two lines at a time, never smaller than 20px, never for body copy. The rules are part of the system, just like the font.

## Your handwriting stays yours

Everything runs on your computer. If you put this folder in git, `.gitignore` keeps your scan, your fonts, the proof and the working folders out of it, so you don't push your handwriting anywhere by accident.

## What's in this folder

| File | What it is |
|---|---|
| `drawing-template.pdf` | The blank template to print. |
| `CLAUDE.md` | The instructions Claude Code follows. You don't need to open it. |
| `pyproject.toml`, `uv.lock` | The exact tool versions setup installs. |
| `setup-check/check_tools.py` | The readiness check Claude runs first: it tests the tools and your scan (page count, page order, 600 dpi, corner squares) and says PASS or FIX for each. |
| `LICENSE` | MIT: free to use, change and share. Your font and your handwriting are yours. |
| `build_sheet.py`, `drawing-template.html` | How the template is made, if you want to change it: `build_sheet.py` writes the HTML, then print it to PDF from Chrome at Letter size with no margins. |
