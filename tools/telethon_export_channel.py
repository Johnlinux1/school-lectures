#!/usr/bin/env python3
"""telethon_export_channel.py — Export Telegram channel using existing Telethon session.

Usage:
    /Users/sky/Desktop/antigravity/claude/mom/.venv/bin/python tools/telethon_export_channel.py [channel_id_or_link] [output_dir]

Defaults:
    channel: -1002743949962 (Medical Year-4)
    output_dir: exports/Medical_Year-4
"""

import os
import sys
import json
import asyncio
import re
from datetime import datetime
from telethon import TelegramClient
from telethon.tl.types import (
    MessageMediaPhoto,
    MessageMediaDocument,
    MessageMediaPoll,
    DocumentAttributeFilename,
    DocumentAttributeVideo,
    DocumentAttributeAudio
)

# Existing session and config paths
APP = os.path.join(os.path.expanduser("~"), "Library/Application Support/SkysSmallTalk")
CFG_PATH = os.path.join(APP, "config.json")
SESSION_PATH = os.path.join(APP, "smalltalk") if os.path.exists(os.path.join(APP, "smalltalk.session")) else os.path.join(os.path.expanduser("~"), "Desktop/antigravity/claude/mom/.session/sky")

# Subject and uni detection heuristics
SUBJECT_KEYWORDS = {
    "OG": ["og", "obs", "gyn", "obstetric", "gynaecol", "gynecol", "labour", "pregnancy", "caesarean", "aph", "pph", "preeclampsia"],
    "Paeds": ["paed", "pediatr", "neonat", "infant", "child", "immuniz", "kwashiorkor", "marasmus", "growth chart"],
    "Forensic": ["forensic", "autopsy", "postmortem", "inquest", "rigor mortis", "livor", "toxicology", "hanging", "drowning", "firearm", "wound", "asphyxia"],
    "Surgery": ["surg", "appendix", "appendic", "hernia", "gallbladder", "cholecyst", "burn", "fracture", "trauma", "bowel obstruct", "wound"],
    "Medicine": ["myocardial", "infarct", "hypertension", "diabetes", "stroke", "cirrhosis", "nephrotic", "asthma", "copd", "pneumonia", "ecg"],
    "CFH": ["cfh", "community", "epidemiology", "biostat", "vaccine", "surveillance"]
}

UNI_KEYWORDS = {
    "UM1": ["um1", "um 1", "first medical", "yangon general", "ygh"],
    "UM2": ["um2", "um 2", "second medical", "north okkalapa"],
    "UMMG": ["ummg", "mandalay"],
    "UMTG": ["umtg", "taunggyi"],
    "UMM": ["umm", "magway"]
}


def classify(text, filename=""):
    combined = (text + " " + filename).lower()
    detected_sub = []
    for sub, kws in SUBJECT_KEYWORDS.items():
        if any(kw in combined for kw in kws):
            detected_sub.append(sub)

    detected_uni = []
    for uni, kws in UNI_KEYWORDS.items():
        if any(kw in combined for kw in kws):
            detected_uni.append(uni)

    return detected_sub or ["Other"], detected_uni or ["All"]


async def export_channel(channel_target="-1002743949962", out_dir=None):
    if not os.path.exists(CFG_PATH):
        sys.exit(f"Config not found at {CFG_PATH}")
    if not os.path.exists(SESSION_PATH + ".session"):
        sys.exit(f"Session not found at {SESSION_PATH}.session")

    cfg = json.load(open(CFG_PATH))
    api_id = int(cfg["api_id"])
    api_hash = cfg["api_hash"]

    print(f"Connecting to Telegram with session: {SESSION_PATH}...")
    async with TelegramClient(SESSION_PATH, api_id, api_hash) as client:
        # Resolve target
        entity = None
        try:
            if isinstance(channel_target, str) and (channel_target.startswith("-100") or channel_target.lstrip("-").isdigit()):
                target_id = int(channel_target)
                entity = await client.get_entity(target_id)
            elif isinstance(channel_target, int):
                entity = await client.get_entity(channel_target)
            else:
                # Try direct get_entity first (works for usernames or invite links)
                try:
                    entity = await client.get_entity(channel_target)
                except Exception:
                    pass
                # If not found, fuzzy search dialog names
                if not entity:
                    target_lower = channel_target.lower()
                    async for d in client.iter_dialogs():
                        if target_lower in d.name.lower():
                            entity = d.entity
                            print(f"Matched dialog by name: '{d.name}' (id: {d.id})")
                            break
        except Exception as e:
            print(f"Error resolving target '{channel_target}': {e}")
            sys.exit(1)

        if not entity:
            sys.exit(f"Could not find channel matching: '{channel_target}'")

        channel_title = getattr(entity, "title", "Channel")
        clean_title = re.sub(r"[^\w\-_]", "_", channel_title).strip("_")
        if not out_dir:
            out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "exports", clean_title)
        os.makedirs(out_dir, exist_ok=True)
        print(f"Target resolved: {channel_title} (ID: {entity.id})")


        state_file = os.path.join(out_dir, "sync_state.json")
        result_json_path = os.path.join(out_dir, "result.json")
        last_id = 0
        existing_messages = []
        if os.path.exists(state_file) and os.path.exists(result_json_path):
            try:
                state = json.load(open(state_file))
                last_id = state.get("last_message_id", 0)
                existing_data = json.load(open(result_json_path))
                existing_messages = existing_data.get("messages", [])
                print(f"🔄 Existing export found: {len(existing_messages)} messages up to ID {last_id} ({state.get('last_message_date', '')[:10]})")
            except Exception as e:
                print(f"Warning reading state: {e}")

        total_msgs = (await client.get_messages(entity, limit=0)).total
        print(f"Total messages currently in channel: {total_msgs}")

        if last_id > 0:
            print(f"Checking for new updates since message ID {last_id}...")
            msg_iter = client.iter_messages(entity, min_id=last_id, reverse=True)
        else:
            print("Fetching all messages (oldest to newest)...")
            msg_iter = client.iter_messages(entity, reverse=True)

        new_messages = []
        files_manifest = []

        count = 0
        async for msg in msg_iter:
            count += 1
            if count % 200 == 0:
                print(f"  ... fetched {count} new messages")


            m_data = {
                "id": msg.id,
                "type": "message",
                "date": msg.date.isoformat() if msg.date else None,
                "text": msg.message or "",
                "views": getattr(msg, "views", None),
                "forwards": getattr(msg, "forwards", None),
                "reply_to": msg.reply_to.reply_to_msg_id if msg.reply_to else None,
                "poll": None,
                "photo": None,
                "file": None,
                "file_name": None,
                "file_size": None,
                "mime_type": None
            }

            # Polls
            if msg.media and isinstance(msg.media, MessageMediaPoll):
                poll = msg.media.poll
                results = msg.media.results
                answers = []
                correct_answers = []
                if results and results.results:
                    for r in results.results:
                        if getattr(r, "correct", False):
                            correct_answers.append(r.option)

                total_voters = results.total_voters if results else 0
                for a in poll.answers:
                    opt_voters = 0
                    if results and results.results:
                        for r in results.results:
                            if r.option == a.option:
                                opt_voters = r.voters
                                break
                    answers.append({
                        "text": a.text,
                        "voters": opt_voters,
                        "chosen": a.option in correct_answers
                    })

                m_data["poll"] = {
                    "question": poll.question,
                    "closed": poll.closed,
                    "total_voters": total_voters,
                    "answers": answers
                }

            # Photos
            elif msg.media and isinstance(msg.media, MessageMediaPhoto):
                photo = msg.media.photo
                if photo:
                    m_data["photo"] = f"photo_{photo.id}.jpg"
                    m_data["file_size"] = getattr(photo, "size", 0)

            # Documents / PDFs / Videos / Audios
            elif msg.media and isinstance(msg.media, MessageMediaDocument):
                doc = msg.media.document
                if doc:
                    fname = f"doc_{doc.id}"
                    for attr in doc.attributes:
                        if isinstance(attr, DocumentAttributeFilename):
                            fname = attr.file_name
                            break
                    m_data["file"] = f"files/{fname}"
                    m_data["file_name"] = fname
                    m_data["file_size"] = doc.size
                    m_data["mime_type"] = doc.mime_type
                    files_manifest.append({
                        "id": msg.id,
                        "date": msg.date.strftime("%Y-%m-%d") if msg.date else "",
                        "file_name": fname,
                        "size_mb": round(doc.size / (1024 * 1024), 2),
                        "mime": doc.mime_type,
                        "caption": (msg.message or "").replace("\n", " ")[:150]
                    })

            new_messages.append(m_data)

        if last_id > 0 and not new_messages:
            print(f"✅ Already completely up to date! No new messages since ID {last_id}.")
            return

        messages = existing_messages + new_messages
        print(f"Total messages after sync: {len(messages)} (newly fetched: {len(new_messages)})")

        last_msg = messages[-1] if messages else {}
        latest_id = last_msg.get("id", last_id)
        latest_date = last_msg.get("date", "")

        # Update sync_state.json
        state_payload = {
            "channel_id": entity.id,
            "channel_title": channel_title,
            "last_message_id": latest_id,
            "last_message_date": latest_date,
            "last_sync_timestamp": datetime.now().isoformat(),
            "total_messages": len(messages)
        }
        with open(state_file, "w", encoding="utf-8") as sf:
            json.dump(state_payload, sf, indent=2)
        print(f"✅ Sync state updated: {state_file} (last ID: {latest_id}, date: {latest_date[:10]})")

        # Export result.json (identical schema to Telegram Desktop export)
        export_payload = {
            "name": channel_title,
            "type": "channel",
            "id": entity.id,
            "messages": messages
        }

        json_out = os.path.join(out_dir, "result.json")
        with open(json_out, "w", encoding="utf-8") as f:
            json.dump(export_payload, f, ensure_ascii=False, indent=2)
        print(f"✅ Raw JSON export saved: {json_out} ({os.path.getsize(json_out) // 1024} KB)")

        # Rebuild full files manifest from all messages
        all_files_manifest = []
        for m in messages:
            if m.get("file_name"):
                all_files_manifest.append({
                    "id": m["id"],
                    "date": (m.get("date") or "")[:10],
                    "file_name": m["file_name"],
                    "size_mb": round((m.get("file_size") or 0) / (1024 * 1024), 2),
                    "mime": m.get("mime_type") or "",
                    "caption": (m.get("text") or "").replace("\n", " ")[:150]
                })

        csv_out = os.path.join(out_dir, "ATTACHMENTS_MANIFEST.csv")
        with open(csv_out, "w", encoding="utf-8") as f:
            f.write("id,date,file_name,size_mb,mime,subjects,unis,caption\n")
            for item in all_files_manifest:
                subs, unis = classify(item["caption"], item["file_name"])
                clean_name = item["file_name"].replace(",", "_").replace('"', "")
                clean_cap = item["caption"].replace(",", ";").replace('"', "").replace("\n", " ")
                f.write(f'{item["id"]},{item["date"]},"{clean_name}",{item["size_mb"]},{item["mime"]},"{";".join(subs)}","{";".join(unis)}","{clean_cap}"\n')
        print(f"✅ Attachments manifest saved: {csv_out} ({len(all_files_manifest)} documents/files)")


    # Run the cleaner script directly to generate Markdown batches
    cleaner_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clean_telegram_export.py")
    if os.path.exists(cleaner_path):
        print("\n🧹 Generating clean study batches...")
        import subprocess
        subprocess.run([sys.executable, cleaner_path, json_out, os.path.join(out_dir, "clean_study_batches")])


if __name__ == "__main__":
    ch = sys.argv[1] if len(sys.argv) > 1 else "-1002743949962"
    od = sys.argv[2] if len(sys.argv) > 2 else None
    asyncio.run(export_channel(ch, od))
