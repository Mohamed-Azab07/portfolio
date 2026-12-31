# Mohamed Azab | Academic portfolio

The Hugo project lives in this directory so the previous portfolio can stay at the repository root. Start in the repository root after switching to the academic-hugo branch.

## Preview

Install [Hugo](https://gohugo.io/installation/) (tested with 0.155.3), then run

```sh
cd academic
hugo server -D
```

Open the Local address printed by Hugo, including the project path. Save a Markdown file to see a change. The -D option includes drafts. A draft committed to a public repository is still readable on GitHub.

## How a page is built

1. **Configuration** in hugo.toml supplies the site name, profile links, deployment URL and menu. Keep the trailing slash in baseURL.
2. **Content** in content/ uses one Markdown file per paper or project. The metadata above the body drives sorting, citations and links. The dates represent issue months for ordering. Only years are displayed on the site.
3. **Templates** in layouts/ use baseof.html for the HTML shell. Hugo chooses home.html, section.html or single.html for the main area. The entry partial renders both lists and homepage highlights. The signal partial draws an illustrative SVG without patient data.
4. **Styling** lives in assets/site.css. Hugo minifies and fingerprints it. The site needs no JavaScript, database, external theme or remote fonts.
5. **Output** goes to public/. Build from source and keep generated files out of version control.

## Publish a paper

From academic/ run `hugo new content publications/my-paper.md`. Fill in the authors, journal, issue, date, article URL and your own short summary. Optionally add `project: /research/ecgauthnet` to the metadata. This creates links in both directions. Set draft to false when ready. The two newest papers appear on the homepage automatically.

For a new project, copy content/research/fusion.md under a new filename and edit its title, label, description, weight and body. Smaller weights appear first. Add a code URL if available. Edit content/teaching.md directly to update the course description.

## Check and deploy

Run from academic/ with Python 3.11+ for the link check.

```sh
hugo --minify --panicOnWarning
python scripts/check.py
```

The check verifies local HTML links and assets under the configured path. Review external links manually. For GitHub Pages, use academic/ as the build directory and upload only academic/public/ as the Pages artifact. The configured URL assumes the portfolio project path. Adjust it for a custom domain. No workflow in this directory publishes the site automatically.

[Hugo content organization](https://gohugo.io/content-management/organization/) · [Hosting on GitHub Pages](https://gohugo.io/hosting-and-deployment/hosting-on-github/)
