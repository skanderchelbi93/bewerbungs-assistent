# Preparing an application

Do this for each job the user chose.

1. **Recheck the advert.** Open it again. If it is gone, mark the job `unavailable` and tell the user.
2. **Map the needs.** Write down the employer's 3 main needs and the strongest evidence for each from `profile.md`. If one need has no evidence, it is a gap: name it in the letter honestly or in the notes.
3. **Create the folder:** `applications/current/NN - Employer City - Role/` with:
   - `Lebenslauf_<First>_<Last>.pdf`
   - `Anschreiben_<First>_<Last>.pdf`
   - `Notizen - vor dem Senden pruefen.md`
   - `latex/`: `cv.tex`, `anschreiben.tex`, and the photo

   NN is a running number. Keep folder names free of special characters: write "und" for "&" and "ue" for "ü".
4. **Write the CV.** Copy `cv-base.tex` and replace only the Profil and Kernkompetenzen sections (see [rules.md](rules.md)). Start from [templates/latex/cv.tex](../templates/latex/cv.tex).
5. **Write the letter.** Start from [templates/latex/anschreiben.tex](../templates/latex/anschreiben.tex).
6. **Compile** inside `latex/`:

   ```
   pdflatex -interaction=nonstopmode -jobname=Lebenslauf_<First>_<Last> cv.tex
   pdflatex -interaction=nonstopmode -jobname=Anschreiben_<First>_<Last> anschreiben.tex
   ```

   Move the PDFs up one level and delete the `.aux` and `.log` files.

   **MiKTeX tips (Windows):**
   - Install the `cm-super` package if pdfTeX complains about font expansion.
   - moderncv needs `\name{First}{Last}` in the preamble.
   - A blank line inside a `\cventry` argument breaks compilation.
7. **Check the result.**
   - Count the pages: the CV must be 2 pages or fewer, the letter exactly 1.
   - Render the first page of each to an image and look at it: headline wrapping, overflow, anything that looks off.
8. **Write the notes file** (see rules.md).
9. **Record the job.**
   - Set `folder` on the job in `research/jobs.json` and rebuild or update the dashboard.
   - In the kit tracker, set `decision: prepared` and list the prepared files with their SHA-256 (see `kit/docs/TRACKER_SCHEMA.md`). Update through `kit/scripts/workspace.py update`.

Without LaTeX, produce DOCX or Markdown with the same content and the same rules.
