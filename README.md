# zola based blogs by lightcms team

[![Crowdin](https://badges.crowdin.net/lightcms-blogs/localized.svg)](https://crowdin.com/project/lightcms-blogs)

This project is sponsored by crowdin.

thanks a lot for supporting internationalization.

## Writing a post

Tags must be nested under `taxonomies` in the front matter. Zola ignores a flat
`tags:` key, which means no tag pages and no tag links.

```yaml
---
title: "Example post"
description: "A short summary used as the meta description."
date: 2026-01-01T12:00:00Z
taxonomies:
  tags:
    - git
    - static-sites
---
```

Run `zola check` before committing to verify links and content.
