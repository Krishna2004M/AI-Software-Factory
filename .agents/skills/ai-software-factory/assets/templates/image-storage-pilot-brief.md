# Image-storage pilot brief (starting hypothesis)

## Initial concept
A private image library where users can upload, organise, search, preview, download, and delete personal images.

## Do not assume
- That unlimited free storage is viable.
- That image binary files belong inside PostgreSQL.
- That one cloud provider's advertised free tier is permanent or suitable for production.
- That public sharing is required.
- That AI tagging/search belongs in the MVP.

## Discovery questions
1. Which user segment has the unmet need?
2. What do users dislike about their current photo/image workflow?
3. Is the core value storage, organisation, privacy, retrieval, collaboration, or sharing?
4. What platforms are essential for the initial release?
5. What volume, file sizes, formats, upload frequency and retrieval frequency are expected?
6. What should happen when a user reaches their quota or cancels?
7. Are originals retained, transformed, or both?
8. Which privacy, deletion, copyright, and abuse controls are needed?

## Required baseline journeys
- Sign up/sign in.
- Upload one image and a batch of images.
- See upload progress and failures.
- Browse/search/filter the library.
- Create/rename/delete albums.
- Preview/download an image.
- Delete and recover if recovery is in scope.
- Reach quota and recover.
- Export account data and close account.

## Initial engineering hypotheses to test
- Store metadata/ownership/album relationships in a relational database.
- Store binary image objects in private object storage.
- Generate thumbnails asynchronously.
- Enforce per-user storage quotas atomically.
- Use short-lived signed access or an authenticated file service.
- Provide explicit deletion semantics and cleanup of orphan files.
