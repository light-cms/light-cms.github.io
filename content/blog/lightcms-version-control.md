---
title: "Drafts, Revisions, and Rollbacks in a Git Based CMS"
description: "Learn how Git based workflows handle drafts, revisions, pull request review, and rollbacks for static site publishing, with guidance on choosing a workflow."
date: "2026-10-16T09:40:00Z"
draft: false
tags:
  - lightcms
  - git
  - workflow
  - collaboration
isCJKLanguage: false
slug: version-control
keywords:
  - git based cms
  - git cms
  - git cms workflow
  - git cms version control
image: >-
  https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-00c7be.webp
---

A Git based CMS can handle drafts, revisions, and rollbacks by storing content as files in a repository and using Git history as the audit trail. The practical value is simple: you can save work without publishing it, inspect what changed, and revert a bad edit without restoring an entire database.

![lightcms based version control](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-00c7be.webp)

## Drafts as file state

In many static site workflows, a draft is represented by front matter such as `draft: true`. The file can exist in the repository while the static site generator skips it during production builds.

![Draft post with draft: true in front matter](https://raw.githack.com/light-cms/light-cms.github.io/main/static/images/image-e4a27d.webp)

```yaml
---
title: "Draft post"
date: 2026-10-16T09:40:00Z
draft: true
---
```

This approach keeps draft state close to the content. The tradeoff is visibility: anyone with repository access can see the draft file, even if the public site does not render it.

## Revisions through commits

Each saved or published change can create a Git commit. That gives you a readable history for Markdown files, including diffs, author metadata, and timestamps.

| Need                  | Git based workflow                    | Trade off                                           |
| :-------------------- | :------------------------------------ | :-------------------------------------------------- |
| See changes           | `git diff` or pull request diff       | Requires clear commit messages to be useful         |
| Audit history         | Commit log and blame                  | Repository access model controls who can inspect it |
| Recover content       | Revert commit or restore file version | Reverting may require conflict resolution           |
| Review before publish | Branch and pull request               | Adds process overhead for small edits               |

For teams, pull requests provide an editorial review gate. For solo writers, direct commits to a main branch may be faster, but they remove the review step.

## Rollback as a normal Git operation

When a published post has an error, Git allows you to revert the commit that introduced it or restore a previous version of the file. After the fix is committed, your CI/CD pipeline rebuilds and deploys the site.

A file level rollback is narrower than a database restore. It can undo one post while leaving other recent changes intact.

## Choosing a workflow

Use direct commits when speed is essential and the chance of error is low. Opt for branches and pull requests when content requires review, legal approval, or coordinated release timing. The ideal workflow is the simplest one that still provides your team with the necessary review and recovery controls.

To understand how version control fits into the writing process, see [Content as Code](/blog/content-as-code/) for the editorial workflow and [Git based CMS vs. Traditional CMS](/blog/git-cms-vs-traditional-cms/) for a detailed explanation of the commit model.
