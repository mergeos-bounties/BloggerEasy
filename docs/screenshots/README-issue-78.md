# Issue #78 — Responsive preview HTML sidecar

Evidence for local browser checks of the preview emitted next to XML export.

## Files

| File | Purpose |
| --- | --- |
| `portfolio-issue78.xml` | Sample theme XML from `portfolio` template |
| `portfolio-issue78.preview.html` | Responsive sidecar (Mobile / Tablet / Desktop frames) |
| `issue-78-preview-sidecar.html` | Wrapper page embedding the sidecar for PR review |

## How to view

Open `issue-78-preview-sidecar.html` (or `portfolio-issue78.preview.html`) in any browser.

## Reproduce

```bash
bloggereasy gen html -i data/samples/html/portfolio.html -t portfolio -o /tmp/portfolio.xml
# writes /tmp/portfolio.xml and /tmp/portfolio.preview.html
```
