# Books on Bitcoin

## Two complete Russian books preserved as verifiable Bitcoin artifacts

This repository documents an experiment by Russian-language author **Igor
Komkov**: preserve complete, readable editions of literary works inside Bitcoin,
not merely hashes or links to files that may later disappear.

The first two artifacts are confirmed on Bitcoin Mainnet:

| Work | Block | Complete on-chain edition | SHA-256 of recovered HTML |
|---|---:|---|---|
| *Bes'smertnye* (*The Immortals*) | 961730 | [Read](https://ordinals.com/content/35fe91433fa02ea03cf5e233fdf272eaf8e1cca43ae9fac0221328a68e86b0e9i0) | `d741efb62db1693e5dd3f1cd46534c7bfa851a636d77becdc7f47c27502dba06` |
| *Kolybel* (*The Cradle*) | 961910 | [Read](https://ordinals.com/content/10d108587b363de27b3653ee5e4fafa2b4bf85637f1190505c37ec44057c401bi0) | `245895a3c901ef44ce07942d2604c4ece82015769fa67825f89b0ceb950ac8cb` |

## What problem this solves

A web page can vanish. A publisher can close. A cloud account can be lost. A
hash proves integrity only if somebody can still find the original file.

An on-chain edition stores both the evidence and the object being verified. A
reader with an archival Bitcoin node can recover the exact bytes from the reveal
transaction even if every current Ordinals explorer disappears.

This provides:

- a public, independently verifiable latest-possible existence time;
- an edition that cannot be silently changed under the same inscription ID;
- content integrity that can be checked without trusting the author or website;
- a durable cultural artifact whose storage does not depend on one publisher;
- a reproducible technical record for studying on-chain literature.

## What it does not prove

An inscription does **not** create copyright, prove who wrote a text, establish
that no earlier copy existed, prevent copying, or replace courts and ordinary
evidence. It proves the narrower fact that one exact byte sequence existed no
later than its confirmed Bitcoin block and has not been altered under that
identifier.

The author's case therefore rests on a wider provenance chain: source
manuscripts, earlier publication, author identification inside the edition,
transaction records, and control of the receiving wallet.

## Independent verification

The canonical machine-readable record is [manifest.json](manifest.json).

Verify the copies currently served by `ordinals.com`:

```bash
python3 scripts/verify_content.py
```

This convenience check downloads the public representation and verifies its
length and SHA-256. It does not make `ordinals.com` the source of truth. For
independence from all explorers, decode the reveal transaction with an archival
Bitcoin node and `ord`, recover the Brotli body, decompress it, and calculate the
same hash. See [verification guide](docs/verification.md).

## Repository map

- [Machine-readable manifest](manifest.json)
- [The Immortals record](books/immortals.md)
- [The Cradle record](books/cradle.md)
- [Technical explanation](docs/how-it-works.md)
- [Independent verification](docs/verification.md)
- [Russian Habr article](articles/habr-ru.md)
- [English article and pitch](articles/english.md)
- [Responsible outreach kit](outreach/submission-kit.md)
- [Outreach status and anti-spam record](outreach/status.md)

## A careful first claim

The author has not found an earlier documented example of an original complete
Russian-language literary book inscribed by its author as one Bitcoin artifact.
This is a research finding, not a provable world-first claim. Earlier documented
examples are welcome through a GitHub issue.

## Rights

The verification code is available under the MIT License. No license to copy,
adapt, publish, or commercially exploit the literary works is granted by this
repository. See [RIGHTS.md](RIGHTS.md).

---

[Русская версия](README.ru.md)
