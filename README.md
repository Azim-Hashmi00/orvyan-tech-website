# Orvyan Tech website

Static site served by Netlify. **The HTML files in this folder are the real site.** Edit them directly.

## Check before you push
```powershell
python validate.py     # titles, descriptions, links, assets, schema, duplicate ids
```
GitHub Actions runs the same check before every deploy, so a broken page cannot go live.

## Preview locally (PowerShell)
```powershell
python -m http.server 8000
# open http://localhost:8000/index.html
```

## Deploy
Push to `main`. The workflow in `.github/workflows/deploy.yml` validates, then deploys to Netlify.
Needs the repo secret `NETLIFY_AUTH_TOKEN`.

## Notes
- `build.py` and `src/` are an old page generator. They are out of date and cannot rebuild this site. Do not run them.
- CSS and JS links carry `?v=20261206`. When you change `assets/css/site.css` or `assets/js/*.js`, change that number in every page so visitors get the new file.
- The live demo calls `/.netlify/functions/agent`. Set `OPENAI_API_KEY` or `ANTHROPIC_API_KEY` in Netlify. Without a key it falls back to a scripted agent.
