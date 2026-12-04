# Bridgepoint Contracting website

Static website for Bridgepoint Contracting LLC (bridgepointcontracting.com).

- `site/` is the finished website. This is the folder GitHub Pages serves.
- `src/` holds the generator. Edit `src/build.py` (company facts, page text), `src/style.css`, or drop images in `src/images/`, then run `python3 src/build.py` to rebuild `site/`. Commit all folders.

Requires **Python 3.12 or newer** (the generator uses modern f-string syntax).

## Edit and rebuild

```
python3 src/build.py            # writes ../site/ (the deployable site)
python3 src/build.py --preview  # writes ../preview/ (no document wrapper)
```

`build.py` also copies everything in `src/images/` into `site/images/`, so founder photos and other assets stay in the build on every run.

## Deploy on GitHub Pages

The site is hosted on **GitHub Pages** (not Cloudflare). A GitHub Actions workflow publishes the `site/` folder automatically.

- Workflow: [`.github/workflows/pages.yml`](.github/workflows/pages.yml). It runs on every push to `main`, uploads `site/` as the Pages artifact, and deploys it.
- Pages is configured in **Settings → Pages** with source **GitHub Actions**.
- The repo is **public** (GitHub Pages requires this on the Free plan).
- The workflow writes a `CNAME` file into each deploy so the custom domain survives rebuilds.

**To publish a change:** edit `src/`, run `python3 src/build.py`, commit `site/` + `src/`, and push to `main`. The site redeploys on its own. The default address is `https://chrishsmith.github.io/bridgepoint/`.

## Custom domain (bridgepointcontracting.com)

The domain's DNS is managed in **Squarespace**. The records that point it at GitHub Pages:

| Type | Host | Value |
|------|------|-------|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| CNAME | `www` | `chrishsmith.github.io` |

The custom domain is set on the repo (**Settings → Pages → Custom domain** = `bridgepointcontracting.com`) with **Enforce HTTPS** on. `www` redirects to the bare domain. GitHub issues the TLS certificate automatically once DNS resolves.
