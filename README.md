# Portfolio site

The source of [khaled-shahien.github.io](https://khaled-shahien.github.io/), the
portfolio of Khaled Shahien, Flutter developer: featured apps, client work,
skills, experience and contact details on one page.

![Portfolio home page](docs/screenshots/home-light.png)

| Dark theme | Phone |
|:---:|:---:|
| <img src="docs/screenshots/home-dark.png" width="520" alt="The page in the dark theme"> | <img src="docs/screenshots/home-phone.png" width="220" alt="The page on a phone"> |

## How it is built

- One static `index.html` with its own CSS and a few lines of JavaScript. No
  framework, build step, analytics or cookies.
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
.nojekyll     # GitHub Pages serves the files as they are
```

## Editing the content

| To change | Look in `index.html` for |
| --- | --- |
| Featured apps, client work, experience | the matching `<section>` |
| "More projects" cards | the `more` list in the script |
| Skills | the `skills` list in the script |
| Colours | the variables in `:root` |

A new project card needs an image named after its `i` value, for example
`img/rahhala.webp`.

## Run it locally

Open `index.html` in a browser, or serve the folder:

```bash
python -m http.server 8000
```

## Publishing

GitHub Pages publishes the `main` branch, so a merged change is live after a
minute or two.
