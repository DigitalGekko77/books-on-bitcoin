# Independent verification

## Convenience check

```bash
python3 scripts/verify_content.py
```

The script downloads each `content_url` in `manifest.json` and checks its length
when known and its expected SHA-256. This verifies the current public view, not
the independence of the hosting domain.

## Verification from Bitcoin

Use an archival Bitcoin Core node and an `ord` version that supports transaction
decoding:

```bash
ord decode --txid REVEAL_TXID > reveal.json
```

Locate `inscriptions[0].payload.body`, save the body bytes, and inspect the
payload's content encoding. Both documented books use Brotli (`br`). After
decompression, calculate:

```bash
shasum -a 256 recovered.html
```

Compare the result with `content_sha256` in `manifest.json`.

## Verification checklist

1. Obtain the reveal transaction from your own node.
2. Confirm it is included in the manifest's block hash and height.
3. Decode the Ordinals envelope from witness input 0.
4. Check MIME type and content encoding.
5. Decompress the body without text re-encoding.
6. Compare SHA-256 over the exact recovered bytes.

Do not copy a displayed web page into a text editor and hash the result. Browser
serialization and line-ending conversion can change the bytes.
