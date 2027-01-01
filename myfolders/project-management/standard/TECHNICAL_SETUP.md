# Technical setup

ChatGPT maintains this reference as tooling, hosting, or external integrations change.

## Local development

Run from the checkout root with Python 3.12. The build uses the standard library. Tests also require Chromium or Google Chrome and the packages in `codex/tooling/requirements-test.txt`.

```sh
python3 codex/tooling/build_site.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory codex/dist
```

Run the following checks in a separate shell after installing the test requirements in your Python environment.

```sh
python3 codex/tests/check_site.py codex/dist
python3 codex/tests/browser_smoke.py
python3 codex/tests/check_share_assets.py
```

Rebuild after editing source. The build copies HTML, CSS, JS, the existing CNAME, and media listed in `codex/deployment/public-assets.txt`. Add media to the list only after it is approved for publication. The output directory is rebuilt from scratch and ignored by Git. The asset generator can be run with `python3 codex/tooling/generate-share-assets.py` when an approved change requires updating the four checked-in images. Review generated changes in the feature branch. CI tests the generator in a temporary copy and uploads the site artifact without automatically committing images.

## Hosting baseline

Before migration, GitHub's Pages API reported `main` at `/`, legacy branch publishing, custom domain `freesyrians.ca`, an approved certificate covering the apex and www, and HTTPS enforcement disabled. The last successful build used `da174d0`. The differences between that build's source commit and the migration baseline `d3bb35e` were confined to an administrative Markdown file.

Namespro.ca reported four apex A records and a www CNAME associated with GitHub, no Namespro hosting subscription, and domain expiry on 2029-01-09 in December 2026. Current public DNS answers, live HTTPS behavior and www routing still need independent verification. The cloud proxy blocked the direct checks. The registrar did not confirm forwarding or delivery for `info@freesyrians.ca`. Preserve the existing DNS and mail settings.

The site links to a Google registration form and its QR code, email, social accounts, sponsors, video, and reference sites. Local checks exercise the event routes and registration links without submitting forms, sending mail, or exercising third-party services.

## First artifact release and rollback

1. Obtain Mounir's explicit approval of the tested PR and schedule the cutover. While `main` still contains the original site tree, have a repository owner change **Settings → Pages → Build and deployment → Source** to **GitHub Actions**. Confirm the custom domain is still `freesyrians.ca` and confirm the `github-pages` environment permits `main`. Keep DNS and HTTPS settings as they are. Merging while branch publishing is active risks publishing a repository whose root has no homepage.
2. Merge the approved PR. Confirm the verification job passes for the merged commit. In Actions, run **Verify and publish site** on `main` with **Publish the approved main revision to production** checked. PR checks and normal pushes build the artifact only. The deployment job runs only on an explicit dispatch against `main`.
3. Verify apex and www routing, HTTP and HTTPS behavior, both languages, event routes, assets and share images on the live domain. Compare to the pre-cutover behavior before declaring success.
4. If the switch fails before merge, restore Pages source to **Deploy from a branch**, `main`, `/(root)`. After merge, first revert the migration on `main` through an approved rollback PR so the root site and CNAME are present again, then restore branch publishing and verify the legacy deployment. Preserve the existing domain settings throughout.
