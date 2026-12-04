# Image-storage pilot — first end-to-end validation project

## Initial problem statement
A private image library where an authenticated user can upload, organise, search, preview, download, and delete personal images.

This is a test case for the software factory, not a presumption that the business is viable. Market validation must determine whether the target segment has a meaningful unmet need.

## Questions to resolve before implementation
- Target users: photographers, families, creators, small businesses, teams, or another segment?
- Primary problem: backup, organisation, search, sharing, privacy, collaboration, or cost?
- Web, mobile, desktop, or cross-platform first?
- What file formats, max file size, total quota, and monthly upload limits are needed?
- Is AI tagging/search in MVP or explicitly deferred?
- Are public albums or sharing links required?
- What are retention, deletion, export, and account-closure requirements?
- Which countries will be served?
- What budget can cover storage, bandwidth, image transformation, backups and support?

## Recommended baseline architecture to evaluate
- Relational database stores users, albums, image metadata, sharing permissions, quota counters, and audit events.
- Object storage stores original image files and optionally generated thumbnails/variants.
- Private storage by default; short-lived signed URLs or authenticated proxy downloads.
- Ownership enforced on server endpoints and database/storage policies.
- Upload validation checks MIME sniffing, extension, file size, dimensions, decompression limits, and allowed formats.
- Background processing for thumbnail generation and metadata extraction.
- Consider stripping GPS/EXIF metadata for shared derivatives and disclose how original metadata is retained.
- Idempotent upload finalisation and cleanup of abandoned multipart/resumable uploads.
- Quota checks that are concurrency-safe.
- Explicit deletion semantics across metadata, original objects, thumbnails, caches, and backup retention.

## Required edge cases
- Zero-byte, corrupt, unsupported, oversized, misleading-extension, and image-bomb files.
- Duplicate files and duplicate names.
- Upload interrupted, resumed, retried, or submitted twice.
- User reaches storage quota during concurrent uploads.
- Expired session or permission revoked during download.
- Guessable object path or cross-user object access attempt.
- Image deleted while a thumbnail job is running.
- Database row exists but object is missing, and object exists but row is missing.
- Slow network, timeout, provider outage, throttling, and partial processing failure.
- EXIF contains GPS or sensitive information.
- Account deletion, data export, shared-link expiry and revocation.

## Pilot acceptance baseline
- User A cannot list, read, modify, or delete User B's metadata or objects through any tested path.
- Private objects are not anonymously accessible.
- Upload/download/delete workflows work within stated limits.
- Invalid files and quota overages are rejected safely.
- Failed/partial operations leave consistent recoverable state.
- Core flows have automated tests and evidence.
- Storage and bandwidth costs are modelled at low/base/high usage.
- The product's market differentiation is supported by research or the idea is pivoted/stopped.
