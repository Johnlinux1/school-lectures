#!/usr/bin/env python3
"""download_channel_media.py — Download media attachments for specific Year 4 study subjects.

Usage:
    /Users/sky/Desktop/antigravity/claude/mom/.venv/bin/python tools/download_channel_media.py [category] [options]

Categories:
    forensic    — Forensic Medicine (10 docs, ~18 MB) [DEFAULT / PRIORITY 1]
    obstetric   — Obstetric & Gynaecology (35 docs, ~409 MB) [PRIORITY 1]
    psm         — Preventive & Social Medicine (6 docs, ~2.2 MB) [PRIORITY 3]
    pediatric   — Child Health (17 docs, ~164 MB without big zip) [PRIORITY 2]
    osce        — Combined OSCE & clinical skills (9 docs, ~280 MB) [PRIORITY 4]
    all_needed  — All 4, 5, 6, 7, 8 subjects (~870 MB without big zip)

Options:
    --include-zip    Include large archives (e.g., 634 MB 17_documents.zip in pediatric)
    --photos         Also download photos (default: docs/PDFs only to save disk)
    --max-mb N       Skip individual files larger than N MB (default: 50 MB)
    --dry-run        List files and sizes that would be downloaded without downloading
"""

import os
import sys
import json
import asyncio
import shutil
import re
from telethon import TelegramClient

APP = os.path.join(os.path.expanduser("~"), "Library/Application Support/SkysSmallTalk")
CFG_PATH = os.path.join(APP, "config.json")
SESSION_PATH = os.path.join(APP, "smalltalk") if os.path.exists(os.path.join(APP, "smalltalk.session")) else os.path.join(os.path.expanduser("~"), "Desktop/antigravity/claude/mom/.session/sky")
CHANNEL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports", "Medical_Year-4")
RESULT_JSON = os.path.join(CHANNEL_DIR, "result.json")


def get_subject_category(m):
    txt = (m.get("text") or "").lower()
    fname = (m.get("file_name") or "").lower()
    comb = txt + " " + fname

    # Combined OSCE
    if "combined osce" in comb or "osce" in fname or ("osce" in txt and any(k in comb for k in ["station", "mock", "communication", "skill", "radiology osce", "cpr", "intubation", "mse"])):
        if "forensic" in comb:
            return "forensic"
        return "osce"

    # Forensic
    if any(k in comb for k in ["forensic", "autopsy", "ospe", "postmortem", "inquest", "rigor mortis", "toxicology", "firearm", "wound", "hanging", "drowning", "abortion", "rta", "sud", "psychiatry"]):
        return "forensic"

    # Obstetric
    if any(k in comb for k in ["obstetric", "o&g", "partograph", "labour", "pregnancy", "aph", "pph", "preeclampsia", "breech", "episiotomy", "caesarean", "og bedside", "dr kyi lae", "o skill"]):
        return "obstetric"
    # Word boundary 'og'
    if re.search(r"\bog\b", comb) or fname.startswith("og") or "og:" in comb:
        if "pathology" not in fname and "hearing" not in fname and "medicine" not in fname:
            return "obstetric"

    # Pediatric
    if any(k in comb for k in ["pediatric", "paed", "child", "neonat", "infant", "immuniz", "kwashiorkor", "marasmus", "jaundice"]):
        if "orthopaedic" not in fname:
            return "pediatric"

    # PSM
    if any(k in comb for k in ["psm", "sanitation", "level of prevention", "septic tank", "waste disposal", "air pollution", "excreta", "factors influencing health"]):
        return "psm"

    return "other"


async def main():
    if not os.path.exists(RESULT_JSON):
        sys.exit(f"No result.json found at {RESULT_JSON}. Run telethon_export_channel.py first.")

    target_category = "forensic"
    include_zip = "--include-zip" in sys.argv
    include_photos = "--photos" in sys.argv
    dry_run = "--dry-run" in sys.argv
    max_mb = 50.0

    for i, arg in enumerate(sys.argv[1:], 1):
        if arg in ["forensic", "obstetric", "pediatric", "psm", "osce", "all_needed"]:
            target_category = arg
        elif arg == "--max-mb" and i < len(sys.argv) - 1:
            try:
                max_mb = float(sys.argv[i + 1])
            except ValueError:
                pass

    categories_to_download = [target_category] if target_category != "all_needed" else ["forensic", "obstetric", "psm", "pediatric", "osce"]

    # Load result.json
    with open(RESULT_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    messages = data["messages"]
    channel_id = data.get("id", -1002743949962)

    # Filter messages
    to_download = []
    for m in messages:
        cat = get_subject_category(m)
        if cat in categories_to_download:
            fname = m.get("file_name")
            fsize = m.get("file_size") or 0
            is_zip = fname and fname.lower().endswith((".zip", ".rar", ".7z"))

            if fname:
                if is_zip and not include_zip:
                    continue
                size_mb = fsize / (1024 * 1024)
                if size_mb > max_mb:
                    continue
                to_download.append((cat, m, "file", fname, size_mb))

            elif include_photos and m.get("photo"):
                size_mb = fsize / (1024 * 1024)
                pname = f"photo_{m['id']}.jpg"
                to_download.append((cat, m, "photo", pname, size_mb))

    total_mb = sum(item[4] for item in to_download)
    print("=" * 65)
    print(f"📥 TARGET CATEGORIES: {', '.join(categories_to_download).upper()}")
    print(f"Files to download: {len(to_download)} | Total size: {total_mb:.2f} MB")
    print("=" * 65)

    # Check free disk space
    free_bytes = shutil.disk_usage("/")[2]
    free_gb = free_bytes / (1024 ** 3)
    print(f"Current disk free space: {free_gb:.1f} GB")

    if free_gb < 5.0:
        sys.exit("❌ Safety stop: Less than 5 GB free space on internal disk!")

    if dry_run:
        print("\n[DRY RUN] Files that would be downloaded:")
        for cat, m, mtype, name, sz in to_download:
            print(f"  [{cat:9}] #{m['id']} — {name} ({sz:.2f} MB)")
        return

    # Connect to Telegram
    cfg = json.load(open(CFG_PATH))
    async with TelegramClient(SESSION_PATH, int(cfg["api_id"]), cfg["api_hash"]) as client:
        entity = await client.get_entity(channel_id)

        for idx, (cat, m, mtype, name, sz) in enumerate(to_download, 1):
            out_folder = os.path.join(CHANNEL_DIR, "media", cat)
            os.makedirs(out_folder, exist_ok=True)
            out_file = os.path.join(out_folder, name)

            if os.path.exists(out_file) and os.path.getsize(out_file) > 0:
                print(f"[{idx}/{len(to_download)}] [ALREADY DOWNLOADED] {name} ({sz:.2f} MB)")
                continue

            print(f"[{idx}/{len(to_download)}] Downloading: {name} ({sz:.2f} MB)...", end="", flush=True)
            try:
                # Fetch original message
                msg_obj = await client.get_messages(entity, ids=m["id"])
                if msg_obj and msg_obj.media:
                    await client.download_media(msg_obj, file=out_file)
                    print(f" ✅ Done ({round(os.path.getsize(out_file)/1024/1024, 2)} MB)")
                else:
                    print(" ❌ No media found on message")
            except Exception as e:
                print(f" ❌ Error: {e}")

    print("\n✅ Download finished! Files saved in:")
    print(f"   {os.path.join(CHANNEL_DIR, 'media')}")


if __name__ == "__main__":
    asyncio.run(main())
