# jabing.org

The Jabing website. GitHub Pages serves the `docs` folder on jabing.org.

To change it, edit `src/template.html` (the page) or `tools/projects.py` (the projects, services and steps), then rebuild:

```
python3 src/build.py
```

That writes `docs/index.html` and copies the screenshots it uses from `assets/shots` into `docs/assets/work`.
