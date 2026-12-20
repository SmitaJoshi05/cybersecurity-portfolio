# Independent deployment guide

The site is buildless: you do not need Node.js, npm, a database or environment variables. The repository root contains the deployment configuration; `dist/` contains the website.

## 1. Upload to GitHub

1. Extract the ZIP to a folder.
2. In your GitHub account, create a new repository, for example `cybersecurity-portfolio`. Do not initialize it with a README if using the terminal commands below. Use a new repository to avoid overwriting an existing project.
3. Open a terminal inside the extracted directory (where README.md is located).
4. Run:

```bash
git init
git add .
git commit -m "Initial portfolio website"
git branch -M main
git remote add origin https://github.com/SmitaJoshi05/cybersecurity-portfolio.git
git push -u origin main
```

Replace the repository URL with the exact one you actually created. Sign in using your normal GitHub authentication flow if prompted. The hidden `.github` directory and `.gitignore` must be included; using Git as above includes them automatically. Never commit credentials, access tokens or passwords.

If you only intend to use Vercel, the GitHub Pages workflow is optional: remove `.github/workflows/deploy-pages.yml` before committing to avoid a failed Pages run when Pages is not enabled.

## 2. Deploy on Vercel (recommended)

1. Sign in at https://vercel.com/ and open **Add New → Project**.
2. Import the GitHub repository you just created. Authorize access to the selected repository if prompted.
3. Configure the project:

| Setting | Value |
| --- | --- |
| Framework preset | Other |
| Root directory | Repository root (.) |
| Build command | Empty / skip |
| Install command | Empty / skip |
| Output directory | dist |
| Environment variables | None |

The included `vercel.json` specifies the output directory and security response headers.

4. Select **Deploy**. Open the assigned production URL when deployment succeeds.
5. Optional: In **Settings → Domains**, add your owned domain and follow the DNS instructions displayed by Vercel. Verify HTTPS.
6. After choosing your final production URL, run the following in your local repository. Replace the example URL with your actual public address:

```bash
python scripts/configure-domain.py https://your-portfolio.vercel.app/
git add dist
git commit -m "Configure public portfolio URL"
git push
```

Vercel redeploys when the connected production branch changes. The domain command generates the sitemap, updates robots.txt and makes the 404 return link point to your address. Until run, the site works but intentionally does not advertise a sitemap tied to an old private host.

Official documentation: https://vercel.com/docs/builds/configure-a-build

## 3. Alternative: deploy on GitHub Pages

1. Use the repository containing the included workflow (see step 1). A public repository is the typical option for free GitHub Pages hosting; check your account's Pages eligibility if you prefer a private repository.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions** (not Deploy from a branch).
4. Open the repository's **Actions** tab, select **Publish portfolio to GitHub Pages**, and run it on `main` with **Run workflow**. If the first push triggered a run before Pages was enabled, rerun after enabling it.
5. Wait for the run to succeed and open the deployment URL shown under **Settings → Pages** or in the workflow summary. A typical project address is `https://smitajoshi05.github.io/cybersecurity-portfolio/`.
6. Future pushes to `main` automatically deploy. The workflow publishes the `dist/` directory and configures sitemap and 404 URLs using the actual Pages base address, including its repository subpath.
7. Optional: configure a custom domain in Pages settings and follow GitHub's displayed DNS requirements. Run the workflow again after changing the address.

If you use another default branch, replace `main` in the workflow's push trigger and run it on your default branch. GitHub Pages does not implement Vercel's response-header settings; verify the hosted site's security behavior separately.

Official documentation: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

## 4. Post-deployment checklist

- Open the production address using HTTPS and inspect the desktop and mobile layout.
- Check that all four supplied project images render and case studies open and close.
- Check project category filters, GitHub links, résumé download, email and LinkedIn links.
- Open the five certificate verification destinations to confirm they match your credentials.
- Verify that the résumé and screenshot data are suitable for public display.
- Check the sitemap (after running domain configuration), custom 404 and security headers.
- Add the final production URL to your GitHub profile and LinkedIn.

## 5. Troubleshooting

- **404 on the homepage:** ensure Vercel's output directory is `dist`, or the Pages workflow uploads `dist`. Do not set the repository root to `dist` on Vercel when using this configuration.
- **Images missing:** check the `dist/assets/` folder was committed and filenames match the case-sensitive paths in `content.js`.
- **Pages workflow failed:** enable GitHub Actions as the Pages source, verify branch and repository permissions, then rerun. Some organization-level workflow policies may require approval.
- **Vercel attempts a package build:** select Other and disable install/build commands, since no dependencies are necessary.
- **Old page after deploying:** confirm the latest commit deployed, then refresh.
- **Custom domain does not resolve:** follow the host's current DNS settings and allow DNS propagation; do not invent DNS records.

Only the independent export is changed. The prior hosted website remains untouched.
