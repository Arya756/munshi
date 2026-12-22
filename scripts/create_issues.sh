#!/usr/bin/env bash
# Run once, inside your GitHub repo, after `gh auth login`.
set -euo pipefail
new() { gh issue create --title "$1" --body "$2"; }

new "1. Handwriting reading test" "Run eval/handwriting_test.py on 20 messy samples. Done when: WER and silently corrected words are recorded."
new "2. Answer sheet template" "Printable sheet with name/roll box and one box per question. Done when: a scan can be cropped by box."
new "3. Database schema" "Teachers, classes, students, exams, rubrics, submissions, marks, teacher edits. Done when: migrations run."
new "4. Teacher login and class access" "Done when: a teacher sees only their own classes."
new "5. Upload and answer mapping" "Upload scans, crop boxes, hide names from the model, resume from the failed sheet."
new "6. Rubric builder" "Split questions into 0.5/1 mark points with topic tags; best N / first N; teacher approves."
new "7. Transcription and marking" "Blind transcription, then a separate marking call with feedback per point. Save every result."
new "8. Flags" "Second check for unclear or crossed-out text; diagrams go to the teacher."
new "9. Review screen" "By question: crop, transcription, rubric ticks, full page view, re-mark one answer, approve."
new "10. Citations" "Compare RAG with full chapter context; keep the better one."
new "11. Feedback PDF and heatmap" "Per-student PDF with hints (English or simple Hindi) and class heatmap of weak topics."
new "12. Eval page" "Exact match, within 1 mark, total error, over/under marking, teacher time, cost and time."
