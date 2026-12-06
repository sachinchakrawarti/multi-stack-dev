from pathlib import Path
import markdown
import sys
import webbrowser
import html
import threading
import queue
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext


# ---------------------------------------------------------------------------
# Optional PDF engines (auto-detected, no Playwright)
# ---------------------------------------------------------------------------
try:
    from weasyprint import HTML as WeasyHTML
    HAS_WEASY = True
except Exception:
    HAS_WEASY = False

try:
    from xhtml2pdf import pisa as xhtml2pdf_pisa
    HAS_XHTML2PDF = True
except Exception:
    HAS_XHTML2PDF = False

try:
    import pdfkit
    HAS_PDFKIT = True
except Exception:
    HAS_PDFKIT = False


# ---------------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------------
CSS = r"""
@page {
    size: A4;
    margin: 14mm 12mm;
}

* { box-sizing: border-box; }

body {
    margin: 0;
    padding: 20px;
    background: #e9edf3;
    color: #263d65;
    font-family: "Patrick Hand", "Segoe Print", sans-serif;
    font-size: 18px;
    line-height: 1.65;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
}

.paper {
    max-width: 850px;
    margin: auto;
    padding: 35px 45px 45px 65px;
    background-color: #fffef8;
    background-image:
        linear-gradient(to right,
            transparent 0, transparent 35px,
            rgba(220,80,80,0.35) 36px, transparent 37px),
        repeating-linear-gradient(to bottom,
            transparent 0, transparent 32px,
            rgba(110,155,210,0.25) 33px, transparent 34px);
    box-shadow: 0 3px 14px #0002;
    overflow-wrap: anywhere;
}

h1 { color:#1756a9; font-size:32px; line-height:1.3;
     border-bottom:3px solid #5594e8; padding-bottom:8px; }
h2 { color:#773db5; font-size:26px; margin-top:26px;
     border-bottom:1px solid #d4b7f2; }
h3 { color:#00856a; font-size:22px; }
h4, h5, h6 { color:#bf6517; }
strong { color:#174fa0; }
em { color:#a13b83; }

blockquote {
    margin:12px 0; padding:8px 14px;
    background:#eaf3ff; color:#31547c;
    border-left:4px solid #4385d6;
}

li { margin-bottom:5px; }
li::marker { color:#df8a20; }

code, pre { font-family: Consolas, monospace; font-size:13px; }
code { color:#a12d70; background:#f9eafa; padding:2px 4px; border-radius:3px; }
pre  { white-space:pre-wrap; overflow-wrap:anywhere;
       background:#f0f4fa; color:#23416b;
       border-left:4px solid #5485c6; padding:12px;
       border-radius:4px; line-height:1.4; }
pre code { background:transparent; color:inherit; }

table { width:100%; border-collapse:collapse; font-size:15px; }
th { background:#3973bd; color:white; }
th, td { border:1px solid #a7bbd8; padding:7px; text-align:left; }
tr:nth-child(even) td { background:#f0f6ff; }

hr { border:0; border-top:2px dashed #b8c9e5; margin:22px 0; }

.page-break {
    page-break-after: always;
    break-after: page;
    border-top: 2px dashed #b8c9e5;
    margin: 30px 0;
}

/* Screen-only toolbar hint */
.print-hint {
    position: fixed; top: 0; left: 0; right: 0;
    background: #1756a9; color: white;
    padding: 10px; text-align: center;
    font-family: system-ui, sans-serif; font-size: 14px;
    z-index: 9999;
    box-shadow: 0 2px 8px #0003;
}
.print-hint button {
    margin-left: 12px; padding: 4px 12px;
    background: white; color: #1756a9;
    border: none; border-radius: 4px; cursor: pointer;
    font-weight: bold;
}

@media print {
    body { padding:0; background-color:#fffef8; }
    .paper {
        max-width: none; margin: 0;
        padding: 5px 10px 5px 35px;
        box-shadow: none;
    }
    h1, h2, h3, h4 { break-after: avoid; }
    blockquote, table { break-inside: avoid; }
    pre { break-inside: auto; }
    .print-hint, .page-break { display: none; }
}
"""


# WeasyPrint-only footer with page numbers (added at PDF time, not on screen)
WEASY_PDF_CSS = r"""
@page {
    @bottom-right {
        content: "Page " counter(page) " of " counter(pages);
        font-family: "Patrick Hand", sans-serif;
        font-size: 10pt;
        color: #7a8aa3;
    }
}
"""


# ---------------------------------------------------------------------------
# HTML generation
# ---------------------------------------------------------------------------
def md_to_html(md_path: Path, auto_print: bool = False) -> Path:
    """Convert Markdown → styled HTML. If auto_print=True, the page
    opens the browser print dialog automatically."""
    source = md_path.read_text(encoding="utf-8")

    content = markdown.markdown(
        source,
        extensions=["fenced_code", "tables", "toc", "sane_lists"],
    )

    title = html.escape(md_path.stem)

    auto_print_js = (
        "window.addEventListener('load', () => "
        "setTimeout(() => window.print(), 800));"
        if auto_print else ""
    )

    document = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Patrick+Hand&display=swap"
      rel="stylesheet">

<style>
{CSS}
</style>
</head>
<body>

<div class="print-hint">
    Press <b>Ctrl + P</b> → <b>Save as PDF</b> → enable <b>Background graphics</b>.
    <button onclick="window.print()">Save as PDF</button>
</div>

<main class="paper">
{content}
</main>

<script>
{auto_print_js}
</script>
</body>
</html>
"""
    html_path = md_path.with_suffix(".html")
    html_path.write_text(document, encoding="utf-8")
    return html_path


# ---------------------------------------------------------------------------
# PDF engines
# ---------------------------------------------------------------------------
def html_to_pdf_weasy(html_path: Path, pdf_path: Path) -> Path:
    """WeasyPrint → best CSS support, real @page page numbers."""
    WeasyHTML(filename=str(html_path)).write_pdf(
        str(pdf_path),
        stylesheets=[__import__("weasyprint").CSS(string=WEASY_PDF_CSS)],
    )
    return pdf_path


def html_to_pdf_xhtml2pdf(html_path: Path, pdf_path: Path) -> Path:
    """xhtml2pdf → pure pip, no system dependencies.
    Note: does not support CSS `counter(page)`; use pdfkit/weasy
    for real page numbers, or rely on the browser print dialog."""
    with open(html_path, "rb") as src, open(pdf_path, "wb") as dst:
        result = xhtml2pdf_pisa.CreatePDF(src, dest=dst, encoding="utf-8")
    if result.err:
        raise RuntimeError("xhtml2pdf reported errors.")
    return pdf_path


def html_to_pdf_pdfkit(html_path: Path, pdf_path: Path) -> Path:
    """pdfkit → needs wkhtmltopdf binary installed."""
    options = {
        "enable-local-file-access": None,
        "print-media-type": None,
        "page-size": "A4",
        "margin-top": "14mm",
        "margin-bottom": "14mm",
        "margin-left": "12mm",
        "margin-right": "12mm",
        "footer-right": "Page [page] of [topage]",
        "footer-font-size": "9",
        "footer-spacing": "5",
    }
    pdfkit.from_file(str(html_path), str(pdf_path), options=options)
    return pdf_path


def html_to_pdf(html_path: Path) -> Path:
    """Pick whichever engine is installed. Raises if none is available."""
    pdf_path = html_path.with_suffix(".pdf")

    errors = []

    if HAS_WEASY:
        try:
            return html_to_pdf_weasy(html_path, pdf_path)
        except Exception as e:
            errors.append(f"WeasyPrint: {e}")

    if HAS_XHTML2PDF:
        try:
            return html_to_pdf_xhtml2pdf(html_path, pdf_path)
        except Exception as e:
            errors.append(f"xhtml2pdf: {e}")

    if HAS_PDFKIT:
        try:
            return html_to_pdf_pdfkit(html_path, pdf_path)
        except Exception as e:
            errors.append(f"pdfkit: {e}")

    raise RuntimeError(
        "No PDF engine available.\n"
        "Install one of:\n"
        "  pip install weasyprint     (best quality, real page numbers)\n"
        "  pip install xhtml2pdf      (pure Python, simplest)\n"
        "  pip install pdfkit         (also needs wkhtmltopdf)\n"
        + ("\nEarlier errors:\n" + "\n".join(errors) if errors else "")
    )


def available_engines() -> str:
    names = []
    if HAS_WEASY:      names.append("WeasyPrint")
    if HAS_XHTML2PDF:  names.append("xhtml2pdf")
    if HAS_PDFKIT:     names.append("pdfkit")
    return ", ".join(names) if names else "none (browser print only)"


# ---------------------------------------------------------------------------
# GUI
# ---------------------------------------------------------------------------
class ConverterGUI:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Markdown → HTML / PDF Converter")
        self.root.geometry("860x660")
        self.root.minsize(720, 540)

        self.queue = queue.Queue()
        self._build_widgets()
        self.root.after(100, self._poll_queue)

        # Log which engines are loaded
        self.log_line(f"PDF engines detected: {available_engines()}")

    def _build_widgets(self):
        pad = {"padx": 10, "pady": 6}

        # Path row
        path_frame = ttk.LabelFrame(self.root, text="Markdown file")
        path_frame.pack(fill="x", **pad)

        self.path_var = tk.StringVar()
        ttk.Entry(path_frame, textvariable=self.path_var).pack(
            side="left", fill="x", expand=True, padx=(8, 4), pady=8)
        ttk.Button(path_frame, text="Paste",
                   command=self.paste_path).pack(side="left", padx=4, pady=8)
        ttk.Button(path_frame, text="Browse…",
                   command=self.browse_path).pack(side="left",
                                                  padx=(4, 8), pady=8)

        # Options
        opt_frame = ttk.LabelFrame(self.root, text="Options")
        opt_frame.pack(fill="x", **pad)

        self.open_browser_var = tk.BooleanVar(value=True)
        self.auto_print_var   = tk.BooleanVar(value=False)
        self.auto_pdf_var     = tk.BooleanVar(value=True)

        ttk.Checkbutton(opt_frame, text="Open HTML in browser",
                        variable=self.open_browser_var).pack(
            side="left", padx=8, pady=8)
        ttk.Checkbutton(opt_frame, text="Auto-open print dialog",
                        variable=self.auto_print_var).pack(
            side="left", padx=8, pady=8)
        ttk.Checkbutton(opt_frame, text="Auto-export PDF",
                        variable=self.auto_pdf_var).pack(
            side="left", padx=8, pady=8)

        # Buttons
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(fill="x", **pad)
        self.convert_btn = ttk.Button(btn_frame, text="Convert",
                                      command=self.start_convert)
        self.convert_btn.pack(side="left", padx=4)
        ttk.Button(btn_frame, text="Clear log",
                   command=self.clear_log).pack(side="left", padx=4)
        ttk.Button(btn_frame, text="Quit",
                   command=self.root.destroy).pack(side="right", padx=4)

        # Progress
        self.progress = ttk.Progressbar(self.root, mode="indeterminate")
        self.progress.pack(fill="x", padx=10, pady=(0, 6))

        # Log
        log_frame = ttk.LabelFrame(self.root, text="Log")
        log_frame.pack(fill="both", expand=True, **pad)
        self.log = scrolledtext.ScrolledText(
            log_frame, wrap="word", height=18,
            font=("Consolas", 10), state="disabled")
        self.log.pack(fill="both", expand=True, padx=6, pady=6)

        # Status
        self.status_var = tk.StringVar(value="Ready.")
        ttk.Label(self.root, textvariable=self.status_var,
                  anchor="w").pack(fill="x", padx=10, pady=(0, 8))

    # -- helpers ---------------------------------------------------------
    def log_line(self, text):
        self.log.configure(state="normal")
        self.log.insert("end", text + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def clear_log(self):
        self.log.configure(state="normal")
        self.log.delete("1.0", "end")
        self.log.configure(state="disabled")

    def paste_path(self):
        try:
            text = self.root.clipboard_get()
        except tk.TclError:
            self.log_line("Clipboard is empty.")
            return
        text = text.strip().strip('"').strip("'")
        self.path_var.set(text)
        self.status_var.set("Path pasted from clipboard.")

    def browse_path(self):
        path = filedialog.askopenfilename(
            title="Select a Markdown file",
            filetypes=[("Markdown", "*.md *.markdown"),
                       ("All files", "*.*")])
        if path:
            self.path_var.set(path)

    # -- convert ---------------------------------------------------------
    def start_convert(self):
        raw = self.path_var.get().strip().strip('"').strip("'")
        if not raw:
            messagebox.showwarning("No path",
                                   "Please paste or browse for a "
                                   "Markdown file.")
            return
        md_path = Path(raw)
        if not md_path.is_absolute():
            md_path = Path.cwd() / md_path
        md_path = md_path.resolve()
        if not md_path.is_file():
            messagebox.showerror("Not found",
                                 f"Markdown file not found:\n{md_path}")
            return

        self.convert_btn.configure(state="disabled")
        self.progress.start(12)
        self.status_var.set("Converting…")

        threading.Thread(
            target=self._worker,
            args=(md_path,
                  self.open_browser_var.get(),
                  self.auto_print_var.get(),
                  self.auto_pdf_var.get()),
            daemon=True).start()

    def _worker(self, md_path, open_browser, auto_print, auto_pdf):
        try:
            self.queue.put(("log", f"Input : {md_path}"))
            html_path = md_to_html(md_path, auto_print=auto_print)
            self.queue.put(("log", f"HTML  : {html_path}"))

            if auto_pdf:
                try:
                    pdf_path = html_to_pdf(html_path)
                    self.queue.put(("log", f"PDF   : {pdf_path}"))
                except Exception as e:
                    self.queue.put(("log", f"PDF error: {e}"))
                    self.queue.put(("log",
                                    "Tip: press Ctrl+P in the browser "
                                    "to save as PDF manually."))

            if open_browser:
                webbrowser.open(html_path.as_uri())
                self.queue.put(("log", "Opened HTML in browser."))

            self.queue.put(("done", "Conversion finished."))
        except Exception as e:
            self.queue.put(("error", str(e)))

    def _poll_queue(self):
        try:
            while True:
                kind, payload = self.queue.get_nowait()
                if kind == "log":
                    self.log_line(payload)
                elif kind == "done":
                    self.progress.stop()
                    self.convert_btn.configure(state="normal")
                    self.status_var.set(payload)
                    self.log_line("Done.")
                elif kind == "error":
                    self.progress.stop()
                    self.convert_btn.configure(state="normal")
                    self.status_var.set("Error.")
                    self.log_line(f"ERROR: {payload}")
                    messagebox.showerror("Conversion error", payload)
        except queue.Empty:
            pass
        self.root.after(100, self._poll_queue)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def main():
    if len(sys.argv) >= 2:
        md_path = Path(sys.argv[1]).resolve()
        if not md_path.is_file():
            print(f"ERROR: not found: {md_path}")
            return
        print(f"PDF engines detected: {available_engines()}")
        html_path = md_to_html(md_path, auto_print=False)
        print(f"HTML created: {html_path}")
        try:
            pdf_path = html_to_pdf(html_path)
            print(f"PDF  created: {pdf_path}")
        except Exception as e:
            print(f"PDF conversion skipped: {e}")
        webbrowser.open(html_path.as_uri())
        return

    root = tk.Tk()
    try:
        root.call("tk", "scaling", 1.2)
    except tk.TclError:
        pass
    ConverterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()