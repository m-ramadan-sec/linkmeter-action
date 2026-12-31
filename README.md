# <img src="assets/icon.png" width="40" alt=""> LinkMeter Download Report

[LinkMeter website](https://linkmeter.moramadan.com/) · [العربية](https://linkmeter.moramadan.com/ar.html) · [Marketplace](https://github.com/marketplace/actions/linkmeter-download-report) · [Action release](https://github.com/m-ramadan-sec/linkmeter-action/releases/tag/v1.0.1) · [Download the app](https://github.com/m-ramadan-sec/LinkMeter/releases/latest)

[![Offline tests](https://github.com/m-ramadan-sec/linkmeter-action/actions/workflows/test.yml/badge.svg)](https://github.com/m-ramadan-sec/linkmeter-action/actions/workflows/test.yml)

Rank a saved LinkMeter comparison and enforce a minimum measured speed without connecting to hosts. Use a JSON export from [LinkMeter](https://github.com/m-ramadan-sec/LinkMeter) to compare file mirrors for a software release, a game update or a large dataset. The measurements come from your original test device.

## Try it

Save the following synthetic example as `report.json` at the root of your repository, then add this workflow under `.github/workflows/`.

```json
[
  {"ordinal": 1, "mbps": 17.5},
  {"ordinal": 2, "mbps": 24.25},
  {"ordinal": 3, "mbps": 0, "problem": "limited"}
]
```

```yaml
name: LinkMeter Download Report
on: [workflow_dispatch]
permissions:
  contents: read
jobs:
  review:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803 # v6
        with:
          persist-credentials: false
      - uses: m-ramadan-sec/linkmeter-action@v1.0.1
        id: review
        with:
          report: report.json
          min-mbps: '20'
```

## Policy

- `report` is required. Supply a workspace-relative JSON file up to 1 MiB.
- `min-mbps` defaults to 0. The best successful row must meet this value in Mbps. An all-failure batch always fails. In this example input 2 wins at 24.25 Mbps. Failed rows have zero rate and a problem string. Provide 1–1,000 rows from a single test batch. Ties favor the lower input ordinal.
- View the job summary or read `${{ steps.review.outputs.winner }}` in later steps. Outputs are set before a policy failure. Invalid input fails separately.
- Use Linux with Bash and Python 3.10+. The action requires no token, network calls or pip packages. Pin a full commit SHA for reproducible workflows.

| Output | Meaning |
|---|---|
| `winner` | Original input position or zero when all failed |
| `mbps` | Fastest successful rate in Mbps |
| `successful` | Count of successful rows |
| `failed` | Count of failed rows |

## Privacy and scope

No links are fetched. The summary lists up to ten successful input numbers and rates, omitting domains. Test conditions vary. A result cannot establish capacity or guarantee future throughput. This action trusts the supplied measurements. Do not commit signed URLs, private hostnames, real cookies, tokens or other secrets. Your workflow and its checkout still have access to any file you supply.

Run `python3 -B -m unittest -v` locally. [MIT license](LICENSE) · [Security](SECURITY.md)

Maintained by [Mohamed Ramadan](https://www.moramadan.com/) ([m-ramadan-sec](https://github.com/m-ramadan-sec)).
