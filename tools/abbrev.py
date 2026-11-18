# -*- coding: utf-8 -*-
"""
abbrev.py — expand short forms on first use: "CXR" -> "CXR (Chest X-ray)".

TASTE #77. He reads these pages the night before an exam and will not stop to
look up an abbreviation. Expansion happens ONCE per slide (the first time the
short form appears on that slide), and is skipped when the slide already spells
it out right after, so nothing gets said twice.

Ambiguous short forms are deliberately NOT in here — RA (right atrium vs
rheumatoid arthritis), LA/LV/RV, Ca (carcinoma vs calcium in some decks).
A wrong expansion is worse than none. Spell those out by hand in the content file.
"""
import re

ABBR = {
    # imaging modalities
    "CXR": "Chest X-ray", "CT": "Computed Tomography", "HRCT": "High-Resolution CT",
    "CTPA": "CT Pulmonary Angiography", "MRI": "Magnetic Resonance Imaging",
    "US": "Ultrasound", "USG": "Ultrasonography", "PET": "Positron Emission Tomography",
    "IVU": "Intravenous Urogram", "MRCP": "Magnetic Resonance Cholangiopancreatography",
    "ERCP": "Endoscopic Retrograde Cholangiopancreatography", "DSA": "Digital Subtraction Angiography",
    # views and measurements
    "PA": "Postero-Anterior", "AP": "Antero-Posterior", "CTR": "Cardio-Thoracic Ratio",
    "CP": "Costophrenic", "AXR": "Abdominal X-ray",
    # lobes
    "RUL": "Right Upper Lobe", "RML": "Right Middle Lobe", "RLL": "Right Lower Lobe",
    "LUL": "Left Upper Lobe", "LLL": "Left Lower Lobe",
    # respiratory conditions
    "TB": "Tuberculosis", "PE": "Pulmonary Embolism", "DVT": "Deep Vein Thrombosis",
    "COPD": "Chronic Obstructive Pulmonary Disease",
    "ARDS": "Acute Respiratory Distress Syndrome",
    "IPF": "Idiopathic Pulmonary Fibrosis", "UIP": "Usual Interstitial Pneumonia",
    "PCP": "Pneumocystis Pneumonia", "PTX": "Pneumothorax",
    "SVC": "Superior Vena Cava", "IVC": "Inferior Vena Cava",
    "LVF": "Left Ventricular Failure", "MS": "Mitral Stenosis",
    "DCM": "Dilated Cardiomyopathy", "MG": "Myasthenia Gravis",
    "CRF": "Chronic Renal Failure", "HIV": "Human Immunodeficiency Virus",
    "GUD": "Gas Under Diaphragm",
    # cardiovascular — for the decks still to come
    "ECG": "Electrocardiogram", "MI": "Myocardial Infarction",
    "IHD": "Ischaemic Heart Disease", "CHF": "Congestive Heart Failure",
    "CCF": "Congestive Cardiac Failure", "AF": "Atrial Fibrillation",
    "AAA": "Abdominal Aortic Aneurysm", "ASD": "Atrial Septal Defect",
    "VSD": "Ventricular Septal Defect", "PDA": "Patent Ductus Arteriosus",
    "TOF": "Tetralogy of Fallot", "CABG": "Coronary Artery Bypass Graft",
    "PCI": "Percutaneous Coronary Intervention", "JVP": "Jugular Venous Pressure",
    "TTE": "Transthoracic Echocardiography", "TOE": "Transoesophageal Echocardiography",
    "BP": "Blood Pressure",
    # words he meets in the teaching, not on the slide
    "D/D": "Differential Diagnosis", "DDx": "Differential Diagnosis",
    "MCQ": "Multiple Choice Question",
    "OSCE": "Objective Structured Clinical Examination",
    "RT": "Radiotherapy", "CA": "Carcinoma", "Ca": "Carcinoma", "Mets": "Metastases",
    "A-V": "Arterio-Venous", "FB": "Foreign Body",
}
# Some short forms mean different things depending on what follows. Caught in the
# wild: "PA aneurysm" is the pulmonary artery, not a postero-anterior film, and the
# page confidently said the wrong thing. If the text after the match looks like one
# of these, use that meaning instead — or None to leave it alone.
# "EF" was dropped from ABBR entirely for the same reason: on the cardio-thoracic
# ratio slide E-F is the name of a line across the chest, not ejection fraction.
CONTEXT = {
    "PA": [(r"\s*(aneurysm|artery|arteries|branch|pressure|hypertension|conus)", "Pulmonary Artery")],
    "AP": [(r"\s*(window)", "Aorto-Pulmonary")],
    "MS": [(r"\s*(lesion|plaque)", None)],
}

# longest first so HRCT is matched before CT would be
_ORDER = sorted(ABBR, key=len, reverse=True)


def make_expander(extra=None):
    """Build an expander. `extra` adds short forms for ONE deck only — that is how
    an abbreviation too ambiguous to live in ABBR (LA, LV, RA, RV mean one thing in
    a cardiac deck and something else elsewhere) gets expanded safely: put it in the
    content file's "abbrev" block, where its meaning is fixed by the deck it is in.

    ONE combined pattern, applied in a single pass. A second pass would re-scan the
    text just inserted and produce "HRCT (High-Resolution CT (Computed Tomography))".
    """
    table = dict(ABBR)
    table.update(extra or {})
    order = sorted(table, key=len, reverse=True)
    rx = re.compile(r"(?<![\w/\-])(" + "|".join(re.escape(a) for a in order) + r")(?![\w/\-])")

    def expand(text, seen):
        """Add "(long form)" after the first use of each short form. `seen` is a set
        shared across one slide so each MEANING is expanded once per slide, not once
        per bullet. HTML tags are stepped over, never matched inside."""
        def sub(m):
            ab = m.group(1)
            full = table[ab]
            after = m.string[m.end():m.end() + 40]
            for pat, alt in CONTEXT.get(ab, []):
                if re.match(pat, after, re.I):
                    if alt is None:
                        return ab
                    full = alt
                    break
            # keyed on the MEANING, not just the letters: a slide that uses PA as the
            # film view and then as the pulmonary artery must expand both times.
            if (ab, full) in seen:
                return ab
            seen.add((ab, full))
            # the slide already explains it right there — leave it alone
            tail = after[:len(full) + 30].lower()
            if full.split()[0].lower() in tail:
                return ab
            return ab + " (" + full + ")"

        parts = re.split(r"(<[^>]+>)", text)
        for j, part in enumerate(parts):
            if not part.startswith("<"):
                parts[j] = rx.sub(sub, part)
        return "".join(parts)

    return expand


expand = make_expander()
