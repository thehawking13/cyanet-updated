# Cyanet club website (cyanet.org)

Plain HTML, CSS and a little JavaScript. No frameworks, no build step needed to deploy.

## Deploy
Upload the **`site`** folder (its contents, with `index.html` at the top) to Cloudflare Pages, or any static host.
Pages: Home, About (vision), Activities, Events, Founders, Join, Contact, 404.

## Edit text
Page text lives in `tools/build_cyanet.py`. Edit it, then run `python3 tools/build_cyanet.py` to rewrite the HTML in `site/`.
You can also edit the HTML files in `site/` directly. Styles: `site/css/style.css`. Behaviour: `site/js/site.js`.

## What works without a server
- Dark/light switch (remembers the choice, otherwise follows the device).
- Mobile menu, "Add to calendar" (.ics download) and the contact form.
- The contact form checks the fields, then opens the visitor's email app addressed to cyanet.official@gmail.com. It does not store messages anywhere.

## Links to update in one place
Discord, Instagram, email and the Cluminati URL are set at the top of `tools/build_cyanet.py`.

## Not on this site
The Cluminati competition features (hunt login, registration, rules) belong to the separate Cluminati website. This site only links to it.
`archive/` holds the earlier version for reference.
