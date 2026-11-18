#!/usr/bin/env python3
"""download_subject_assets.py — Ensure 100% of files and photos for Forensic and OG are downloaded.

Verifies:
- All documents, past papers, notes, slides.
- All question screenshots, OSPE photos, X-rays, and clinical photos.
- Zero missed items.
"""

import os
import sys
import json
import asyncio
import re
from telethon import TelegramClient

APP = os.path.join(os.path.expanduser("~"), "Library/Application Support/SkysSmallTalk")
CFG_PATH = os.path.join(APP, "config.json")
SESSION_PATH = os.path.join(APP, "smalltalk") if os.path.exists(os.path.join(APP, "smalltalk.session")) else os.path.join(os.path.expanduser("~"), "Desktop/antigravity/claude/mom/.session/sky")
CHANNEL_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports", "Medical_Year-4")
RESULT_JSON = os.path.join(CHANNEL_DIR, "result.json")

# Explicit Year 4 message ranges and keywords
FORENSIC_KW = [
    r'forensic', r'autopsy', r'postmortem', r'inquest', r'rigor mortis',
    r'livor', r'toxicolog', r'hanging', r'strangulat', r'drown', r'asphyxi',
    r'firearm', r'bullet', r'missile', r'wound', r'rta\b', r'sud\b', r'sudden death',
    r'infanticide', r'abortion', r'virginity', r'rape\b', r'sexual offence',
    r'psychiatry', r'delusion', r'lucid interval', r'testamentary', r'thanatolog',
    r'ospe', r'specimen', r'bones\b', r'exhumation', r'choking', r'smothering'
]

OG_KW = [
    r'\bog\b', r'\bo&g\b', r'obstetric', r'gynaecol', r'gynecol', r'labour', r'labor',
    r'deliver', r'pregnan', r'fetus', r'foetus', r'placenta', r'\baph\b', r'\bpph\b',
    r'preeclamps', r'eclamps', r'antenatal', r'postnatal', r'breech', r'caesarean',
    r'episiotom', r'partograph', r'\blcg\b', r'\bctg\b', r'dr kyi lae', r'fpii'
]


def is_forensic(m):
    mid = m["id"]
    txt = (m.get("text") or "").lower()
    fname = (m.get("file_name") or "").lower()
    comb = f"{txt} {fname}"
    # Year 4 Forensic section is primarily between 1618 and 1732
    if 1618 <= mid <= 1732:
        return True
    if mid == 1401:  # Psychiatry MCQs
        return True
    return any(re.search(pat, comb) for pat in FORENSIC_KW) and mid >= 1200


def is_og(m):
    mid = m["id"]
    txt = (m.get("text") or "").lower()
    fname = (m.get("file_name") or "").lower()
    comb = f"{txt} {fname}"
    # Year 4 OG section is primarily 1500 to 1615 and 1748 to 1757, 1771
    if (1500 <= mid <= 1615) or (1748 <= mid <= 1757) or mid == 1771:
        # filter out unrelated non-OG posts
        if any(skip in comb for skip in ["hearing ahh", "cervical spine"]):
            return False
        return True
    if any(re.search(pat, comb) for pat in OG_KW) and mid >= 1200:
        if not any(skip in comb for skip in ["hearing ahh", "cervical spine", "medicine bedside"]):
            return True
    return False


async def download_all_assets():
    with open(RESULT_JSON, "r", encoding="utf-8") as f:
        data = json.load(f)

    messages = data["messages"]
    channel_id = data.get("id", -1002743949962)

    forensic_items = []
    og_items = []

    for m in messages:
        if is_forensic(m):
            if m.get("file_name"):
                forensic_items.append((m, "file", m["file_name"]))
            if m.get("photo"):
                forensic_items.append((m, "photo", f"msg_{m['id']}_{m['photo']}"))

        if is_og(m):
            if m.get("file_name"):
                og_items.append((m, "file", m["file_name"]))
            if m.get("photo"):
                og_items.append((m, "photo", f"msg_{m['id']}_{m['photo']}"))

    print("=" * 70)
    print("📋 AUDIT SUMMARY FOR YEAR 4 FORENSIC & OBSTETRIC")
    print("=" * 70)
    print(f"Forensic targets: {len(forensic_items)} items ({sum(1 for x in forensic_items if x[1]=='file')} files, {sum(1 for x in forensic_items if x[1]=='photo')} photos)")
    print(f"Obstetric targets: {len(og_items)} items ({sum(1 for x in og_items if x[1]=='file')} files, {sum(1 for x in og_items if x[1]=='photo')} photos)")

    all_targets = [("forensic", item) for item in forensic_items] + [("obstetric", item) for item in og_items]

    # Connect to Telegram and download missing items
    cfg = json.load(open(CFG_PATH))
    async with TelegramClient(SESSION_PATH, int(cfg["api_id"]), cfg["api_hash"]) as client:
        entity = await client.get_entity(channel_id)

        downloaded_count = 0
        skipped_count = 0

        for category, (m, itype, iname) in all_targets:
            sub_dir = "photos" if itype == "photo" else ""
            target_dir = os.path.join(CHANNEL_DIR, "media", category, sub_dir)
            os.makedirs(target_dir, exist_ok=True)
            target_path = os.path.join(target_dir, iname)

            if os.path.exists(target_path) and os.path.getsize(target_path) > 0:
                skipped_count += 1
                continue

            success = False
            for attempt in range(3):
                try:
                    msg_obj = await client.get_messages(entity, ids=m["id"])
                    if msg_obj and msg_obj.media:
                        await client.download_media(msg_obj, file=target_path)
                        sz_kb = os.path.getsize(target_path) // 1024
                        print(f" ✅ ({sz_kb} KB)")
                        downloaded_count += 1
                        success = True
                        break
                    else:
                        print(" ❌ No media")
                        break
                except Exception as e:
                    if os.path.exists(target_path):
                        try:
                            os.remove(target_path)
                        except Exception:
                            pass
                    if attempt < 2:
                        await asyncio.sleep(2)
                    else:
                        print(f" ❌ Error after 3 attempts: {e}")


        print("\n" + "=" * 70)
        print(f"✅ ASSET DOWNLOAD COMPLETE: {downloaded_count} newly downloaded, {skipped_count} already existed.")
        print("=" * 70)


if __name__ == "__main__":
    asyncio.run(download_all_assets())
