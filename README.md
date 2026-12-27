# Portfolio site

[![Page checks](https://github.com/Khaled-shahien/Khaled-shahien.github.io/actions/workflows/page-checks.yml/badge.svg?branch=main)](https://github.com/Khaled-shahien/Khaled-shahien.github.io/actions/workflows/page-checks.yml)

The source of [khaled-shahien.github.io](https://khaled-shahien.github.io/), the
portfolio of Khaled Shahien, Flutter developer: featured apps, client work,
skills, experience and contact details on one page.

![Portfolio home page](docs/screenshots/home-light.png)

| Dark theme | Phone |
|:---:|:---:|
| <img src="docs/screenshots/home-dark.png" width="520" alt="The page in the dark theme"> | <img src="docs/screenshots/home-phone.png" width="220" alt="The page on a phone"> |

## How it is built

- One static `index.html` with its own CSS. All of the text is in the HTML; the few
  lines of JavaScript only serve the copy buttons. No framework, build step, analytics
  or cookies.
- Colours follow the light or dark theme of the visitor's device through CSS
  `light-dark()`.
- The layout adapts from phones to wide screens, and animations respect the
  "reduce motion" setting.
- The only outside request is Google Fonts (Space Grotesk and Inter); system
  fonts are used when it is not available.

```text
index.html    # content, styles and script
img/          # app screenshots and icons (WebP) and the link preview image
docs/         # screenshots for this README
tools/        # the check that runs on every pull request
robots.txt    # with sitemap.xml, for search engines
.nojekyll     # GitHub Pages serves the files as they are
```

## Editing the content

| To change | Look in `index.html` for |
| --- | --- |
| Featured apps, client work, skills, experience | the matching `<section>` |
| "More projects" | one `<article class="card">` for each |
| Name, job and links for search engines | the `application/ld+json` block in the head |
| Colours | the variables in `:root` |

A card picture is 800 × 600 pixels, such as `img/rahhala.webp`. Give every picture its
`width`, `height` and a description.

## Run it locally

Open `index.html` in a browser, or serve the folder:

```bash
python -m http.server 8000
```

Check the page before a pull request:

```bash
python tools/check_page.py
```

It finds missing files, links inside the page that lead nowhere, pictures without a
description or size, unused or heavy pictures, and headings out of order.

## Publishing

GitHub Pages publishes the `main` branch, so a merged change is live after a
minute or two.
