# softcue.app — static site

Plain HTML/CSS. No build step.

Files:
- index.html     landing page
- support.html   App Store "Support URL"
- privacy.html   App Store "Privacy Policy URL"
- terms.html     terms of use
- styles.css, icon-64.png, icon-180.png (made from the app icon)
- es/, pt/, fr/, de/, it/   the home, terms, privacy and support pages in each language.
  English is at the root. The app opens softcue.app/<language>/<page>.html.
  A change to an English page must be made in all five translations too.
  Each translated page says the English version prevails.

Deploy to Porkbun Static Hosting: upload every file in this folder to the
web root via the Porkbun file browser or FTP. Or connect this folder as a
GitHub repo and use Porkbun's "GitHub Connect" for automatic deploys.

Before going live:
1. Create the email forward support@softcue.app in Porkbun (free), or change
   every "support@softcue.app" in the HTML to joan.mtez@softcue.app.
2. Read privacy.html and terms.html once. They describe the app as specced
   (local scripts, Sign in with Apple, Supabase backend, Anthropic rewrites).
   If the final build differs, change the text.
