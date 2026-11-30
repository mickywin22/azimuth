# Deploy — Vercel (the canonical host of azimuth.emi-factory.dev)

The public site at **<https://azimuth.emi-factory.dev>** is served by Vercel. The site is built
here and uploaded as a **static upload that Vercel does not rebuild**: Vercel serves the exact bytes the build
made and runs no build of its own. The tool is [`scripts/deploy_vercel.py`](../scripts/deploy_vercel.py).

## Why Vercel

The committed `site/` holds only the landing page, the knowledge graph, the linked-data
explorer and the autonomy counters. The brief pages, the source pages, the menu pages and
`assets/style.css` are made by the full build (`build_site.py`), so a host that serves the
committed `site/` answers 404 for them. The Vercel upload carries the **full** build: every
brief page, every menu page, the stylesheet, every L1 source page and the RDF export.

## Deploy

```bash
python scripts/build_site.py --out _site      # the full static site
python scripts/build_rdf.py --out _site       # schema.ttl + data.ttl beside it
export VERCEL_TOKEN=... VERCEL_ORG_ID=... VERCEL_PROJECT_ID=...   # the azimuth project
python scripts/deploy_vercel.py --site _site --live-url https://azimuth.emi-factory.dev
```

What the script does, in order, failing closed at each step:

1. **Offline check** of the build: the landing page, the six other menu pages (`answers`,
   `autonomy`, `benchmark`, `editorial`, `graph`, `linked-data`), at least one brief page,
   `assets/style.css`, and every same-site link those pages carry must be files of the build.
   A build that fails the check is never uploaded (exit `1`).
2. **Stage**: copies the build and [`vercel/vercel.json`](../vercel/vercel.json) into a
   temporary upload root. The config sets no framework and no build, and sends the same four
   security headers as [`cloudflare/_headers`](../cloudflare/_headers).
3. **Deploy**: `vercel deploy <upload root> --prod --yes`. The three credentials ride the
   environment, which the Vercel CLI reads itself, so the token never appears in a process
   list. Missing credentials stop the run before any upload (exit `2`).
4. **Read back** the deployment from the Vercel API: its id and state; anything but `READY`
   is exit `2`.
5. **Live sweep** (`--live-url`): opens every menu page, brief page, the stylesheet and every
   same-site link of those pages on the live address; anything but 200 is exit `1`.

`--dry-run` stops after the stage (no upload); with `--live-url` it sweeps the live site as it
is now. `--json` prints the result as one JSON object.

## When it runs

By hand, for now: nothing deploys on a push to `main` yet, so a new weekly brief reaches the
live site only after the next run of the commands above. The deploy-on-push leg (the Vercel
project connected to this repository) is the next step.

## Verify

```bash
dig +short azimuth.emi-factory.dev            # the Vercel domain target, not a tunnel
python scripts/deploy_vercel.py --site _site --dry-run --live-url https://azimuth.emi-factory.dev
```

The second command opens every menu page, brief page, the stylesheet and every same-site link
of the build on the live site and exits `1` on any answer but 200.

## The domain

`azimuth.emi-factory.dev` is a DNS-only CNAME to the Vercel project's domain target, attached
to the `azimuth` Vercel project. Before the move it pointed at a self-hosted tunnel that
served the committed `site/` only.

## Relation to the other deploy paths

- [deploy-cloudflare.md](deploy-cloudflare.md) — the Cloudflare Pages workflow; it skips while
  its secrets are unset and is not the live host.
- [deploy.md](deploy.md) — the GitHub Pages lane, gated on the public flip.
