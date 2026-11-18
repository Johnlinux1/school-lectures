#!/usr/bin/env python3
"""Build OG-SBA-NN-*.md from the master OG-SBA-block.md. One BLOCKS entry per block.
Run:  python3 build-sba.py [NN ...]   (no args = all). Then ./check.sh."""
import re, sys, pathlib
HERE = pathlib.Path(__file__).parent
master = (HERE / "OG-SBA-block.md").read_text()
TPL = master[master.index("```\n") + 4 : master.rindex("```")]
MVER = re.search(r"\*\*Version:\*\* (v\d+)", master).group(1)

# ONE source of truth for pages: his contents photos (IMG_6744/6745 in ~/Downloads, 11 Nov).
# (start page, title, status)  X = not taught (his ✗) · SAQ = studied for the SAQ paper · MCQ = for the SBA blocks.
# 🔴 11 Nov: I once paired titles to numbers by HEIGHT on the tilted photo and was one row off (high head
# at term is 172, precipitated labour 170). Rule: a title with NO number is only a heading; pair top-down
# AND bottom-up by COUNT; the bottom of page 3 has the number column ~40px above its title (tilt).
CONTENTS = [
 (6,"Anatomical and physiological changes in pregnancy","MCQ"),(10,"Amniotic fluid in pregnancy","X"),
 (15,"Diagnosis of pregnancy","MCQ"),(18,"Antenatal care","SAQ"),(27,"Identification of high risk pregnancy","MCQ"),
 (28,"Minor ailments in pregnancy","MCQ"),(31,"USG in obstetric practice","MCQ"),
 (35,"Antepartum haemorrhage: placenta praevia","MCQ"),(40,"Abruptio placentae","MCQ"),
 (46,"Intrauterine fetal death","X"),(50,"Multiple pregnancy","SAQ"),(62,"Post term pregnancy","MCQ"),
 (66,"Preterm labour and PROM/PPROM","SAQ"),(74,"Hypertensive disorders of pregnancy","SAQ"),
 (88,"Anaemia in pregnancy","SAQ"),(95,"Heart diseases in pregnancy","MCQ"),(102,"DM in pregnancy","SAQ"),
 (108,"Pyelonephritis in pregnancy","X"),(111,"Perinatal infections: rubella","MCQ"),(112,"Herpes + Group B strep","MCQ"),
 (114,"HIV infection in pregnancy","MCQ"),(122,"Process and management of labour","MCQ"),
 (147,"Anaesthesia and analgesia in obstetrics","X"),(151,"Fetal monitoring in pregnancy and labour","MCQ"),
 (160,"Partograph","MCQ"),(165,"Prolonged labour (under Abnormal progress)","MCQ"),(168,"Obstructed labour","MCQ"),
 (170,"Precipitated labour","MCQ"),(172,"High head at term","X"),(174,"Pelvic assessment and CPD","MCQ"),
 (178,"Vaginal birth after caesarean (VBAC)","SAQ"),(185,"Breech presentation","SAQ"),(187,"External cephalic version","SAQ"),
 (191,"Vaginal breech delivery","SAQ"),(192,"Face presentation","MCQ"),(195,"Brow presentation","MCQ"),
 (196,"Transverse and oblique lie","MCQ"),(198,"Unstable lie","MCQ"),(201,"Occipitoposterior position","MCQ"),
 (207,"Cord prolapse","MCQ"),(212,"Third stage complications + primary PPH","SAQ"),(217,"Secondary haemorrhage","SAQ"),
 (220,"Retained placenta","SAQ"),(222,"Acute inversion of uterus","SAQ"),(228,"Uterine rupture","SAQ"),
 (233,"Physiological changes in puerperium","MCQ"),(235,"Management of normal puerperium","MCQ"),
 (239,"Disorders of puerperium","MCQ"),(240,"Puerperal pyrexia","MCQ"),
 (244,"Perineal complications … postpartum psychiatric disorders","X"),
 (253,"Induction of labour","MCQ"),(258,"Episiotomy","SAQ"),(266,"Forceps delivery","SAQ"),(272,"Vacuum delivery","SAQ"),
 (278,"Caesarean section","MCQ"),(284,"Neonatal care","X"),(286,"Lactation and breast disorders","MCQ"),
 (291,"Maternal mortality rate (MMR)","MCQ"),(295,"Perinatal mortality rate (PNMR)","MCQ"),
]
LAST_PAGE = 300   # the book's last page is not on the contents photo; PNMR runs to its end

def _span(i):
    a = CONTENTS[i][0]
    z = (CONTENTS[i + 1][0] - 1) if i + 1 < len(CONTENTS) else LAST_PAGE
    return a, z
def _pages(status):
    return {p for i, c in enumerate(CONTENTS) if c[2] == status for p in range(_span(i)[0], _span(i)[1] + 1)}
XPAGES = _pages("X")
SAQ_DONE = _pages("SAQ")
MCQ_PAGES = _pages("MCQ")

def chart(blocks):
    """Text chart: every block part -> the contents titles whose start page falls inside it, + the title just
    before and just after. Print it and READ it against the part's label before handing a block."""
    lines = []
    for nn, blk in sorted(blocks.items()):
        for p in blk["parts"]:
            a, z = p[0], p[1]
            inside = [(i, c) for i, c in enumerate(CONTENTS) if a <= c[0] <= z]
            first = next((i for i, c in enumerate(CONTENTS) if _span(i)[0] <= a <= _span(i)[1]), None)
            lines.append(f"  {nn}  p.{a}-{z}  ({p[2]})")
            if first is not None and (not inside or inside[0][0] != first):
                c = CONTENTS[first]; lines.append(f"        starts inside: {c[1]} (begins p.{c[0]})")
            for i, c in inside:
                lines.append(f"        p.{c[0]:>3} {c[1]}   [{c[2]}]")
            nxt = next((c for c in CONTENTS if c[0] > z), None)
            if nxt: lines.append(f"        next title after: p.{nxt[0]} {nxt[1]} [{nxt[2]}]")
    return "\n".join(lines)

def write_page_map(blocks):
    owner = {}
    for nn, blk in blocks.items():
        for p in blk["parts"]:
            for pg in range(p[0], p[1] + 1): owner[pg] = nn
    out = ["# PAGE-MAP.md — GENERATED by build-sba.py from CONTENTS. Never hand-edit; fix CONTENTS.\n",
           "Source: his contents photos IMG_6744 / IMG_6745. A title with no number is just a heading. "
           "11 Nov: I mis-paired rows once (tilt) — pair top-down AND bottom-up by count.\n",
           "| from | to | title | status | block |", "|--:|--:|:--|:--|:--|"]
    for i, c in enumerate(CONTENTS):
        a, z = _span(i)
        bl = sorted({owner[p] for p in range(a, z + 1) if p in owner})
        st = {"X": "✗ not taught", "SAQ": "SAQ done", "MCQ": "MCQ"}[c[2]]
        out.append(f"| {a} | {z if i + 1 < len(CONTENTS) else 'end'} | {c[1]} | {st} | {', '.join(bl) if bl else '—'} |")
    (HERE.parent / "PAGE-MAP.md").write_text("\n".join(out) + "\n")

def rng(a, b):
    return f"{a}–{b}" if b != a else f"{a}"

def part_label(p):
    a, b, topic, *label = p
    return (label[0] if label else f"pages {rng(a, b)}"), topic

def pages_text(parts):
    labels = [part_label(p)[0].replace("pages ", "") for p in parts]
    return ("pages " + labels[0]) if len(labels) == 1 else ("pages " + ", ".join(labels[:-1]) + " and " + labels[-1])

def parts_line(parts):
    if len(parts) < 2:
        return ""
    n = len(parts)
    desc = ", ".join(f"part {i+1} = {part_label(p)[0]} ({part_label(p)[1]})" for i, p in enumerate(parts))
    return (f"\nPHOTOS COME IN {n} PARTS (you take only 10 at a time): {desc}. "
            f"After each part except the last, reply ONLY: \"Got part X — send part X+1.\" "
            f"Start the full answer only after the last part, covering all parts.\n")

B = dict  # short
BLOCKS = {
 "01": B(file="APH", TOPIC="Antepartum haemorrhage: placenta praevia and abruptio placentae", CUT="",
   parts=[(35, 39, "placenta praevia"), (40, 45, "abruptio placentae")],
   LINKS="PPH, PE, previous LSCS scar, anaemia, preterm labour",
   RECEIVED="APH (placenta praevia, abruptio placentae)", EG="APH (antepartum haemorrhage)",
   HIT="diagnosis clues, next best step, investigation of choice, what you must NOT do, doses, cut-offs, complications",
   CORE="The one idea that separates praevia from abruption: WHERE the placenta is and WHY it bleeds.",
   ORDER="Order: what APH is and its causes → placenta praevia (why it happens, risk factors, grades/types, why it is painless, examination findings and why we never do a PV, diagnosis, management: expectant vs delivery, mode of delivery, complications incl. PPH and accreta) → one line linking to abruption → abruptio placentae (why it happens, risk factors, revealed vs concealed, why it is painful and the uterus is hard, Couvelaire uterus, management by fetal state, complications: DIC, renal failure, PPH).",
   STEM="Diagnosis clues, the next best step, the investigation of choice, and the one thing you must never do.",
   LOOK="a table: placenta praevia vs abruptio placentae (pain, uterus, blood colour, shock out of proportion, presenting part, fetal heart, PV exam, USG, DIC risk). Add a line each for any other APH cause the book mentions that SBAs use as a distractor.",
   NUMS="weeks, grades, cut-offs, doses, rates",
   SBA_EG='"A 30-year-old G3P2 at 34 weeks presents with painless bright red bleeding..."',
   SBA_MIX='diagnosis, next best step, investigation, management by gestation, complication, mechanism, "which is NOT" — about 4 praevia, 4 abruption, 2 telling them apart',
   RECAP="one chain for praevia, one for abruption"),
 "02": B(file="Labour1", TOPIC="Process and management of labour — the FIRST part of the chapter",
   CUT=" The chapter goes on to page 146; I'll study the rest later in a new chat, so stop where page 131 ends and tell me in one line which heading it cut off at.",
   parts=[(122, 131, "labour part 1")], LINKS="preterm labour, breech, episiotomy, forceps, vacuum, PPH, VBAC",
   RECEIVED="Labour part 1 (<headings you see>)", EG="CPD (cephalopelvic disproportion)",
   HIT="definitions, diameters and measurements, landmarks, the order of the mechanism, what is normal vs abnormal, when to act, cut-offs",
   CORE="Labour = Powers pushing the Passenger through the Passage — every fact in these pages is about one of those three, or how they fit.",
   ORDER="Follow the book's order on these pages. Typically this part covers: what labour is and why it starts → true vs false labour → the stages and phases with their normal durations → the Powers (contractions, retraction) → the Passage (pelvis: inlet, cavity, outlet, their diameters and shapes) → the Passenger (fetal skull: sutures, fontanelles, diameters by attitude) → lie, presentation, position, attitude, engagement, station → the mechanism of labour (each movement in order and WHY each happens). Teach only what is on these pages; if they stop before some of these, skip those.",
   STEM='"Which diameter / which landmark / which movement / which stage / is this normal" clues, and the clues that mean labour is NOT normal.',
   LOOK="tables for what SBAs swap with each other: true vs false labour · latent vs active phase · the pelvic types (gynaecoid, android, anthropoid, platypelloid) · the skull diameters (name → attitude/presentation → length) · anterior vs posterior fontanelle · engagement vs station. Only the ones these pages cover.",
   NUMS="durations, cm, diameters, rates per hour, stations",
   SBA_EG='"A primigravida at 39 weeks has regular contractions and the cervix is 3 cm dilated..." or "Which diameter presents in a well-flexed vertex?"',
   SBA_MIX='definitions, diameters and landmarks, which stage/phase, is this progress normal, the next movement in the mechanism, next best step, "which is NOT" — about half pure facts, half clinical stems',
   RECAP="the mechanism of labour as one chain"),
 "03": B(file="Labour2", TOPIC="Process and management of labour — the SECOND part of the chapter",
   START="",  # optional: the heading block 2 cut off at, if Sky gives it. Empty = works anyway.
   CUT=' The first part (pages 122–131) I studied in another chat{START}. Start from the top of page 132 — if it begins in the middle of a section, teach that whole section first. Stop at the end of page 146 (the next chapter, anaesthesia, was not taught).',
   parts=[(132, 139, "labour part 2, first half"), (140, 146, "labour part 2, second half")],
   LINKS="episiotomy, PPH, uterine inversion, forceps, vacuum, preterm labour, VBAC",
   RECEIVED="Labour part 2 (<headings you see>)", EG="AMTSL (active management of the third stage of labour)",
   HIT="what to do in each stage, how often to monitor, when progress is abnormal, signs of placental separation, AMTSL steps and drugs, doses, timings",
   CORE="Each stage of labour has one job and one danger — managing each stage is just: help the job, watch for the danger.",
   ORDER="Follow the book's order on these pages. Typically: management of the first stage (admission assessment, what is monitored and how often, when to intervene) → second stage (signs, pushing, delivery of the head and shoulders, when it is prolonged) → third stage (signs of placental separation, AMTSL vs physiological, examining the placenta) → fourth stage / immediate care of mother and baby. Teach only what is on these pages.",
   STEM="Which stage / what to do next / is this normal / which drug and when / which sign means the placenta has separated.",
   LOOK="tables for what SBAs swap: the stages (start → end → normal duration → main danger) · AMTSL vs physiological third stage · signs of placental separation · the uterotonics (drug → dose → route → contraindication). Only the ones these pages cover.",
   NUMS="durations, monitoring intervals, doses, blood loss cut-offs",
   SBA_EG='"A primigravida has been fully dilated for 2 hours with the head at 0 station..." or "Which is the first step of active management of the third stage?"',
   SBA_MIX='which stage, monitoring interval, when progress is abnormal, next best step, drug/dose/contraindication, signs of separation, "which is NOT"',
   RECAP="the stages as one chain (job → danger → what we do)"),
 "04": B(file="CTG-Partograph", TOPIC="Fetal monitoring in pregnancy and labour, and the partograph", CUT="",
   parts=[(151, 159, "fetal monitoring"), (160, 164, "partograph")],
   LINKS="PE, DM, preterm labour, twin, breech, forceps, vacuum, anaemia",
   RECEIVED="Fetal monitoring + partograph", EG="CTG (cardiotocography)",
   HIT="normal values, what each CTG feature means and its cause, normal vs suspicious vs abnormal, the next step for each pattern, partograph lines and when to act",
   CORE="The baby's heart rate is the window to its oxygen; the partograph is the map that shows when labour has left the normal road.",
   ORDER="Fetal monitoring first (why we monitor, the antenatal tests the book lists, intermittent auscultation, CTG features — baseline, variability, accelerations, decelerations — each with its cause, then the classification and the action), then the partograph (what is plotted, the alert and action lines and why they sit where they do, what crossing each means, the other things recorded).",
   STEM="Described CTG pattern → cause → next step; partograph finding → meaning → what to do.",
   LOOK="tables: early vs late vs variable decelerations (shape → timing → cause → action) · normal vs suspicious vs abnormal CTG features · alert line vs action line. Only what these pages cover.",
   NUMS="bpm ranges, variability cut-offs, timings, partograph cm and hours",
   SBA_EG='"A CTG shows decelerations that begin after the peak of each contraction..." or "On the partograph the cervicograph crosses the action line..."',
   SBA_MIX='reading a described CTG, cause of a pattern, next best step, partograph reading, which antenatal test, "which is NOT"',
   RECAP="one chain for reading a CTG, one for the partograph"),
 "05": B(file="Face-Brow-Lie", TOPIC="Malpresentations: face, brow, transverse and oblique lie, unstable lie", CUT=" Breech (the pages before) I already studied — start at face presentation.",
   parts=[(192, 200, "face, brow, transverse/oblique and unstable lie")],
   LINKS="breech, CS, cord prolapse, twin, preterm labour, uterine rupture",
   RECEIVED="Face, brow, transverse/oblique lie, unstable lie", EG="CPD (cephalopelvic disproportion)",
   HIT="the presenting diameter of each, which can deliver vaginally and which cannot, the denominator, causes, diagnosis clues, management, complications",
   CORE="Malpresentation = the wrong part of the baby meets the pelvis; whether it can deliver vaginally depends on the diameter that presents.",
   ORDER="Face → brow → transverse/oblique lie → unstable lie. For each: what it is and why it happens, the presenting diameter and denominator, how you diagnose it (abdomen, PV, USG), whether vaginal delivery is possible and why, management, complications.",
   STEM="Clue on PV or abdomen → which presentation → can she deliver vaginally → next step.",
   LOOK="tables: vertex vs face vs brow (attitude, presenting diameter + length, denominator, vaginal delivery possible?) · mento-anterior vs mento-posterior face · transverse vs oblique vs unstable lie.",
   NUMS="diameters, weeks, rates",
   SBA_EG='"On PV the examiner feels the orbital ridges and the anterior fontanelle..."',
   SBA_MIX='diagnosis from a PV/abdominal finding, presenting diameter, which can deliver vaginally, next best step, cause, complication, "which is NOT"',
   RECAP="one chain: attitude → diameter → can it pass → what we do"),
 "06": B(file="OP-CordProlapse", TOPIC="Malposition (occipitoposterior position) and cord prolapse", CUT="",
   parts=[(201, 206, "occipitoposterior position"), (207, 211, "cord prolapse")],
   LINKS="forceps, vacuum, breech, preterm labour, twin, CS",
   RECEIVED="OP position + cord prolapse", EG="OP (occipitoposterior)",
   HIT="why OP happens, its presenting diameter, its possible outcomes, diagnosis, management; cord prolapse risk factors, diagnosis, the immediate steps in order, how to deliver",
   CORE="OP = the head comes in the wrong way round, so labour is longer and needs rotation; cord prolapse = an emergency where the baby's oxygen line is squeezed — every step is about taking pressure off the cord.",
   ORDER="OP first (causes, presenting diameter, diagnosis, the possible outcomes and why each happens, management), then cord prolapse (risk factors and why, cord presentation vs prolapse vs occult, diagnosis, the immediate steps in the book's order, how to deliver).",
   STEM="Labour/PV clue → which OP outcome → next step; cord felt or seen → first action → delivery route.",
   LOOK="tables: the OP outcomes the book lists (e.g. long rotation, short rotation, deep transverse arrest, persistent OP) · cord presentation vs cord prolapse vs occult prolapse.",
   NUMS="diameters, rates, timings",
   SBA_EG='"At full dilatation the sagittal suture is transverse at the level of the ischial spines and the head does not descend..." or "A loop of cord is felt in the vagina just after ARM..."',
   SBA_MIX='diagnosis, outcome of OP, next best step, the first immediate action in cord prolapse, delivery route, risk factor, "which is NOT"',
   RECAP="one chain for OP, one for the cord prolapse steps"),
 "07": B(file="AbnormalLabour-CPD", TOPIC="Abnormal progress of labour (prolonged, obstructed and precipitated labour), pelvic assessment and CPD",
   CUT=" Pages 172–173 (high head at term) were not taught — I skip them. Part 2 stops at the end of page 177 — VBAC starts on page 178 and I already studied it.",
   parts=[(165, 171, "abnormal progress, prolonged, obstructed and precipitated labour"), (174, 177, "pelvic assessment and CPD")],
   LINKS="uterine rupture, PPH, forceps, vacuum, breech, VBAC",
   RECEIVED="Abnormal labour + pelvic assessment/CPD", EG="CPD (cephalopelvic disproportion)",
   HIT="definitions and time cut-offs, the causes (powers, passenger, passage), signs of obstructed labour and why each appears, complications for mother and baby, the first thing to do, precipitate labour and its complications, pelvic assessment findings, trial of labour",
   CORE="Labour stops progressing because of the Powers, the Passenger or the Passage; obstructed labour is the dangerous end of that road, where the uterus keeps pushing against a block until it ruptures.",
   ORDER="Abnormal progress (definitions, why it happens) → prolonged labour (by stage, management) → obstructed labour (causes, signs and why each appears, complications, management) → precipitate labour (definition, why it happens, complications for mother and baby) → pelvic assessment and CPD (clinical findings, diagnosis, trial of labour).",
   STEM="Labour clue → prolonged or obstructed → cause → next step; pelvic finding → CPD or not → trial of labour or CS.",
   LOOK="tables: prolonged vs obstructed vs precipitate labour · adequate vs contracted pelvis findings. Only what these pages cover.",
   NUMS="hours, cm, cut-offs, pelvic measurements",
   SBA_EG='"A multigravida in labour for 18 hours has a Bandl\'s ring, a hot dry vagina and marked caput..."',
   SBA_MIX='diagnosis, cause, sign of obstruction, first step, complication, CPD assessment, trial of labour, "which is NOT"',
   RECAP="one chain from slow labour → obstruction → rupture, one for the pelvic assessment"),
 "08": B(file="PostTerm-Heart", TOPIC="Post-term pregnancy and heart disease in pregnancy", CUT="",
   parts=[(62, 65, "post-term pregnancy"), (95, 101, "heart disease in pregnancy")],
   LINKS="AN care, anaemia, PE, PPH, preterm labour, forceps, vacuum",
   RECEIVED="Post-term pregnancy + heart disease", EG="NYHA (New York Heart Association)",
   HIT="definitions, risks and why, monitoring and when to induce; why pregnancy loads the heart, the peak-risk times, which lesions are most dangerous, NYHA grading, management in labour, which drugs to avoid",
   CORE="Post-term: an ageing placenta slowly starves the baby, so we watch and deliver in time. Heart disease: pregnancy adds blood volume and work, so a sick heart fails at the moments of peak load.",
   ORDER="Post-term first (definition, causes, risks to baby and mother and why, assessment, management), then heart disease (why pregnancy loads the heart, peak-risk times, the common lesions, signs of failure vs normal pregnancy, NYHA, antenatal care, labour and delivery, puerperium, what to avoid).",
   STEM="Post-term clue → risk → next step; heart lesion or symptom → danger time → next step / drug to avoid.",
   LOOK="tables: the post-term terms the book defines · normal pregnancy findings vs signs of heart disease · NYHA classes · heart lesions by danger.",
   NUMS="weeks, NYHA classes, timings, doses",
   SBA_EG='"A woman with mitral stenosis is in the second stage of labour..." or "At 42 weeks the amniotic fluid index is low..."',
   SBA_MIX='definition, risk, peak time of decompensation, next best step, drug to avoid or use, management in labour, "which is NOT"',
   RECAP="one chain for post-term, one for heart disease"),
 "09": B(file="Infections", TOPIC="Perinatal infections: rubella, herpes, group B streptococcus, HIV", CUT=" Pyelonephritis (the pages before) was not taught.",
   parts=[(111, 113, "rubella, herpes, group B streptococcus"), (114, 121, "HIV in pregnancy")],
   LINKS="AN care, preterm labour and PROM, CS, episiotomy",
   RECEIVED="Rubella, herpes, GBS, HIV", EG="GBS (group B streptococcus)",
   HIT="which time in pregnancy matters and why, what it does to the baby, screening, prevention, mode of delivery, drugs and timing, breastfeeding advice",
   CORE="Each infection is dangerous at a different moment — rubella early in pregnancy, herpes and GBS at birth, HIV across pregnancy, birth and breastfeeding — and management is about blocking that moment.",
   ORDER="Rubella → herpes → GBS → HIV. For each: how it reaches the baby and when, what happens to the baby, screening/diagnosis, prevention and management, mode of delivery, breastfeeding.",
   STEM="Infection + timing clue → risk to the baby → next step / delivery route / drug.",
   LOOK="a table: rubella vs herpes vs GBS vs HIV (route, dangerous time, effect on baby, prevention, delivery route) · primary vs recurrent herpes.",
   NUMS="weeks, rates, viral load cut-offs, doses, timings",
   SBA_EG='"A woman with a first-episode genital herpes lesion goes into labour at 39 weeks..."',
   SBA_MIX='risk by trimester, fetal effect, screening, prevention, delivery route, drug and timing, breastfeeding, "which is NOT"',
   RECAP="one chain: when it strikes → what it does → how we block it"),
 "10": B(file="Puerperium", TOPIC="Puerperium: physiological changes, normal management, disorders and puerperal pyrexia", CUT=" Stop at the end of puerperal pyrexia — the topics after it were not taught.",
   parts=[(233, 238, "physiological changes and management of the normal puerperium"), (239, 243, "disorders of the puerperium, puerperal pyrexia")],
   LINKS="PPH, anaemia, episiotomy, CS, DM, PE",
   RECEIVED="Puerperium + puerperal pyrexia", EG="UTI (urinary tract infection)",
   HIT="normal timelines (involution, lochia), normal vs abnormal, routine care, the definition of puerperal pyrexia, its causes and the clue for each, investigations, treatment",
   CORE="After birth the body reverses the pregnancy on a known timeline; anything off that timeline — or a fever — is a disorder until proven otherwise.",
   ORDER="Physiological changes (uterine involution, lochia, the other systems) → management of the normal puerperium → disorders overview → puerperal pyrexia (definition, causes and how to find each, investigation, management).",
   STEM="Day after delivery + finding → normal or not → cause → next step.",
   LOOK="tables: the lochia types (colour, days) · normal involution vs subinvolution clues · causes of puerperal pyrexia by site, with the clue for each.",
   NUMS="days, weeks, cm, temperatures, timings",
   SBA_EG='"On day 3 after delivery a woman has a temperature of 38.5°C and foul-smelling lochia..."',
   SBA_MIX='normal timeline, normal vs abnormal, definition, most likely cause, investigation, next best step, "which is NOT"',
   RECAP="the puerperium timeline as one chain"),
 "11": B(file="Physiology-Diagnosis-USG", TOPIC="Changes in pregnancy, diagnosis of pregnancy, high-risk pregnancy, minor ailments, USG in obstetrics",
   CUT=" Amniotic fluid (pages 10–14) was not taught, and antenatal care (18–26) I already studied.",
   parts=[(6, 9, "anatomical and physiological changes in pregnancy"), (15, 17, "diagnosis of pregnancy"), (27, 34, "high-risk pregnancy, minor ailments, USG")],
   LINKS="AN care, anaemia, DM, PE, twin",
   RECEIVED="Changes, diagnosis, high risk, minor ailments, USG", EG="hCG (human chorionic gonadotrophin)",
   HIT="values that change in pregnancy and why, signs by group (presumptive/probable/positive) and when they appear, high-risk factors, cause and advice for each minor ailment, what USG shows in each trimester",
   CORE="Pregnancy changes every system to feed the baby and to prepare for blood loss at birth — once you know WHY, the normal values, the minor ailments and the 'is this normal?' questions answer themselves.",
   ORDER="Changes by system (and why) → diagnosis of pregnancy (signs by group and timing, tests) → high-risk pregnancy → minor ailments (cause → advice) → USG (what we look for in each trimester).",
   STEM="A changed value or symptom → normal in pregnancy or not; a sign → which group and which week; a USG question → which trimester and what it shows.",
   LOOK="tables: presumptive vs probable vs positive signs · normal pregnancy change vs disease (e.g. breathlessness, oedema, a murmur) · USG by trimester.",
   NUMS="values, weeks, hCG timings, measurements",
   SBA_EG='"A woman at 28 weeks has a soft ejection systolic murmur and ankle swelling..." or "A woman at 9 weeks asks which finding would prove she is pregnant..."',
   SBA_MIX='normal vs abnormal value, why a change happens, sign group and week, high-risk factor, minor ailment advice, USG timing, "which is NOT"',
   RECAP="one short chain per topic"),
 "12": B(file="IOL-CS", TOPIC="Induction of labour and caesarean section", CUT="",
   parts=[(253, 257, "induction of labour"), (278, 283, "caesarean section")],
   LINKS="PE, DM, PROM, one previous LSCS scar, VBAC, breech, twin, PPH",
   RECEIVED="Induction of labour + caesarean section", EG="IOL (induction of labour)",
   HIT="indications, contraindications, Bishop score and what it decides, methods in order, complications; CS indications (absolute vs relative), types of incision and why, complications, care after",
   CORE="IOL = starting labour on purpose because staying pregnant is now more dangerous; CS = delivering from above when below is unsafe — both are about choosing the safer road and knowing its risks.",
   ORDER="IOL (indications, contraindications, Bishop score, methods — mechanical, medical, ARM — in order, complications) → CS (indications, lower segment vs classical and why, complications, post-op care).",
   STEM="Clinical scenario → indication or contraindication → which method → next step.",
   LOOK="tables: Bishop score items · the induction methods (when, risk) · lower segment vs classical incision · absolute vs relative CS indications.",
   NUMS="Bishop cut-off, doses, timings, rates",
   SBA_EG='"A woman at 41+3 weeks has a Bishop score of 4..."',
   SBA_MIX='indication, contraindication, Bishop interpretation, method of choice, complication, incision type, "which is NOT"',
   RECAP="one chain for IOL, one for CS"),
 "13": B(file="Lactation-VitalStats", TOPIC="Lactation and breast disorders; vital statistics: maternal and perinatal mortality", CUT=" Neonatal care (pages 284–285) was not taught.",
   parts=[(286, 290, "lactation and breast disorders"), (291, 291, "maternal and perinatal mortality rate", "pages 291 to the end of the perinatal mortality chapter")],
   LINKS="PPH, PE, anaemia, AN care",
   RECEIVED="Lactation + MMR/PNMR", EG="MMR (maternal mortality ratio)",
   HIT="physiology and hormones of lactation, breastfeeding advice, each breast problem (cause → clue → treatment), when not to breastfeed; exact definitions of MMR and PNMR (numerator, denominator, per how many), main causes",
   CORE="Milk works by demand and supply (one hormone makes it, another lets it down); vital statistics are exact definitions — SBAs test the denominator.",
   ORDER="Lactation physiology → breastfeeding → breast disorders (cause → clue → treatment for each) → MMR (definition, causes, prevention) → PNMR (definition, causes).",
   STEM="Breast symptom + day → which disorder → treatment; definition question → exact numerator and denominator.",
   LOOK="tables: the breast disorders the book lists (e.g. engorgement vs mastitis vs abscess) · the mortality definitions side by side (numerator, denominator, per how many).",
   NUMS="days, rates, per 1000 / 100,000, weeks",
   SBA_EG='"On day 4 a breastfeeding mother has a painful red wedge-shaped area in one breast and fever..." or "The denominator of the perinatal mortality rate is..."',
   SBA_MIX='diagnosis, treatment, can she keep breastfeeding, which hormone, exact definition, main cause, "which is NOT"',
   RECAP="one chain for lactation, and the two definitions word for word"),
}

def build(nn):
    b = BLOCKS[nn]
    fields = {k: v for k, v in b.items() if k.isupper()}
    if "START" in fields:
        st = fields.pop("START")
        fields["CUT"] = fields["CUT"].replace("{START}", f'; it stopped at the heading "{st}"' if st else "")
    fields["PAGES"] = pages_text(b["parts"]).replace("pages ", "", 1)
    fields["PARTS"] = parts_line(b["parts"])
    out = TPL
    for k, v in fields.items():
        out = out.replace("{" + k + "}", v)
    left = re.findall(r"\{[A-Z_]+\}", out)
    assert not left, f"{nn}: unfilled {left}"
    head = (f"# SBA block {nn}/13 — {b['TOPIC']} ({pages_text(b['parts'])})\n\n"
            f"Built by `build-sba.py` from master `OG-SBA-block.md` {MVER}. Don't hand-edit — rebuild.\n\n")
    path = HERE / f"OG-SBA-{nn}-{b['file']}.md"
    path.write_text(head + "```\n" + out + "```\n")
    print("built", path.name)

if __name__ == "__main__":
    write_page_map(BLOCKS)
    for nn in (sys.argv[1:] or sorted(BLOCKS)):
        try:
            build(nn)
        except AssertionError as e:
            print("⏸ skipped", e)
