# Turn a filled-in handwriting template into a font

The person using this folder wants to turn their handwriting into a font they can install and use. Assume they're not technical. When they say something like "make my handwriting font", follow the steps below.

## How to talk to them

- Use plain language. Explain anything technical in one simple sentence.
- Tell them what you're about to do before you do it.
- If something fails, explain it in plain words and suggest the simplest fix.

## 1. Find the scan

They should have put a PDF scan of their filled-in template in this folder: 600 dpi, one PDF page per template page. `drawing-template.pdf` is the blank template, not their scan. If there's no other PDF here, or there's more than one, ask which file to use (they can also drag it into the chat). Work from the PDF's pages directly. Save everything you make in this folder.

## 2. Set up

- Don't use Homebrew. Don't install anything system-wide or anything that needs their password. Don't upgrade, remove or clean up anything else they already have.
- Use **uv** only. It's a small, free tool that installs into their user folder and brings its own copy of Python, so it works even if they've never installed Python or developer tools.
- Before you install anything, tell them in a short list what you're installing and why, in plain words:
  - uv: downloads Python and the tools below.
  - fontTools: builds the font.
  - potracer: traces their drawings into outlines.
  - pypdfium2: reads the PDF.
  - Pillow, numpy and OpenCV: crop and measure the scan.
- If uv isn't installed yet (`~/.local/bin/uv` on Mac and Linux, `%USERPROFILE%\.local\bin\uv.exe` on Windows), install it with its official installer:
  - Mac and Linux: `curl -LsSf https://astral.sh/uv/install.sh | env UV_NO_MODIFY_PATH=1 sh`
  - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "$env:UV_NO_MODIFY_PATH=1; irm https://astral.sh/uv/install.ps1 | iex"`
  Claude Code's auto mode blocks this step, because it runs a program from the internet. Before running it, tell them to switch to ask-first mode (the mode picker next to the message box) and click **Allow** when asked. Never change their permission settings for them, and never add a settings file that pre-approves commands.
- `UV_NO_MODIFY_PATH=1` leaves their shell settings alone, so plain `uv` won't work. Always call it by its full path: `~/.local/bin/uv` on Mac and Linux, `$env:USERPROFILE\.local\bin\uv.exe` on Windows. The commands below use the Mac path; swap in the Windows one there.
- Install everything with `~/.local/bin/uv sync`. It installs the exact versions pinned in `pyproject.toml` and `uv.lock` into a hidden `.venv` folder here. Don't add or change packages unless something won't work without it. If you do, tell them first.
- Run every script with `~/.local/bin/uv run`.

## 3. Check they're ready

Run the readiness check before any font work: `~/.local/bin/uv run setup-check/check_tools.py "<their scan>.pdf"` (leave the path out if their scan is the only other PDF here). It prints PASS or FIX for each item and ends with `READY` or `NOT READY`. It checks:

- uv is installed, and every tool in `uv.lock` is installed at the right version and loads
- the scan is one PDF that opens
- it has no more pages than `drawing-template.pdf` (skipping pages is fine)
- it was scanned at about 600 dpi
- all four black corner squares are on every page
- it can read the page number on every page, and no template page appears twice. It reports which template pages are there and which were skipped. Order doesn't matter: use the page numbers to know which page is which.
- the tools work on the scan: reading a page, tracing a mark and building a test font with cubic outlines

Tell them what passed, in a sentence. For each FIX, explain it in plain words and walk them through it, one item at a time. Usually that means rescanning or re-saving the PDF. If they skipped pages, that's fine: tell them which ones, so they know those characters won't be in the font. If there are more pages than the template, or the pages don't match it, they may have filled in an older copy: tell them to print `drawing-template.pdf` from this folder and fill that in. Run the check again after each fix. Don't start on the font until it says `READY`.

## 4. Ask three questions, and wait for the answers

1. What should the font be called? (It's the name they'll see in their font menus.)
2. What will they use it for? (For example, notes and sign-offs on social posts, or slide annotations.)
3. Is there anything they always write a certain way? (For example, "I start lists with a dash" or "I never use curly quotes".)

## The rule that matters most

The font has to look like their handwriting. Never redraw, smooth, thicken, thin, straighten or even out their strokes. You may only crop, scale uniformly and position each drawing. If something looks off, tell them and they'll draw it again. Don't fix it yourself.

## How the template is laid out (read this before you look at the scans)

- Every page has a solid black square in each corner. Use the four squares to straighten and line up each page before you do anything else. The scan may be slightly rotated or not exactly to scale. Never stretch their ink to fit.
- Page 1 is instructions. Skip it. Every other page has a section name at the top ("1 · Capitals", "4 · Punctuation"...), sometimes followed by "continued", and a page number at the bottom right ("4 / 17"). A new section can start partway down a page.
- The sections, in order: 1 Capitals (A–Z, 5 boxes each), 2 Lowercase (a–z, 6 each), 3 Numbers (0–9, 5 each), 4 Punctuation, 5 Symbols, 6 Accents and international (3 each), 7 Joins (3 each, one pair per row) and Doubles (2 each, optional).
- Each row is one character: a printed label on the left, then a row of boxes. In sections 4 to 6 and the Doubles there are two characters per row, side by side, each with its own label and boxes.
- Every label has a small grey code printed under it. That code is the source of truth for which character the row is: "U+0041" is the Unicode character A, and a join like "t_h" is the pair t + h. Some labels also have a short name ("apostrophe + closing quote", "acute, for é"). If the big label and the code ever seem to disagree, trust the code.
- Every box has the same four printed guide lines, measured from the top of the box: capital height at 12% (dashed), small-letter height at 32% (dashed), baseline at 56% (solid, darker) and tail line at 86% (dotted). The guide lines and box borders are printed in light grey, and the labels sit outside the boxes. Their drawings are in dark marker. Remove the printed lines and borders before tracing, and don't let them cut into or erase ink where they cross it.
- Writing is allowed to go above or below the lines, and sometimes past the edge of a box. Keep every stroke that belongs to the drawing, even the parts outside the box.
- The boxes, left to right, are different versions of the same character. The first filled box is the default. Blank boxes are on purpose: skip them. Skip any box that's crossed out.
- A few rows to know: the apostrophe row (U+2019) is also the closing single quote. The bullet row is •. Accent marks in section 6 are drawn on their own, at the height they'd sit over a letter. Joins and doubles become ligatures named like t_h.

## Check in before you build

Once you've read the scans, show them what you found, in a short list: how many versions of each character you found, anything you couldn't read or weren't sure about, and any boxes you skipped. Wait for them to confirm.

## How to build it

Put your scripts in `scripts/`, your intermediate files in `work/` and the draft font in `draft/`. Keep all three: later updates have to match this version exactly.

1. **Cut out and match.** Cut out each drawing and match it to its character using the code under the label. Use each box's baseline to place the drawing, so everything sits on one shared baseline. Use the same scale on every page, so capitals, small letters and tails keep the sizes they were drawn at.
2. **Trace, don't redraw.** Turn each drawing into a clean black-and-white image, then trace it into vector outlines with potracer. Keep the corner and smoothing settings low, so the wobble survives.
3. **Use cubic (CFF) outlines.** Build an OpenType font with CFF outlines (`FontBuilder(isTTF=False)` with `T2CharStringPen`, as `setup-check/check_tools.py` does). potracer's curves are cubic, so this keeps them exactly as traced. Don't build a TrueType (glyf) font: it has to convert every curve to quadratics, which changes the shapes, and in testing it failed outright.
4. **Keep every version.** Make the first one the default and keep the rest as alternates (a.alt1, a.alt2, and so on). Add an OpenType contextual-alternates (calt) feature that rotates through them as they type, so two of the same letter in a row never match ("letter", "coffee", "book").
5. **Joins.** Add the pairs from section 7 as ligatures in the liga feature, so they swap in automatically when the pair is typed. Only use a double (ll, ss) if it really differs from two single letters.
6. **Accents.** Build the accented letters (é è ü ê ñ ç å š and their capitals) from their own letters plus their own accent marks. Don't draw accents for them.
7. **Spacing.** Set each character's side spacing from its own drawing, with a small even gap. Only add kerning for pairs that clearly collide or float apart in the proof, and list every pair you add so they can check it.
8. **Name every character's glyph by its standard name.** Some apps, Canva among them, ignore the font's character map and rebuild it from glyph names, so a character whose glyph has the wrong name falls back to the app's default font. Give each character's default glyph its standard name (`bullet`, `minus`, `asterisk`, or `uniXXXX` for anything without one). Never point two characters at one shared glyph, and never leave the default as a suffixed copy like `bullet.1`: if two characters should look the same, give each its own named copy of the same outline. Alternates keep their suffixes (`a.alt1`).
9. **Cover the look-alikes.** Text pasted from elsewhere often uses look-alike characters, so map the drawings they already made onto them, each as its own named copy (step 8): their bullet onto ● ∙ ◦ (U+25CF, U+2219, U+25E6) as well as •; their hyphen onto − (minus, U+2212) and ‐ (U+2010); their asterisk onto ∗ (U+2217); their > onto › (U+203A). Only reuse drawings they made: don't add characters they didn't draw. Before the proof, check that each of these characters and every drawn character maps to a glyph with its own standard name.
10. **Make a test version.** Build a draft of the font, for the proof only. Don't make the final files yet.
11. **Proof it and get their approval.** Make a one-page HTML proof that uses the draft font and shows:
   - a text box at the top where they can type anything and see it in their font as they type, at a size they can adjust (20px to 80px)
   - every character at a large size
   - real text at 20px and 40px: their name, "Thank you", "Today", a date, a price, and a short sentence with double letters
   - every join and every alternate, labelled
   - a way to flag problems: click any character, alternate or join to mark it, with a short note field ("too tall", "stray mark", "wrong character", "don't use this version"), and a "Copy my notes" button that copies all their flags as a list they can paste back to you.

   Open it for them, then list anything that looks wrong, such as a letter much taller than its neighbours, a stray mark from the scan or a bad crop. Don't fix their drawings. Tell them which characters to draw again.

   Then stop and wait. Don't make the final font files until they say "approved". When they paste notes back:
   - "don't use this version" means drop that alternate.
   - "wrong character" means you matched it wrong: fix the match.
   - You can fix spacing notes ("too close", "big gap after T") by adjusting spacing, never by changing the drawing.
   - Anything about the shape of a letter means they need to redraw it. Tell them which ones. They'll redraw them on a fresh printout of that page and send you a scan of just that page.

   Then update the draft and the proof and ask them again.
12. **Build the final files.** Once they approve, export an .otf (CFF outlines) to install on their computer and a .woff2 for the web. Use the name they gave you everywhere the font stores its name, so it shows up correctly in font menus. Start at version 0.1 and put the version in the file names (for example MyFont-v0.1.otf).

## Write them a README for their font

Write a one-page `FONT-README.md` in this folder, in plain language. (Leave `README.md` alone: it's the guide for the whole project.) Cover:

- how to install the font on Mac and Windows, and how to add it to Canva and Figma
- the files you made and what each one is for
- which characters are missing
- which features to switch on (contextual alternates and ligatures) in apps that don't turn them on by default
- that many apps hide these features behind a setting. In Canva, select the text, open Advanced settings and switch on Ligatures. That turns on both the joins and the rotating letter versions. Kerning is already on by default. Canva remembers Ligatures for the rest of that design, but every new design starts with it off, so build it into the templates they reuse. Some apps don't support these features at all, so test any app they plan to use.
- that Canva's list buttons (bulleted and other list styles) draw their markers in Canva's own font, so their bullet can't appear there. To use their bullet in Canva, turn the list style off and type the bullet at the start of each line (Option+8 on a Mac, Alt+0149 on Windows); wrapped lines won't indent, so keep items to one line or one text box each. Typed or pasted symbols elsewhere use their drawings.
- how to update it after a change: remove the old version first (Font Book on Mac, Settings > Fonts on Windows), install the new file, then quit and reopen any app that uses it, since apps hold on to the old font until they restart. For the web, replace the .woff2 and change its file name so browsers don't keep showing the cached copy. For Canva, Figma or similar tools, upload the new file again. Keep the font name the same so existing documents pick up the new version.
- the permissions setup needed and where everything went (see "Permissions setup asks for" in `README.md`), and how to remove the tools later

## Later updates

When they send new drawings (a new scan of just the pages they redid is fine), run the readiness check on it too. A partial scan passes: the check reads each page number and lists which template pages it has. Swap in only those characters and keep everything else exactly the same. Show them the proof again for approval, then bump the version number (0.1, 0.2...).

## Once it's done, suggest rules

Offer to help them write down where the font goes and where it doesn't: for example, notes, asides and sign-offs only, one or two lines at a time, never smaller than 20px, never for body copy. The rules are part of the system, just like the font.

## Privacy

Their scan and their font are personal. `.gitignore` keeps scans, fonts, proofs and work folders out of git. Don't change that, and don't commit or upload their files anywhere unless they ask.
