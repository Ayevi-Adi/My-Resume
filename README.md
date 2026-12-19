# Aditya Sinha — personal portfolio

A responsive, dependency-free portfolio inspired by the compact layout and floating navigation of https://himanshushekhar.dev/. No blog page.

## Run locally

Requires Node.js 18 or later. No package installation needed.

```sh
npm run dev
```

Open http://localhost:5173. Run `npm run check` for JavaScript syntax checks and `npm run build` to create a deployable `dist/` folder. Upload the contents of `dist/` to any static host. Paths are relative, so GitHub Pages subdirectories work too.

## Personalize

- Content and links: `index.html`.
- Colors, layout, animations: `styles.css`.
- Project detail text and interactions: `app.js`.
- Resume: replace `Aditya-Sinha_Resume.pdf` with a new file of the same name.
- Profile photo: replace the `.portrait` initials and placeholder label with an image and descriptive alt text.
- Project visuals are original CSS illustrations, not screenshots. Replace them with actual screenshots when available.
- Replace the project source placeholders with verified repository links. The resume's two source links were dummy addresses and deliberately were not used.
- The Infosys credential needs an individual verification link. The resume only supplied the general verification portal.
- No experience, achievements, project metrics, or GitHub activity have been invented.

Includes native project dialogs, keyboard focus management, theme persistence, reduced-motion support, scroll reveals, responsive navigation, email copy with a fallback, and downloadable resume. Google Fonts are optional; local system fonts are used if offline. No analytics or tracking.

See `QA.md` for completed checks and the browser validation limitations. Run `python validate.py` after building for offline structural checks.

## Deploy on Vercel

Import this GitHub repository in Vercel, keep the framework preset as **Other**, leave the build command empty, and set the output directory to `.`. Vercel will serve `index.html` as a static site. Do not use `server.mjs` as a Vercel server; it is only for local preview. The included `vercel.json` adds browser security headers.

This project has no backend, database, API routes, authentication, or server-side processing. The contact button opens the visitor's email client, and the email-copy button uses the browser clipboard. If you later add forms, authentication, private data, or APIs, add a separate backend and validate/rate-limit every request there.
