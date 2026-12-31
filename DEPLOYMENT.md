# Vercel publishing checklist

## Before publishing

- [x] Website builds with `npm run build`.
- [x] JavaScript syntax passes with `npm run check`.
- [x] Structural checks pass with `python validate.py`.
- [x] No package dependencies or exposed API keys are present.
- [x] Uploaded reference attachments are ignored by Git.
- [x] CSP, frame protection, MIME sniffing protection, referrer policy, and permissions policy are configured in `vercel.json`.
- [x] The site is static and has no backend, database, login, or server secrets.
- [ ] Replace remaining photo, project-link, and credential placeholders.
- [ ] Confirm the resume contains only information you want public.

## Vercel setup

- [ ] Open Vercel and choose **Add New → Project**.
- [ ] Import `Ayevi-Adi/My-Resume` from GitHub.
- [ ] Choose **Other** as the framework preset.
- [ ] Leave the build command empty.
- [ ] Set the output directory to `.`.
- [ ] Keep the root directory at the repository root.
- [ ] Deploy the project.

## After deployment

- [ ] Open the Vercel URL in a private browser window.
- [ ] Check the home page, project dialogs, theme switcher, reduced-motion switch, resume link, and email-copy button.
- [ ] Test the layout at desktop, tablet, and phone widths.
- [ ] Check the browser console for errors and the Network panel for failed assets.
- [ ] Confirm the HTTPS lock is present.
- [ ] Add a custom domain only after the Vercel URL works.
- [ ] Run the same smoke checks again after adding the domain.

This project does not need environment variables. If a backend is added later, keep its secrets in Vercel Environment Variables and never commit them to this repository.
