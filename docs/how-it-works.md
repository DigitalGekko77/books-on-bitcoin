# How a complete book is stored in Bitcoin

An Ordinals inscription uses two linked transactions:

1. **Commit** creates a Taproot output bound to the future reveal construction.
2. **Reveal** spends that output and exposes the inscription envelope and body
   in witness data.

For these books, the body is a self-contained UTF-8 HTML document compressed
with Brotli. It has no dependency on an external font, script, image, or content
host. An explorer is only a viewer over bytes already committed in Bitcoin.

## Why store the content instead of only a hash

A transaction containing only SHA-256 is enough to prove that a known file has
not changed. It is far cheaper. But verification years later still depends on
finding the original file.

Storing the complete edition makes the chain carry both:

- the timestamped integrity commitment; and
- the exact object to which the commitment refers.

The trade-offs are permanent public disclosure, higher fees, blockchain space,
and inability to correct the existing edition. A correction requires a new
edition with a new inscription ID.

## Copyright boundary

Bitcoin can demonstrate inclusion of exact bytes no later than a particular
block. It cannot determine creative authorship, priority over every unknown
copy, permission, or infringement. Those questions require provenance and law.

This project therefore describes **immutable publication and verifiable time**,
not "copyright registration on blockchain."
