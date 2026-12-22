# Munshi

**Munshi is an AI assistant built to help school teachers check handwritten answer sheets faster, more fairly, and with much better feedback for students.**

Every exam season, teachers end up buried under stacks of handwritten answer sheets. Reading every page, checking every point, calculating totals, and writing helpful comments takes hours of exhausting work. Munshi steps in to handle the heavy, repetitive parts of checking papers, so teachers can focus on teaching and guiding their students.

> **The golden rule of Munshi:** AI suggests, and the teacher decides. No mark, comment, or report ever reaches a student without the teacher's final approval.

---

## What Problem Is It Solving?

Checking handwritten papers by hand does not just tire teachers out. It creates real learning gaps in the classroom:

* **Feedback arrives far too late:** Because grading takes days, students usually get their checked sheets back long after the class has already moved on to a new chapter. By then, they have forgotten what they wrote and miss the chance to fix their mistakes.
* **A mark alone does not teach anything:** When teachers are short on time, feedback is often just a red tick, a cross, and a number. Students see *how much* they scored, but they do not understand *why* they lost marks or what the right concept actually is.
* **Marking can become inconsistent:** Two different teachers might grade the exact same answer differently. Even the same teacher can mark more strictly on paper #40 than on paper #5 simply because they are tired.
* **Class-wide weak spots stay hidden:** When checking papers one by one, it is hard to step back and see the big picture. Teachers cannot easily tell which specific sub-topics most of the class misunderstood.
* **No time for personal practice:** Every student struggles with different concepts, yet teachers rarely have the time to create custom practice questions tailored to each student's individual gaps.

---

## Who Is This For?

Munshi is designed around the real day-to-day workflow of a school classroom, starting with **Class 8 Science** chapter tests:

* **For Teachers:** Munshi is built for teachers who want to cut down their checking time without losing control over grading quality. Teachers log in to their own private workspace (seeing only their own classes), approve the marking rules, review AI suggestions, and get a clear view of what to reteach next.
* **For Students:** Students do not need a phone, an app, or a login. They simply write their exam on the printed Munshi answer sheet just like a regular test. Once the teacher approves the results, each student receives a clean, printable PDF that explains their mistakes and gives them targeted practice.

---

## How Munshi Works (Full Flow)

![Munshi Full Flow](./docs/flow_diagram.png)

---

## The Proposed Solution

Munshi turns a slow, manual checking process into a clear, **human-in-the-loop** workflow where every step is transparent and editable:

1. **Easy Exam Setup:** The teacher uploads the question paper, the marking scheme, and the relevant textbook chapter. Munshi then generates a printable **Munshi answer sheet** that has a dedicated box for the student's name and roll number, plus one fixed box for each question.
2. **Teacher-Approved Rubric:** Before any paper is checked, Munshi breaks every question down into clear **0.5 or 1 mark points**, each tagged with its exact topic. For choice-based questions (like "attempt any 3 of 5"), the teacher chooses whether to count the **"best N"** or **"first N"** answers. The teacher can edit anything and must approve the rubric before grading begins.
3. **Fair, Blind Mapping and Reading:** After the test, the teacher scans and uploads the sheets. Because of the fixed boxes on the sheet, Munshi accurately links every handwritten answer to the right student and question while keeping **student names hidden from the AI** to prevent bias. A vision model then reads the handwriting *without* seeing the answer key, so it writes down exactly what the student wrote instead of silently fixing their mistakes.
4. **Point-by-Point Marking with Textbook Citations:** Munshi checks each transcribed answer against the approved rubric points and drafts clear feedback for every point. Whenever a student makes a factual or concept mistake, Munshi attaches a **direct citation from the textbook chapter** so the student knows exactly where to revise.
5. **Smart Flagging for Tricky Answers:** If handwriting is messy, unclear, or crossed out, Munshi runs a second check and flags it for the teacher's attention. Any answer that includes a **diagram** is sent straight to the teacher to grade manually.
6. **Fast Side-by-Side Review and Easy Fixes:** Teachers review answers question by question, seeing the **cropped handwritten answer**, the **AI transcription**, and the **rubric checklist** side by side. Simply ticking or unticking a rubric point updates the total mark and feedback right away without needing another AI call. If a crop cut something off or a word was misread, the teacher can open the full scanned page, fix the crop or text, and re-mark just that single answer.
7. **Useful Feedback for Everyone:** Once the teacher gives final approval, Munshi generates two things:
   * **For each student:** A printable PDF showing their marks, point-by-point feedback, textbook references, and custom practice questions with hints, available in **English** or **simple Hindi with English science terms**.
   * **For the teacher:** A visual **class heatmap** that highlights the weakest topics across the entire class, making it easy to plan the next revision session.