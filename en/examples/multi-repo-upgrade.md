# Upgrading a shared tag library

This exercise uses a fictional `share-tags` requirement. An empty list succeeds, a missing list raises an error and existing pages still build. To roll back, restore each consumer to its last verified version before changing the upstream library.

| Repository | Prerequisite | Check and evidence | Next step |
| --- | --- | --- | --- |
| Tag library | Agreed input contract | LIB-01. Run unit tests and record the package checksum. | Install the local package in the site. |
| Site | LIB-01 | SITE-01. Build with an empty list and open the generated HTML for an old page. Omit the list and check the diagnostic. | Record the installation source and HTML path. |
| Site | Published package available | SITE-02. Install from scratch and repeat SITE-01. | Blocked until publication. |
| Editor | SITE-02 | EDIT-01. Identify a new file with missing tags, fix it and save. | Pending the site check. |

Keep only links to each repository's version and report in the shared task record. Passing SITE-01 still leaves SITE-02 unverified. Use [local notes](../integrations/basic-memory.md) to trace upstream and downstream dependencies.
