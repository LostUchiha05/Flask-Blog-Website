# 18 October: Building My First Filesystem Blog in Flask

> "Simplicity is prerequisite for reliability." — Edsger W. Dijkstra

---

## 1. Standard Markdown Font & Text Styles

In pure Markdown, you control typography through structural emphasis rather than font families:

* **Bold text** using double asterisks (`**bold**`)
* *Italic text* using single asterisks (`*italic*`)
* ***Bold and italic combined*** using triple asterisks (`***both***`)
* ~~Strikethrough text~~ using double tildes (`~~strikethrough~~`)
* `Inline monospace code` using backticks (`` `code` ``)
* **Bold with `inline code` inside** for technical highlights

---

## 2. Custom Font Styles Using Inline HTML in Markdown

Standard Markdown does not have native syntax for font families, colors, or sizes—but Markdown natively supports inline HTML tags when rendered:

* <span style="font-family: 'Courier New', monospace; color: #00ff88;">Terminal Monospace Green Text</span>
* <span style="font-family: Georgia, serif; font-size: 1.2rem; font-style: italic;">Classic Editorial Serif Font</span>
* <span style="font-family: Arial, sans-serif; letter-spacing: 2px; text-transform: uppercase;">Wide-Spaced Sans-Serif Label</span>
* <span style="background-color: #222; color: #ffcc00; padding: 2px 6px; border-radius: 4px;">Highlighted Badge Text</span>
* H<sub>2</sub>O (Subscript) and O(n<sup>2</sup>) (Superscript)

---

## 3. Headings Hierarchy

### H3: Section Subheading
#### H4: Minor Subheading
##### H5: Small Label Heading

---

## 4. Lists & Task Checkboxes

### Ordered Steps
1. Create a folder named `articles/` next to `app.py`.
2. Drop `.md` and `.txt` files inside the folder.
3. Read the file content with `pathlib.Path.read_text()`.

### Project Checklist
- [x] Set up Flask route `/article/<filename>`
- [x] Display raw file content inside `<pre><code>`
- [ ] Add Markdown-to-HTML rendering support

---

## 5. Code Block Example

```python
from pathlib import Path


def load_article(filename: str) -> str:
  path = Path("articles") / Path(filename).name
  return path.read_text(encoding="utf-8")