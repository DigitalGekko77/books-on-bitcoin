# I Put Two Complete Russian Books Into Bitcoin

I wanted to test whether a writer could preserve not only a hash or a link, but
an entire readable edition inside Bitcoin.

On August 9 and 10, 2026, two of my Russian-language works became confirmed
Ordinals inscriptions: *Bes'smertnye* (*The Immortals*) in block 961730 and
*Kolybel* (*The Cradle*) in block 961910. Each artifact contains a complete,
self-contained UTF-8 HTML edition compressed with Brotli.

This is not a token sale and not "copyright registration on blockchain."
Copyright does not arise from an inscription, and Bitcoin cannot determine who
wrote a text. The experiment is about immutable publication, recoverable
content, and independently verifiable time.

## Why not store only a hash?

A hash is cheaper and usually sufficient for integrity. But decades later the
verifier must still locate the original file. Here, the evidence and the object
being verified travel together. If every current explorer disappears, an
archival Bitcoin node can still recover the HTML from the reveal witness.

The cost is permanent public disclosure, higher fees, and no silent correction.
A revised edition requires a new inscription.

## Reproducible evidence

For *The Immortals*, the prepared HTML, the HTML recovered directly from witness
data, and the post-confirmation public copy matched byte for byte:

```text
block: 961730
reveal: 35fe91433fa02ea03cf5e233fdf272eaf8e1cca43ae9fac0221328a68e86b0e9
sha256: d741efb62db1693e5dd3f1cd46534c7bfa851a636d77becdc7f47c27502dba06
```

The same check passed for *The Cradle*:

```text
block: 961910
reveal: 10d108587b363de27b3653ee5e4fafa2b4bf85637f1190505c37ec44057c401b
sha256: 245895a3c901ef44ce07942d2604c4ece82015769fa67825f89b0ceb950ac8cb
```

The repository includes a machine-readable manifest and a verification script.
The public viewer is convenient; the reveal transaction remains the source of
truth.

## The narrower copyright claim

An inscription cannot prove authorship, priority over every unknown copy, or
permission. It can demonstrate that an exact byte sequence existed no later
than a confirmed block and has not been silently replaced under that ID.

That record can complement source manuscripts, earlier publications, account
history, correspondence, and wallet control. Legal weight remains a question
for applicable law and courts.

The thematic connection is deliberate. *The Immortals* is a story about humans
trying to overcome death. The text now has its own small, mechanical form of
longevity.

- [Read The Immortals on-chain](https://ordinals.com/content/35fe91433fa02ea03cf5e233fdf272eaf8e1cca43ae9fac0221328a68e86b0e9i0)
- [Read The Cradle on-chain](https://ordinals.com/content/10d108587b363de27b3653ee5e4fafa2b4bf85637f1190505c37ec44057c401bi0)
- GitHub: `DigitalGekko77/books-on-bitcoin`

## Short editor pitch

**Subject:** Two complete Russian books preserved inside Bitcoin

I am Igor Komkov, a Russian-language fiction author. I have published two
complete books as self-contained Bitcoin inscriptions, verified by recovering
their Brotli-compressed HTML directly from reveal witness data and matching it
byte for byte against the prepared editions.

This is not an NFT sale or a claim that blockchain creates copyright. It is a
reproducible experiment in immutable publication: the exact editions can be
recovered from archival Bitcoin history without trusting my website or an
explorer. The first work is a science-fiction story about immortality, giving
the medium a deliberate relationship to the subject.

I can provide the transaction manifest, verification code, screenshots, and a
first-person technical essay.
