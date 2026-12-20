---
title: surge.sh review as an deployment platform
description: >-
  CLI first publishing platform for the web. serve and manage websites directly
  from your terminal with fast publishing workflows, custom domains, and tools
  designed for developers.
date: '2026-11-29T20:22:37Z'
draft: true
keywords: []
tags:
  - surge
  - lightcms
  - opensource
  - surge.sh
  - static
  - website
isCJKLanguage: false
headless: false
slug: surgesh-review-as-an-deployment-platform
---
We have already discussed all the benefits of static site generators and how can static site help us creating a greener planet and more connected one.

introducing [Surge.sh](http://surge.sh) The global CDN for your static sites.

To be honest surge’s 14 15 CDN all over the world makes your site feel equally fast and smooth to all the users.



![null](https://i.ibb.co/4ZWXSJ8r/image-png.png)

surge’s free plan comes with no strings attached, even for commercial stuff and they are generous with the hosting part their pro plan is like a donation button in disguise. 

![null](https://i.ibb.co/RpRsbStc/image-png.png)

But the authority score of a site using surge’s subdomain is generally deprioritized with `.surge.sh` subdomains. 

If you had already chosen your static site generator after debates and discussion. All can be deployed on surge from any of them just make sure your site contains a file `CNAME` With the domain like for us it’s `blogs.lightcms.me` 

If making a portfolio site you may love to have `example.com`  —-&gt; your site 

But transferring an apex domain like 


| subdomain | type of record | result                                                                   |
| --------- | -------------- | ------------------------------------------------------------------------ |
| @         | CNAME          | Delegating the apex domain to a CNAME record is not recommended.         |
| www       | cname          | You can delegate the www subdomain to a service by using a CNAME record. |


If you still prefer this approach, you can use a workaround by redirecting the apex domain (example.com) to [www.example.com](http://www.example.com).



```bash
.
├── blog
│   ├── CNAME
│   ├── makko.md
│   └── styles.css
├── makko.json
├── templates
│   ├── feed.html
│   └── post.html
└── web
    ├── CNAME
    ├── feed.atom
    ├── feed.json
    ├── feed.rss
    ├── index.html
    ├── makko.html
    ├── makko.md
    └── styles.css
```



create a file `CNAME` preferably with the static directory 



> [~~f4bdb05de2d85f25.surge.sh~~](http://f4bdb05de2d85f25.surge.sh) —&gt; change to your domain ie. www.example.com



and change the config file
