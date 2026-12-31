# Aditya Sinha — Resume Website

My personal portfolio site with a short introduction, selected AI/ML projects, skills, education, certifications, and links to my GitHub and LinkedIn. It is a small static site with no blog or backend.

## Run locally

```sh
npm run dev
```

Then open `http://127.0.0.1:5173`.

## Main files

- `index.html` — page content and sections
- `theme-init.js` — applies the saved theme before the page loads
- `styles.css` — layout, colors, responsive styles, and animations
- `app.js` — theme switcher, navigation, dialogs, and small interactions
- `Aditya-Sinha_Resume.pdf` — downloadable resume
- `vercel.json` — security headers for deployment

The photo, project links, and a few credentials are left as placeholders until I add the final details.

## Deploy

Import the repository into Vercel, choose **Other**, leave the build command empty, and use `.` as the output directory.
