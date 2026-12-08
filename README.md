# OpenIRL/.github

Organization-wide files for [OpenIRL](https://github.com/OpenIRL):

- [`profile/README.md`](profile/README.md): the profile shown on the organization page.
- [`FUNDING.yml`](FUNDING.yml): the default sponsor links for all repositories.
- [`brand/`](brand/): the organization avatar (`openirl-avatar.png`, 1024 × 1024 px) and its SVG source.

## Graphics

The images in `profile/assets/` come in a light and a dark version and use the
OpenIRL brand from [openirl.net](https://openirl.net). Text in them is converted
to paths, because GitHub shows SVGs as images and an image cannot load web
fonts. Change the texts or colours in `scripts/build-graphics.py`, then
rebuild:

```sh
pip install fonttools brotli
python scripts/build-graphics.py <font-dir>
```

`<font-dir>` holds the website's Space Grotesk and DM Sans fonts in the theme's
layout (`space-grotesk/space-grotesk-700.woff2`, `dm-sans/dm-sans-400.woff2`, …).
