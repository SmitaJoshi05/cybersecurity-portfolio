# Smita Joshi | Cybersecurity Portfolio

A complete, responsive static portfolio showcasing cybersecurity experience, projects, certifications, education and skills. Built using HTML, CSS and vanilla JavaScript, with locally bundled images and a downloadable résumé. No API keys, paid dependencies, database, backend or JavaScript build step is required.

## Contents

- `dist/index.html` — main page, contact information and static sections
- `dist/style.css` — responsive theme and styling
- `dist/content.js` — experience, projects, skills and certifications
- `dist/app.js` — project filters, case study dialogs and navigation
- `dist/assets/` — portrait, résumé, favicon and real screenshots of AIMMS, SIF, Shortex and Ambulance Dispatch & Route Optimizer
- `dist/404.html`, `dist/robots.txt`, `dist/.nojekyll` — static hosting files
- `vercel.json` — Vercel output directory and security response headers
- `.github/workflows/deploy-pages.yml` — optional automated GitHub Pages deployment
- `scripts/configure-domain.py` — optional public URL, sitemap and 404 configuration
- `DEPLOYMENT.md` — step-by-step GitHub and Vercel instructions

## Run locally

Extract the ZIP and open a terminal in the directory containing this README.

```bash
python -m http.server 8080 --directory dist
```

On macOS/Linux, use `python3` if `python` is unavailable; on Windows, use `py` if necessary. Navigate to http://localhost:8080. You can also open `dist/index.html` directly, but a local server better represents deployment.

## Deploy independently

Follow [DEPLOYMENT.md](DEPLOYMENT.md) to create a GitHub repository, deploy through Vercel or host on GitHub Pages. Both hosts serve the **dist** folder. The existing ChatGPT-hosted site is not required for this independent copy.

## Maintain the portfolio

- Edit content arrays in `dist/content.js` and introduction, contact and education in `dist/index.html`.
- Add project screenshots under `dist/assets/projects/` and assign the project an image path in `dist/content.js`.
- Replace the bundled résumé only with a version you approve for public distribution. The included copy has the original phone number and email redacted, while the site shows the supplied professional email.
- Before public deployment, review the portrait, résumé, project screenshots, external links and accuracy of claims.
- Once a public URL is assigned, use the domain configuration script to generate the sitemap and update the custom 404 page. No prior hosting URLs are required.
- Projects without images do not display empty image or live-demo placeholders.

## Security and verification

The site uses no remote scripts, cookies or stored user input. Content is rendered using textContent, and external links include appropriate rel attributes. Vercel applies the response headers in its configuration; GitHub Pages does not support those custom response headers, although the main HTML includes a meta Content Security Policy. Verify hosted headers and links after deployment.

This package contains the latest website source and assets, with portable hosting configuration. The deployment configurations were prepared for independent use; no new deployment or repository has been created by this export.
