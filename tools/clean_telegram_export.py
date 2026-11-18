#!/usr/bin/env python3
"""clean_telegram_export.py — Convert Telegram Desktop JSON chat export into clean Markdown for Claude.

Usage:
    python3 tools/clean_telegram_export.py <path/to/result.json or ChatExport_dir> [output_dir]

Features:
    - Strips 85%+ metadata bloat (timestamps, raw IDs, edit logs).
    - Extracts Polls / MCQs with options, vote counts, and answers.
    - Preserves photo & file attachments (PDFs, docs, images).
    - Detects exam questions (MCQs, SBAs, SAQs, SEQs, clinical vignettes).
    - Splits into digestible batches (~50 questions each) so Claude can read them without context overflow.
    - Generates an INDEX.md summary of the export.
"""

import os
import sys
import json
import re
from datetime import datetime

# Medical subject heuristics
SUBJECT_PATTERNS = {
    "OG": [r"\bog\b", r"obstetric", r"gynaecol", r"gynecol", r"labour", r"pregnancy", r"caesarean", r"aph\b", r"pph\b", r"preeclampsia"],
    "Paeds": [r"paed", r"pediatr", r"neonat", r"infant", r"child", r"immuniz", r"kwashiorkor", r"marasmus"],
    "Forensic": [r"forensic", r"autopsy", r"postmortem", r"inquest", r"rigor mortis", r"livor", r"toxicology", r"hanging", r"drowning", r"firearm"],
    "Surgery": [r"surg", r"appendix", r"appendic", r"hernia", r"gallbladder", r"cholecyst", r"burn", r"fracture", r"trauma", r"bowel obstruct"],
    "Medicine": [r"myocardial", r"infarct", r"hypertension", r"diabetes", r"stroke", r"cirrhosis", r"nephrotic", r"asthma", r"copd", r"pneumonia"],
    "Imaging": [r"x-ray", r"xray", r"ct scan", r"mri", r"ultrasound", r"radiograph", r"opacity", r"hyperdense"]
}

EXAM_PATTERNS = [
    r"\bmcq\b", r"\bsba\b", r"\bsaq\b", r"\bseq\b", r"\bosce\b", r"\bospe\b",
    r"question", r"q\s*[\d\.\:]", r"ans:", r"answer:", r"correct answer",
    r"past paper", r"which of the following", r"true regarding", r"false regarding",
    r"all of the following except", r"most appropriate", r"most likely"
]


def extract_text(text_field):
    """Telegram export 'text' can be a str or a list of str / dict entities."""
    if isinstance(text_field, str):
        return text_field.strip()
    if isinstance(text_field, list):
        out = []
        for part in text_field:
            if isinstance(part, str):
                out.append(part)
            elif isinstance(part, dict):
                t = part.get("text", "")
                entity_type = part.get("type", "")
                if entity_type == "bold":
                    out.append(f"**{t}**")
                elif entity_type == "italic":
                    out.append(f"*{t}*")
                elif entity_type == "code":
                    out.append(f"`{t}`")
                elif entity_type == "link":
                    href = part.get("href", "")
                    out.append(f"[{t}]({href})" if href else t)
                else:
                    out.append(t)
        return "".join(out).strip()
    return ""


def detect_subjects(text):
    text_lower = text.lower()
    matched = []
    for subj, patterns in SUBJECT_PATTERNS.items():
        for pat in patterns:
            if re.search(pat, text_lower):
                matched.append(subj)
                break
    return matched or ["General"]


def is_likely_question(text, poll_data=None):
    if poll_data:
        return True
    text_lower = text.lower()
    for pat in EXAM_PATTERNS:
        if re.search(pat, text_lower):
            return True
    if "?" in text and len(text.split()) > 4:
        return True
    return False


def format_poll(poll):
    lines = []
    q = poll.get("question", "Poll")
    lines.append(f"**[POLL / MCQ] {q}**\n")
    answers = poll.get("answers", [])
    total_voters = poll.get("total_voters", 0)
    for i, ans in enumerate(answers, 1):
        txt = ans.get("text", "")
        voters = ans.get("voters", 0)
        pct = f"({voters * 100 // total_voters}%)" if total_voters > 0 else ""
        correct = " ✅ (Correct)" if ans.get("chosen") or ans.get("correct") else ""
        lines.append(f"  - {chr(64 + i)}. {txt} {pct}{correct}")
    if total_voters:
        lines.append(f"\n*Total voters: {total_voters}*")
    return "\n".join(lines)


def process_export(json_path, out_dir=None):
    if os.path.isdir(json_path):
        candidate = os.path.join(json_path, "result.json")
        if os.path.exists(candidate):
            json_path = candidate
        else:
            sys.exit(f"Error: No result.json found in directory '{json_path}'")

    if not os.path.exists(json_path):
        sys.exit(f"Error: File not found: '{json_path}'")

    if not out_dir:
        out_dir = os.path.join(os.path.dirname(json_path), "clean_study_batches")
    os.makedirs(out_dir, exist_ok=True)

    print(f"📖 Loading: {json_path}")
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    channel_name = data.get("name", "Telegram Channel")
    raw_messages = data.get("messages", [])
    print(f"Found {len(raw_messages)} messages in channel '{channel_name}'. Filtering and cleaning...")

    cleaned = []
    poll_count = 0
    question_count = 0
    file_count = 0
    photo_count = 0

    for msg in raw_messages:
        # Skip service messages
        if msg.get("type") != "message":
            continue

        mid = msg.get("id")
        date_str = msg.get("date", "")[:10]  # YYYY-MM-DD
        text = extract_text(msg.get("text", ""))
        poll = msg.get("poll")
        photo = msg.get("photo")
        file_path = msg.get("file")
        mime = msg.get("mime_type", "")

        if poll:
            poll_count += 1
        if photo:
            photo_count += 1
        if file_path:
            file_count += 1

        is_q = is_likely_question(text, poll)
        if is_q:
            question_count += 1

        # Skip empty posts with no text, poll, photo or file
        if not text and not poll and not photo and not file_path:
            continue

        subjects = detect_subjects(text + " " + (poll.get("question", "") if poll else ""))

        cleaned.append({
            "id": mid,
            "date": date_str,
            "text": text,
            "poll": poll,
            "photo": photo,
            "file": file_path,
            "mime": mime,
            "is_question": is_q,
            "subjects": subjects
        })

    print(f"Cleaned messages: {len(cleaned)}")
    print(f" - Questions / Polls: {question_count} (Polls: {poll_count})")
    print(f" - Photos: {photo_count}")
    print(f" - Documents / Files: {file_count}")

    # Write Master Clean File
    master_path = os.path.join(out_dir, "ALL_MESSAGES_CLEAN.md")
    with open(master_path, "w", encoding="utf-8") as mf:
        mf.write(f"# {channel_name} — Clean Export\n\n")
        mf.write(f"*Cleaned on {datetime.now().strftime('%Y-%m-%d %H:%M')}. Total items: {len(cleaned)}*\n\n---\n\n")

        for item in cleaned:
            tags = " ".join([f"`#{s}`" for s in item["subjects"]])
            q_flag = " 🎯 **[EXAM/QUESTION]**" if item["is_question"] else ""
            mf.write(f"### Post #{item['id']} ({item['date']}) {tags}{q_flag}\n\n")

            if item["poll"]:
                mf.write(format_poll(item["poll"]) + "\n\n")
            if item["text"]:
                mf.write(item["text"] + "\n\n")
            if item["photo"]:
                mf.write(f"📷 *[Photo attached: {item['photo']}]*\n\n")
            if item["file"]:
                mf.write(f"📄 *[File attached: {item['file']} ({item['mime']})]*\n\n")
            mf.write("---\n\n")

    # Generate Question-Only Batches for Claude (~50 questions per batch)
    questions_only = [item for item in cleaned if item["is_question"]]
    batch_size = 50
    num_batches = (len(questions_only) + batch_size - 1) // batch_size if questions_only else 0

    batch_manifest = []
    for b_idx in range(num_batches):
        b_items = questions_only[b_idx * batch_size : (b_idx + 1) * batch_size]
        batch_filename = f"batch_{b_idx + 1:02d}.md"
        batch_path = os.path.join(out_dir, batch_filename)

        with open(batch_path, "w", encoding="utf-8") as bf:
            bf.write(f"# {channel_name} — Exam Question Batch {b_idx + 1}/{num_batches}\n\n")
            bf.write(f"*Items {b_idx * batch_size + 1} to {min((b_idx + 1) * batch_size, len(questions_only))} of {len(questions_only)}*\n\n")
            bf.write("> **Instructions for Claude Coach:**\n")
            bf.write("> 1. Review each question below.\n")
            bf.write("> 2. Identify repeating high-yield topics, common traps, and key facts.\n")
            bf.write("> 3. Map them to the relevant Year 4 study module (OG, Paeds, Surgery, Medicine, Forensic).\n")
            bf.write("> 4. Output the high-yield summaries to Sky's study plan.\n\n---\n\n")

            for item in b_items:
                tags = " ".join([f"`#{s}`" for s in item["subjects"]])
                bf.write(f"### Q#{item['id']} ({item['date']}) {tags}\n\n")
                if item["poll"]:
                    bf.write(format_poll(item["poll"]) + "\n\n")
                if item["text"]:
                    bf.write(item["text"] + "\n\n")
                if item["photo"]:
                    bf.write(f"📷 *[Photo attachment: {item['photo']}]*\n\n")
                if item["file"]:
                    bf.write(f"📄 *[File: {item['file']}]*\n\n")
                bf.write("---\n\n")

        batch_manifest.append((batch_filename, len(b_items)))

    # Write INDEX.md
    index_path = os.path.join(out_dir, "INDEX.md")
    with open(index_path, "w", encoding="utf-8") as inf:
        inf.write(f"# 📋 Telegram Channel Index — {channel_name}\n\n")
        inf.write(f"- **Generated:** {datetime.now().strftime('%Y-%m-%d %I:%M %p')}\n")
        inf.write(f"- **Total Messages:** {len(cleaned)}\n")
        inf.write(f"- **Exam Questions / MCQs:** {len(questions_only)}\n")
        inf.write(f"- **Polls:** {poll_count}\n")
        inf.write(f"- **Photo Attachments:** {photo_count}\n")
        inf.write(f"- **Document Attachments:** {file_count}\n\n")

        inf.write("## 📦 Claude Study Batches\n\n")
        if batch_manifest:
            for bname, count in batch_manifest:
                inf.write(f"- [`{bname}`]({bname}): {count} questions\n")
        else:
            inf.write("*(No question-specific posts detected)*\n")

        inf.write("\n## 📚 Master Clean File\n\n")
        inf.write(f"- [`ALL_MESSAGES_CLEAN.md`](ALL_MESSAGES_CLEAN.md) ({os.path.getsize(master_path) // 1024} KB)\n")

    print("\n✅ Processing Complete!")
    print(f"Output folder: {out_dir}")
    print(f"  - Master clean file: {master_path} ({os.path.getsize(master_path) // 1024} KB)")
    if num_batches > 0:
        print(f"  - Generated {num_batches} question batches for Claude coach")
    print(f"  - Index summary: {index_path}")


if __name__ == "__main__":
    target = None
    out = None

    if len(sys.argv) > 1:
        target = sys.argv[1]
        if len(sys.argv) > 2:
            out = sys.argv[2]
    else:
        # Auto-detect newest ChatExport folder in ~/Downloads or ~/Desktop
        candidates = []
        for search_dir in [os.path.expanduser("~/Downloads"), os.path.expanduser("~/Desktop")]:
            if os.path.exists(search_dir):
                for entry in os.scandir(search_dir):
                    if entry.is_dir() and entry.name.startswith("ChatExport"):
                        json_file = os.path.join(entry.path, "result.json")
                        if os.path.exists(json_file):
                            candidates.append((entry.stat().st_mtime, entry.path))
        if candidates:
            candidates.sort(reverse=True)
            target = candidates[0][1]
            print(f"🔍 Auto-detected latest export: {target}")
        else:
            print("Usage: python3 tools/clean_telegram_export.py <result.json or ChatExport_dir> [output_dir]")
            print("\nHint: Export from Telegram Desktop (Format: Machine-readable JSON), then run this command.")
            sys.exit(1)

    process_export(target, out)

