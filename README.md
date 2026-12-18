Visit **[bigginlab.github.io](https://bigginlab.github.io)** 🚀

# Biggin Lab website

The Biggin Lab website (Computational Biochemistry, University of Oxford), built with the [Lab Website Template](https://github.com/greenelab/lab-website-template) and hosted on GitHub Pages.

## Going live

1. Create a new **empty** repository on GitHub, e.g. `bigginlab/bigginlab.github.io` (that name gives you `https://bigginlab.github.io`). Any other name gives you `https://bigginlab.github.io/<repo-name>`.
2. Push this folder to it:
   ```bash
   cd bigginlab-site
   git init -b main
   git add .
   git commit -m "Initial site"
   git remote add origin git@github.com:bigginlab/bigginlab.github.io.git
   git push -u origin main
   ```
3. In the repo, open **Settings → Actions → General → Workflow permissions** and choose **Read and write permissions**. The workflows commit generated citations back to the repo.
4. Open the **Actions** tab and wait for the workflows to finish. They create a `gh-pages` branch holding the built site.
5. In **Settings → Pages**, set Source to **Deploy from a branch**, then choose branch **`gh-pages`** and folder **`/ (root)`**. After the first deploy the template records the site URL and rebuilds automatically.

## What goes where

| Page | File(s) to edit |
|---|---|
| Welcome | `index.md` |
| Research | `research/index.md` |
| People | one file per person in `_members/` (photo in `images/people/`) |
| The Lab | `the-lab/index.md` (photos in `images/lab/`) |
| Software | `_data/projects.yaml` |
| Publications | automatic from ORCID (`_data/orcid.yaml`); extras or highlights in `_data/sources.yaml` |
| Seminars | `seminars/index.md` |
| Join us! | `join-us/index.md` |
| Contact | `contact/index.md` |
| News | a Markdown file per post in `_posts/` |
| Site title, footer links | `_config.yaml` |

Search the repo for `TODO` to find everything that still needs real content or images.

**People roles** (`role:` in each `_members/` file): `principal-investigator`, `postdoc`, `dphil`, `graduate`, `undergrad`, `programmer`. These are defined in `_data/types.yaml`.

**Publications:** `_data/sources.yaml` must always be a list. Keep `[]` in it until you add a real entry. Never edit `_data/citations.yaml` by hand. The workflow regenerates it from ORCID and `sources.yaml` on every push and once a week.

## Previewing locally

You need Ruby 3.x:

```bash
bundle install
bundle exec jekyll serve --livereload
```

Then open http://localhost:4000. The template's [docs](https://greene-lab.gitbook.io/lab-website-template-docs) cover Docker previews, components and styling.

## Custom domain (optional)

Put the domain (e.g. `bigginlab.bioch.ox.ac.uk`) in a file named `CNAME` at the repo root, and ask departmental IT to add a DNS CNAME record pointing it to `bigginlab.github.io`.

## Branding

The site doesn't use the University crest or the department logo. Only add them if the department confirms they can be used on an externally hosted site.

## Look and feel

The styling copies the original Oxford lab page: navy masthead and menu, a breadcrumb, navy headings, a people grid with wide rounded photos, plum buttons, and a dark navy footer with a plum stripe. The font is Arial everywhere.

- Colours and fonts: `_styles/-theme.scss`
- Header, menu and breadcrumb: `_includes/header.html` and `_styles/header.scss`
- Footer: `_includes/footer.html` and `_styles/footer.scss`
- People grid: `_styles/portrait.scss`
- Everything else: `_styles/zz-biggin.scss`
- Header logo: add `images/logo.gif` (or .png/.svg/.jpg), e.g. the rotating glutamate
