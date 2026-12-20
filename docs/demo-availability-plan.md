# Counterrow demo availability and public claims

Plan only. No public files changed. Review base `3ff9a483dd0c000d55e31b24e9fbdcdaf7cd6e7d`.
The [coordination decision](https://github.com/sunduscenterkabirwala-ui/jarvis-retail-os/blob/09f29b3/docs/coordination/DECISIONS.md) records the hosting shutdown on 19 December and a hold until the first customer. A snapshot is reported, but its contents and recoverability were not tested. HTTP status alone cannot identify the failing layer.

## Observed on 20 December 2026

Anonymous GET with redirects returned 200 on https://counterrow.com/, 503 on https://app.counterrow.com/ and 503 on https://demo.counterrow.com/shop. A homepage success is insufficient to establish a working demo. Check both again from an independent phone connection.

Counts below are string occurrences in root HTML, including metadata and repeated links.

| File | Merchant host | Storefront host | Cloud demo | Live now/today |
|---|---:|---:|---:|---:|
| index.html | 10 | 5 | 5 | 9 |
| features.html | 1 | 1 | 0 | 0 |
| pilot.html | 2 | 2 | 0 | 0 |
| roadmap.html | 1 | 1 | 0 | 0 |
| whats-new.html | 2 | 2 | 28 | 0 |

## First release proposal while hosting is paused

1. Keep the website online. Replace interactive demo CTAs in headers, body, footer and generated cards with **View sample screenshots** linking to `index.html#inside-system`. Keep the pilot link separate. Place this notice above the screenshots and on the features page. “Interactive demos are temporarily offline. These screenshots show sample data. Merchant pilot testing is pending.” Only offer a dated recorded tour once a playable recording exists.
2. Update the three “Built and tested in a real shop” references in homepage description, Open Graph and Twitter metadata. Proposed copy — “Counterrow brings shop inventory, selling, customer follow-up and accounts together. Explore the sample workflow and apply for the pilot.” Review visible variants too. Reserve tested-in-shop wording for a dated device, workflow and result with permission.
3. Review all 89 features in features.json. The 38 marked live are candidates for “Built · sample preview” only where evidence exists. Preserve 12 testing, 29 next and 10 vision classifications subject to review. Separate implementation status from public availability. Update generated HTML, filters, badges, counters, SEO and source templates together. Keep WhatsApp sending OFF and avoid implying sales, profit, live integrations or paid pilots.
4. In whats-new.html preserve dated history, mark past screenshot provenance explicitly and replace current availability language. Check the mobile menu, footer, pilot CTA and every feature detail on 320, 390 and 1440 px. Test team checks keyboard navigation, no dead demo links, valid screenshot anchors, sample labels and social metadata. Require Maaz approval before publishing.

## Conditional restoration, separately authorized

- First obtain Maaz's hosting, budget and deployment decision. Inspect DNS, TLS, upstream routing and provider status read-only. Verify snapshot age and integrity in isolation before considering any restore. Do not expose customer data or restore real provider credentials into demo environments.
- Prepare disposable sample tenants, disable outbound messages, payments, ads and external publishing. Verify access separation, reset policy and backups. Test a logged-out visit, merchant demo sign-in and sample workflow, plus storefront product and cart. Capture timestamps, status, browser evidence and build revision for each endpoint separately.
- Re-enable each CTA only after independent end-to-end review and release approval. A 200 shell or a working sibling endpoint is insufficient. Keep the screenshot fallback as rollback if any workflow fails. Recheck both after release and before pitches. Never infer pilot completion from demo uptime.

## Reproduce baseline locally

Run from the website root with Python 3. This is a snapshot check for the source under review, not a permanent release gate. For remediation, replace the baseline counts with assertions for zero offline CTAs and approved copy.

```python
import collections, json, pathlib, re
expected = {
    "index.html": (10, 5, 5, 9),
    "features.html": (1, 1, 0, 0),
    "pilot.html": (2, 2, 0, 0),
    "roadmap.html": (1, 1, 0, 0),
    "whats-new.html": (2, 2, 28, 0),
}
patterns = (r"app\.counterrow\.com", r"demo\.counterrow\.com", "cloud demo", "live today|live now")
for name, counts in expected.items():
    body = pathlib.Path(name).read_text(encoding="utf-8")
    assert tuple(len(re.findall(p, body, re.I)) for p in patterns) == counts, name
home = pathlib.Path("index.html").read_text(encoding="utf-8")
assert 'id="inside-system"' in home
assert home.lower().count("built and tested in a real shop") == 3
features = json.loads(pathlib.Path("features.json").read_text(encoding="utf-8"))["features"]
assert collections.Counter(f["status"] for f in features) == dict(live=38, testing=12, next=29, vision=10)
```

## Repeatable review during the hosting hold

Run `python docs/check_demo.py` from this checkout. Exit 1 is expected on the unchanged public source. Inspect each reported root HTML line, including scripts, historical copy and metadata. This conservative scan flags historical references for manual classification as well. It cannot establish availability or validate rendered copy. Run `python -m unittest discover -s docs -p test_check_demo.py` to check the scanner itself. Repeat the anonymous homepage, merchant and shop requests separately before changing any status.
