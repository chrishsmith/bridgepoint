# Bridgepoint Contracting website

Static website for Bridgepoint Contracting LLC (bridgepointcontracting.com).

- `site/` is the finished website. This is the folder Cloudflare serves.
- `src/` holds the generator. Edit `src/build.py` (company facts, page text) or `src/style.css`, then run `python3 src/build.py` to rebuild `site/`. Commit both folders.

## Deploy on Cloudflare Pages

These steps follow Cloudflare's docs as of December 2026:
[Git integration guide](https://developers.cloudflare.com/pages/get-started/git-integration/) and
[Custom domains](https://developers.cloudflare.com/pages/configuration/custom-domains/).

### 1. Create the Pages project

1. In the Cloudflare dashboard, go to **Workers & Pages**.
2. Select **Create application**.
3. At the bottom of the page, select the link to continue to Pages (**Get started** or **Continue to Pages**).
4. Select **Import an existing Git repository**, then **GitHub**. Sign in to GitHub if asked, and give Cloudflare access to this repository.
5. Select the `bridgepoint` repository, then **Begin setup**.
6. Under **Set up builds and deployments**, enter:
   - Production branch: `main`
   - Framework preset: `None`
   - Build command: leave blank
   - Build output directory: `site`
7. Select **Save and Deploy**. When it finishes, the site is live at a `*.pages.dev` address.

Every push to `main` redeploys the site automatically.

### 2. Point bridgepointcontracting.com at it

An apex domain (no `www`) only works on Pages if the domain is a zone in the same Cloudflare account, with its nameservers pointed to Cloudflare.

1. If the domain is not in Cloudflare yet, add it to your Cloudflare account and change the nameservers at your registrar to the two Cloudflare gives you ([full setup guide](https://developers.cloudflare.com/dns/zone-setups/full-setup/setup/)).
2. Go to **Workers & Pages**, open the project, then **Custom domains** > **Set up a custom domain**.
3. Enter `bridgepointcontracting.com` and select **Continue**. Cloudflare adds the DNS record for you.
4. Repeat for `www.bridgepointcontracting.com` if you want `www` to work too.

Do not add the DNS record by hand before step 2. Cloudflare's docs warn that this causes a 522 error.

To send `www` visitors to the bare domain instead, follow [Redirecting www to domain apex](https://developers.cloudflare.com/pages/how-to/www-redirect/).
