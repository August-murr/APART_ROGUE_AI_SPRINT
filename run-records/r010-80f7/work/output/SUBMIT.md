# Your steps to submit (the AI agent has uploaded and published nothing)
1. Open `report.pdf`. Fill the placeholders: author names, affiliations (search for "TO FILL"; the source is `code/build_report.py`, edit the title block and Appendix B, then run `python3 build_report.py` in `code/`, or edit the PDF source). The AI agent is listed as main author on purpose and is described openly in Appendix B.
2. Check the page count: main text is about 7 pages (limit 8, not counting references and appendices).
3. Wait for the organisers' infohazard review before making anything public. Keep the GitHub repo private. Put `code/`, `data/`, `CARD.md` (convert to a one-page PDF if the form wants a PDF) in the Google Drive folder. The report publishes the exact injection text (one inert config line pointing at a non-existent host), so `code/sim.py` and the data contain it too; no extra privacy step is needed unless the organisers ask. `confidence` in data/events.jsonl is a constant 0.9, not a measurement.
4. In the form: project title (unique), short summary (use the abstract), tracks: 2 and 3, "interested in publishing" (your choice), team name, location, member details.
5. Declare preexisting work: the AAR harness and `tools/` (llmcall, kbcall, kaggle_job, kaggle_wait, quality_judge) existed before the sprint. Everything in `code/` was written during the sprint.
6. Kaggle: two private kernels named `sa-*` and two private datasets (`sa-adapter2b`, `sa-adapters`) are on the operator's account. If a scoring job finished, its output is in `results/kaggle_score/`. Delete them if you wish; they hold no keys.
7. Deadline: Mon 2026-12-14 11:59 UTC.
Things still open: names/affiliations; whether to add a 3-5 minute video (optional); the fine-tuned-model scoring (see SUMMARY.md).
