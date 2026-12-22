# Save Point

[Open the guide](https://edmilsonrobson.github.io/ff7-companion/) · Unofficial companion to the original Final Fantasy VII on PS4. This fan project is independent of Square Enix.

## Use on a phone

Open the link in your browser, then use Add to Home Screen to keep the guide handy. Open it once while connected and check the menu for “Ready offline”. The offline copy includes screenshots. External sources need internet access. Reopen online to pick up updates.

Open the menu and choose **Progress backup → Export progress** to download a JSON file. To move from a local address, restart the Mac launcher with the updated files and export from the same browser and address you played on. In the hosted guide (or installed app), choose **Progress backup → Import progress** and review the totals before restoring. Your progress stays in that browser. Keep a backup before clearing site data or changing devices.

## Local use

Open index.html directly in a browser. Fonts, landscape, scripts and data are embedded. External sources need a connection. Use the trophy icon for the 32 PS4 trophies, the menu for deadlines, and the book on any checkpoint for its sources. Tap the area title on phones to navigate.

For a phone on the same trusted Wi-Fi, double-click Open on phone.command on the Mac and type the printed address in your phone browser. This needs macOS Python 3. The command serves only the guide. Leave it running for reloads and stop with Control-C. Anyone on that network with the address can read the guide. This local launcher is independent of GitHub Pages.

Progress is kept in browser local storage for the current address. Use the same browser and address each time. A different IP, port, device, file URL or private session may have a separate checklist. Clearing site data removes saved progress.

Tips appear beside relevant checkpoints. Tap Tips to read just these notes, then tap again to return to your previous filter. Choose Checkpoints only to remove tips from the list. Tips have sources and searchable text but no checkmarks. Search excludes hidden spoiler text.

## Publishing

GitHub Pages serves the root of the main branch. Run `python3 build.py` after editing the guide, commit the source and regenerated `index.html`, then push to main. The manifest, icons and service worker live beside the page. Keep all progress backups out of the repository.

## Editing

Run python3 build.py beside the source files to regenerate index.html. Edit guide.txt to change checkpoints. Each row contains type, trigger, heading, main advice, source keys, spoiler, expandable label and additional steps separated by pipes. Use ~ between steps. Keep the group and row positions stable for existing saves, screenshot references, and trophy jumps. Types B, D and P are shown in Platinum only. M is limited loot and R is optional. The two font licenses are also embedded in the HTML.

Edit tips.txt for the optional notes. Each line contains position, trigger, heading, advice, source keys and optional spoiler text separated by pipes. Position is the zero-based area number, a dot, then the number of checkpoints preceding the tip. For example, 4.10 places a note after the tenth checkpoint in the fifth area. Use a unique position for each tip.

## Area screenshots

Each area has three in-game screenshots from [Jegged’s original FFVII guide](https://jegged.com/Games/Final-Fantasy-VII/Walkthrough/). Game imagery © Square Enix. Tap a thumbnail for the full frame, source credit, and a shortcut to its checkpoint. Use the arrows or swipe to browse. Spoiler covers must be opened explicitly. Filters hide pictures for excluded checkpoints.

The original files are in screenshots/. The manifest screenshots.json tracks source pages, original image URLs and one-based checkpoint numbers in each area. The build embeds them so no remote image requests are needed.
