# Munshi PRD

## Problem statement

Teachers spend many hours checking handwritten answer sheets by hand. Because of this:

- Students get feedback late, often after the class has moved on.
- Feedback is usually just a mark, so students don’t learn *why* they were wrong.
- Marks for similar answers can differ between teachers, or with the same teacher when tired.
- Teachers can’t easily see which topics the whole class is weak in.
- There is rarely time to give each student practice for their own gaps.

## Proposed solution

Munshi is an AI assistant that helps teachers check answer sheets. AI suggests, and the teacher decides. No mark or feedback goes out without teacher approval.

### How it works

1. **Set up:** the teacher uploads the question paper, marking scheme and textbook chapter, and prints the Munshi answer sheet. It has a name and roll number box and one box per question.
2. **Approve the rubric:** AI splits each question into points worth 0.5 or 1 mark, each with a topic tag. For choice questions, the teacher picks “best N” or “first N”, then approves the rubric.
3. **Upload and map:** the teacher uploads the scans. The fixed boxes link each answer to a student and question, and names are hidden from the model.
4. **Transcribe:** a vision model reads the handwriting without seeing the answer key, so it doesn’t silently correct mistakes.
5. **Mark:** AI ticks the rubric points each answer meets and writes feedback for each point. Concept and factual errors get a textbook citation.
6. **hFlag:** unclear or crossed-out text gets a second check, then goes to the teacher. Diagrams go straight to the teacher.
7. **Review by question:** the teacher sees the answer crop, transcription and rubric points side by side. Ticking a point updates the mark and feedback without another AI call.
8. **Fix errors:** the teacher can open the full page, correct a crop or transcription and re-mark just that answer.
9. **Share:** after approval, each student gets a printable PDF with feedback and practice questions with hints, in English or simple Hindi with English science terms. The teacher gets a class heatmap of weak topics.

### First version

- **In scope:** Class 8 Science, one chapter test, written answers in English on the Munshi answer sheet.
- **Out of scope:** free-form answer sheets, Hindi answers, diagram marking, voice, mobile app, knowledge graphs and automatic prompt tuning.
- **Users and access:** teachers log in and see only their own classes. Students don’t log in.
- **First milestone:** one question type, from upload to teacher approval. Then add citations, PDFs and the heatmap.

### After marking works

- Top three class mistakes, with a reteaching tip.
- Teacher calibration using the first 5 marked sheets, kept out of the accuracy test.
- Grouping similar answers so they can be reviewed together.

### Tech stack

- **Frontend:** Next.js
- **Backend:** FastAPI with a Redis queue. A failed upload resumes from the failed sheet, not the whole batch.
- **AI workflow:** LangGraph with a vision-capable LLM
- **Data:** PostgreSQL with pgvector for marks, rubrics, teacher edits and search, plus object storage for scans
- **Citations:** compare RAG with passing the full chapter to the model, and keep whichever cites better
- **Deployment:** Docker

### How we measure success

A small eval page compares AI results with a teacher’s on answers never used for tuning. These are targets, to be reviewed after the first test run.

- Exact match on at least 90% of 1–2 mark questions.
- Within 1 mark on at least 90% of 3–5 mark questions.
- Total paper score error under 5%.
- Transcription, citations and marking are checked separately, to show what broke.
- Also track over-marking, under-marking and how often two teachers agree.
- Every citation supports the error it is attached to.
- Total teacher time, including upload and review, is less than half of manual checking.
- Cost and time per answer sheet are tracked, with a cost limit set after the first test run.

### Main risks

- **Messy handwriting:** before building, test reading on 20 varied, messy answers.
- **Wrong marks:** flags and teacher approval.
- **Fixed template:** schools must use the Munshi answer sheet in version 1.
- **Student privacy:** use made-up sheets for the demo. A real school pilot needs consent and data deletion rules first.
