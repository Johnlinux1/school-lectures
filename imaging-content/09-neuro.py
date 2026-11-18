# -*- coding: utf-8 -*-
# 09 Neuro Imaging — 48 slides.
# TASTE #80: EXPLAIN the slide, never retype its caption. #78: photo-only slides get one line.
# #82: the FILES are the numbering — 48 files, 48 entries, repeats get their own line.
import json
S = {}
def s(n, t, core=None, points=None, high=None, trap=None, key=False):
    S[str(n)] = {k: v for k, v in
                 dict(t=t, core=core, points=points or [], high=high or [], trap=trap or [], key=key).items() if v}

s(1,"ခေါင်းစဉ် slide",
  core="**Neuro Imaging** — Associate Prof Dr. Htar Htar, Fellowship in Neuroradiology (Singapore), Senior Consultant Radiologist, Yangon General Hospital။ **14 March 2022**။")

s(2,"ဦးနှောက် ပုံကြမ်း", core="ဦးနှောက်နဲ့ မှန်ဘီလူး ပုံကြမ်း။ စာသား မပါ။")

s(3,"Imaging Modalities for Brain", key=True,
  core="ဒီ ၄ ခုက **deck တစ်ခုလုံးရဲ့ အကြမ်းဖျင်း** — US (slide 4–8) → CT (slide 9–28) → MRI (slide 31–47)။ **Nuclear imaging ကို ဒီ deck မှာ ဆက်မပြောဘူး**။",
  points=["**1. Ultrasound · 2. CT · 3. MRI · 4. Neuclear imaging** (slide ရဲ့ စာလုံးပေါင်းအတိုင်း)"],
  high=['**US = မွေးကင်းစ · CT = အရေးပေါ်နဲ့ သွေးထွက် · MRI = infarct နဲ့ soft tissue**။ "ဘယ် modality ရွေးမလဲ" ဆိုတဲ့ မေးခွန်းက အမြဲပါတယ်။'])

s(4,"US Brain — အားသာချက်", key=True,
  core="🔴 **ဦးနှောက်ကို US နဲ့ ကြည့်လို့ရတာက မွေးကင်းစကလေးမှာပဲ — ဦးခေါင်းအရိုးချောင်း (fontanelle) မပိတ်သေးလို့ အသံလှိုင်း ဝင်လို့ရတာ။ ဒါကြောင့် အားသာချက်စာရင်းအားလုံးက ကလေးဆေးရုံနဲ့ ဆိုင်တာ။**",
  points=["**Accessibility** — ဘယ်မှာမဆို ရနိုင်",
          "**Mobility** — **NICU နဲ့ neonatal ward မှာ ကုတင်ဘေးတင် ရိုက်လို့ရ** (ကလေးကို မရွှေ့ရ)",
          "**Requiring no sedation** — အိပ်ဆေး မလို",
          "**Serial scans လုပ်လို့ရ** — ဦးနှောက် ကြီးထွားမှု နဲ့ ရောဂါ ပြောင်းလဲမှုကို လိုက်ကြည့်လို့ရ",
          "🔴 **No ionizing radiation**"],
  high=['**ကလေးမှာ US ရွေးရတဲ့ အကြောင်းရင်း ၂ ခု — ရောင်ခြည်မရှိ နဲ့ ကုတင်ဘေးတင် ရိုက်လို့ရ**။'])

s(5,"Head US — အားနည်းချက်", key=True,
  core="🔴 **အားနည်းချက် နှစ်ခုက တစ်ခုတည်းကနေ ဆင်းသက်တာ — လုပ်တဲ့သူပေါ် မူတည်တယ်။** ပြီးတော့ **fontanelle က တစ်ခုတည်းသော ဝင်ပေါက် (acoustic window) ဖြစ်လို့ အဲဒီကနေ မမြင်ရတဲ့ နေရာတွေ ရှိတယ်**။",
  points=["**Highly operator-dependent**",
          "**လေ့ကျင့်ထားတဲ့ technician လိုတယ်** — စက်သုံးတတ်ရမယ်၊ **intracranial anatomy နဲ့ pathology ကို နားလည်ရမယ်**၊ မဟုတ်ရင် အရေးကြီးတာ လွတ်သွားမယ်",
          "**Acoustic window ကို ဖွဲ့စည်းထားတဲ့ အစိတ်အပိုင်းတွေက ကန့်သတ်ချက် ဖြစ်တယ်**"])

s(6,"Head US — Indications", key=True,
  core="🔴 **စာရင်းလေးခုလုံး ကလေးအကြောင်းချည်းပဲ** — အကြောင်းရင်းက slide 4 မှာ ရှိပြီးသား (fontanelle ပွင့်နေမှ ရလို့)။",
  points=["**Premature neonate အားလုံးကို routine head ultrasound**",
          "**Antenatal ultrasound မှာ brain anomaly သံသယ ရှိခဲ့ရင်**",
          "**ဦးနှောက်ရောဂါ သံသယရှိတဲ့ ဖျားနာနေတဲ့ neonate မှန်သမျှ**",
          "**မွေးခါနီး (prenatal) မှာ စစ်ဆေးမှု မခံခဲ့ရတဲ့ neonate**"],
  high=['**Premature neonate တိုင်းကို routine head US ရိုက်ရတယ်** — အကြောင်းက **germinal matrix haemorrhage** ရှာဖို့။'])

s(7,"US Head Sagittal — Anatomy", key=True,
  core="ဘေးတိုက်ဖြတ်ပုံမှာ **အလယ်တည့်တည့်က အစိတ်အပိုင်းတွေကို အပေါ်ကနေ အောက်ကို အစဉ်လိုက် မြင်ရတယ်** — ဒါကြောင့် ventricle စနစ်ကို လိုက်ကြည့်ဖို့ အကောင်းဆုံး view။",
  points=["အပေါ်ကနေ အောက်ကို — **Cingulate gyrus → Corpus Callosum → Cavum Septum Pellucidum → 3rd ventricle → Aqueduct → 4th ventricle → Pons → Cisterna Magna**"])

s(8,"US Head Coronal — Anatomy", key=True,
  core="ရှေ့ကနေ နောက်ကို ဖြတ်တဲ့ပုံမှာ **ဘယ်/ညာ နှစ်ဖက် ယှဉ်ကြည့်လို့ရတယ်** — တစ်ဖက်တည်းမှာ ပြဿနာရှိရင် ချက်ချင်း ပေါ်တယ်။",
  points=["အညွှန်းများ — **Frontal horn of lateral ventricle · Basal ganglia · Temporal lobe · Tentorium · Cerebellar vermis · Cisterna Magna · Sylvian fissure**"])

s(9,"CT Brain — စက်ပုံ", core="CT စက်ထဲ လူနာ ဝင်နေတဲ့ ဓာတ်ပုံ။")

s(10,"CT Brain — ဖလင်ပုံစံ",
  core="CT ဖလင်တွေရဲ့ ပုံ — **အလွှာတွေ အစဉ်လိုက် စီထားတာ**။ ညာဘက်အောက်မှာ **Coronal + Sagittal soft tissue** လို့ ရေးထားတယ် — တစ်ခါရိုက်ပြီး ထောင့်အမျိုးမျိုး ပြန်ထုတ်လို့ရတာ ပြတယ်။")

s(11,"CT Brain — အားသာချက်နဲ့ အားနည်းချက်", key=True,
  core="🔴 **CT ရဲ့ အားသာချက် တစ်ခုတည်း — မြန်တယ်။ အရေးပေါ်မှာ အဲဒါက အရေးအကြီးဆုံး။** အားနည်းချက် နှစ်ခုက ရောင်ခြည်နဲ့ ဆေးရည်။",
  points=["**Advantage — short study time (15 to 20 minutes) with high quality images**",
          "**Disadvantage — radiation exposure**",
          "**Disadvantage — အများစုမှာ contrast material (dye) သုံးရတယ်၊ ဒါကြောင့် ကျောက်ကပ် ဆိုးနေတဲ့ လူနာမှာ မသင့်တော်ဘူး**"],
  high=['**Trauma လူနာမှာ MRI မဟုတ်ဘဲ CT ရွေးရတဲ့ အကြောင်းရင်း — 15–20 မိနစ်နဲ့ ပြီးလို့**။ MRI က ကြာပြီး မတည်ငြိမ်တဲ့ လူနာ မခံနိုင်ဘူး။'])

s(12,"Indications for CT Head", key=True,
  core="🔴 **စာရင်းထဲက အရေးအကြီးဆုံး အချက် ၂ ခုက ဒဏ်ရာနဲ့ သွေးထွက်ခြင်းပါ — CT က သွေးသစ်ကို ဖြူဖြူကြီး ပြလို့ ဦးနှောက်သွေးထွက်မှာ ပထမဆုံး ရိုက်ရမယ့် စစ်ဆေးမှု ဖြစ်တယ်။**",
  points=["**ဦးနှောက်ရဲ့ structures ကို ကြည့်ဖို့**",
          "**Pathology ရှိမရှိ** — **mass/tumor · fluid collection (abscess) · ischemic processes (stroke)**",
          "**Hemorrhage · trauma · skull fracture · hydrocephalus ကို ရှာဖို့**",
          "**ခေါင်းဒဏ်ရာ လူနာမှာ brain injury နဲ့ skull fracture**",
          "**ရုတ်တရက် ပြင်းထန်စွာ ခေါင်းကိုက်လာတဲ့ လူနာမှာ aneurysm ပေါက်/ယိုနေတဲ့ သွေးထွက်မှု**",
          "**Stroke လက္ခဏာပြတဲ့ လူနာမှာ ဦးနှောက်ထဲက သွေးခဲ ဒါမှမဟုတ် သွေးထွက်မှု**"],
  high=['🔴 **ရုတ်တရက် ပြင်းထန်တဲ့ ခေါင်းကိုက် (thunderclap headache) → ပထမဆုံး non-contrast CT** — SAH ရှာဖို့။ ဒါ MCQ မှာ အမြဲပါတယ်။'])

s(13,"ဦးနှောက် ၃ ဖက်မြင် အရောင်ပုံ", core="အရောင်ခြယ် ၃ ဖက်မြင် ဦးနှောက်ပုံ။ ခေါင်းစဉ်ရော စာတန်းရော မပါဘူး။")

s(14,"CT Anatomy — အရောင်နဲ့ ခွဲပြထားတာ", key=True,
  core="🔴 **Basal ganglia အဆင့်က CT ရဲ့ အရေးအကြီးဆုံး အလွှာပါ — stroke အများစုက ဒီနေရာမှာ ဖြစ်တယ်။ အရောင်တစ်ခုချင်းက တစ်ခုစီကို ခွဲပြထားလို့ ဒီပုံကို အလွတ်မှတ်ထားပါ။**",
  points=["**Caudate nucleus (head) · Putamen · Internal capsule · Thalamus**",
          "**Lateral Ventricles — anterior horns နဲ့ posterior horns**",
          "**Pineal gland · Hippocampus**"],
  high=['**Basal ganglia အဆင့်က stroke အများဆုံး ဖြစ်တဲ့ နေရာ** — အထူးသဖြင့် **internal capsule** ပျက်ရင် တစ်ဖက်လုံး လေဖြတ်တယ်။'])

s(15,"CT Anatomy — ပုံမှန် CT ပေါ်မှာ",
  core="Slide 14 ရဲ့ အရောင်ပုံကို **ပုံမှန် အဖြူအမည်း CT ပေါ်မှာ ပြန်ရှာကြည့်တာ** — တကယ့်ဖလင်မှာ အရောင် မရှိဘူး၊ ဒါကြောင့် ဒီလို လေ့ကျင့်ရတာ။",
  points=["အညွှန်းများ — **anterior limb internal capsule · genu · posterior limb internal capsule · internal cerebral veins · sinus confluence · callosum · caudate nucleus · lentiform nucleus · thalamus · choroid plexus · occipital horn**"])

s(16,"CT Anatomy — Cistern များ", key=True,
  core="🔴 **Cistern ဆိုတာ ဦးနှောက်ပတ်လည်က ဦးနှောက်ရေ (CSF) စုနေတဲ့ အခေါင်းတွေ — ပုံမှန်မှာ အမည်းဖြစ်တယ်။ သွေးထွက်ရင် အဲဒီအမည်းနေရာတွေ ဖြူသွားတယ် — ဒါက SAH ကို ရှာတဲ့နည်း (slide 23)။**",
  points=["အညွှန်းများ — **pituitary fossa · basilar artery · temporal horn · Sylvian fissure containing middle cerebral artery · suprasellar cistern · interpeduncular cistern · ambient cistern · quadrigeminal cistern · midbrain · aqueduct · frontal lobe · cerebellar hemisphere**"],
  high=['**Cistern တွေ မြင်ရမြင်ရ ကြည့်တာက ဦးနှောက်ဖိအားတက်နေလား ဆိုတာ ပြောတယ်** — ဖိအားတက်ရင် cistern တွေ ပျောက်သွားတယ်။'])

s(17,"CT Anatomy — အထက်ပိုင်း အလွှာ",
  core="ပိုမြင့်တဲ့ အလွှာ — ဒီအဆင့်မှာ **ventricle ရဲ့ ကိုယ်ထည် (body)** နဲ့ နောက်ပိုင်း အစိတ်အပိုင်းတွေ ပေါ်တယ်။",
  points=["အညွှန်းများ — **body of the lateral ventricle · corpus callosum · occipital cortex · occipital white matter**"])

s(18,"CT Brain Axial",
  core="**Axial = အပေါ်ကနေ အောက်ကို ဖြတ်တဲ့ အလွှာ** — CT ရဲ့ ပုံမှန် ရိုက်ပုံ။ ပုံ ၃ ပုံက အနိမ့်ကနေ အမြင့်ကို တက်သွားတာ။")

s(19,"CT Brain Coronal",
  core="**Coronal = ရှေ့ကနေ နောက်ကို ဖြတ်တာ**။ နောက်ဆုံးပုံက **bone window** — အရိုးကို ကြည့်ဖို့ အလင်းအမှောင် ချိန်ထားတာ (**skull fracture ရှာဖို့**)။")

s(20,"CT Brain Sagittal",
  core="**Sagittal = ဘေးတိုက် ဖြတ်တာ**။ ဒီ view က **အလယ်တည့်တည့်က အစိတ်အပိုင်းတွေ (corpus callosum · brainstem · cerebellum)** ကို အကောင်းဆုံး ပြတယ်။ မြှားနဲ့ arrowhead တွေက အလယ်ပိုင်းကို ညွှန်ထားတယ်။")

s(21,"Varieties of ICH — သွေးထွက်မှု ၆ မျိုး", key=True,
  core="🔴 **ဒီ slide တစ်ခုတည်းက ဦးနှောက်သွေးထွက်မှု အားလုံးကို တစ်ချက်တည်းနဲ့ ခွဲပြထားတယ် — ခွဲတဲ့ အချက်က 'သွေးက ဘယ်နေရာ (ဘယ်အလွှာ) မှာ စုနေလဲ' တစ်ခုတည်းပါ။ နောက် slide တွေက တစ်ခုချင်းစီကို ပြတယ်။**",
  points=["**Intracerebral haemorrhage** — ဦးနှောက်အသားထဲမှာ (slide 22)",
          "**Intraventricular haemorrhage** — ventricle ထဲမှာ",
          "**Epidural haemorrhage** — dura ရဲ့ **အပြင်ဘက်** (slide 24)",
          "**Subdural haemorrhage** — dura ရဲ့ **အောက်** (slide 25)",
          "**Subarachnoid haemorrhage** — cistern နဲ့ fissure တွေထဲမှာ (slide 23)",
          "**Ischaemic infarct** — သွေးထွက်တာ မဟုတ်ဘဲ သွေးပြတ်တာ (slide 26)"],
  high=['🔴 **သွေးက ဘယ်အလွှာမှာလဲ ဆိုတာနဲ့ အကြောင်းရင်းလည်း ကွဲတယ် — EDH = middle meningeal artery (arterial) · SDH = bridging vein (venous) · SAH = aneurysm ပေါက်တာ**။'])

s(22,"CT Intraparenchymal Hematoma",
  core="**ဦးနှောက်အသားထဲမှာ သွေးစုနေတာ — အသစ်ဖြစ်လို့ တောက်ဖြူနေတယ်**။ CT မှာ **သွေးသစ်က ဦးနှောက်ထက် ပိုသိပ်သည်းလို့ ပိုဖြူတယ်** — ဒါက slide 12 ရဲ့ 'CT ကို hemorrhage အတွက် သုံးတယ်' ဆိုတာရဲ့ အကြောင်းရင်း။")

s(23,"CT SAH", key=True,
  core="🔴 **SAH မှာ သွေးက အသားထဲ မဟုတ်ဘဲ အခေါင်းတွေထဲ (cistern နဲ့ fissure) ဝင်နေတယ် — ပုံမှန်မှာ အမည်းဖြစ်ရမယ့် နေရာတွေ ဖြူသွားတာကို ရှာရတာ။**",
  points=["Slide စာသား — **Sylvian fissures (အပြာမြှား)** နဲ့ **interhemispheric fissure (အနီမြှား)** မှာ **high-attenuation blood**၊ **non-contrast enhanced CT** မှာ",
          "🔴 **Slide ရဲ့ သတိပေးချက် — ပုံမှန် physiologic calcification (အဖြူနဲ့ အနက်မြှား) တွေကို သွေးလို့ မမှတ်မိစေနဲ့**",
          "ဒါကြောင့် slide 16 မှာ cistern တွေကို နာမည်တပ်ပြထားတာ"],
  high=['🔴 **SAH ရဲ့ အဖြစ်အများဆုံး အကြောင်းရင်း = berry aneurysm ပေါက်တာ**။ CT negative ဖြစ်ပြီး သံသယ ရှိနေရင် **lumbar puncture** လုပ်ရတယ်။'])

s(24,"CT EDH", key=True,
  core="🔴 **EDH က dura ရဲ့ အပြင်ဘက်မှာ ရှိတယ်။ Dura က အရိုးချုပ်တဲ့ နေရာ (suture) တွေမှာ တင်းတင်းကပ်နေလို့ သွေးက အဲဒီကို မကျော်နိုင်ဘူး — ဒါကြောင့် ပုံက ကန့်သတ်ခံရပြီး ဖောင်းထွက်နေတဲ့ ပုံစံ (biconvex / lens ပုံ) ဖြစ်တာ။**",
  points=["ပုံမှာ ဘေးတစ်ဖက်မှာ **အနားရှင်းပြီး ဖောင်းနေတဲ့ အဖြူ** ကို မြင်ရ"],
  high=['🔴 **EDH = ယောက်ျားလေး၊ ဘေးတိုက်ခေါင်းဒဏ်ရာ၊ middle meningeal artery ပြတ်တာ။ "lucid interval" — အစက သတိရှိနေပြီး နောက်မှ မေ့သွားတာ — ဒါ classic history ပါ။**'])

s(25,"CT SDH", key=True,
  core="🔴 **SDH က dura ရဲ့ အောက်မှာ — အဲဒီနေရာမှာ ဟန့်တားတဲ့ အရာ မရှိလို့ သွေးက ဦးနှောက်မျက်နှာပြင်အတိုင်း ပြန့်သွားတယ်။ ဒါကြောင့် EDH လို ဖောင်းမနေဘဲ လခြမ်း (crescent) ပုံစံ ဖြစ်တာ။**",
  points=["ပုံ ၂ ပုံ — တစ်ပုံမှာ သွေးက ဦးနှောက်အနားသတ်အတိုင်း ရှည်မျောမျော ပါးပါး ရှိနေတာ မြင်ရ",
          "**EDH နဲ့ SDH ခွဲတဲ့ အချက် — ပုံသဏ္ဌာန်ပါ (ဖောင်းနေလား၊ လခြမ်းလား)** — slide 24 နဲ့ ယှဉ်ကြည့်ပါ"],
  high=['🔴 **SDH = သက်ကြီးရွယ်အို နဲ့ အရက်သမား၊ ဒဏ်ရာ သေးသေးလေးနဲ့ ဖြစ်တယ် (ဦးနှောက် ကျုံ့နေလို့ bridging vein တွေ ဆွဲငင်ခံရတာ)။ Chronic SDH က CT မှာ မည်းတယ် — သွေးဟောင်းလို့။**'])

s(26,"CT Left MCA Territorial Infarct", key=True,
  core="🔴 **Infarct က သွေးမလာလို့ ဦးနှောက်သေသွားတာ — CT မှာ ပိုမည်းလာတယ် (သွေးထွက်တာက ပိုဖြူ၊ ဒါက ပြောင်းပြန်)။ ပြီးတော့ 'territorial' ဆိုတာက ပျက်တဲ့ပုံစံက သွေးကြောတစ်ချောင်း ပေးတဲ့ နယ်မြေအတိုင်း အတိအကျ ဖြစ်နေတာ — ဒါက stroke ဆိုတာ ပြောပြနေတာ။**",
  points=["ပုံမှာ **ဘယ်ဘက်ခြမ်း** က ညာဘက်ထက် **ပိုမည်းနေပြီး ကွက်ကွက်ကွင်းကွင်း သတ်မှတ်လို့ရတဲ့ နယ်** ဖြစ်နေတာ မြင်ရ"],
  high=['🔴 **MCA infarct မှာ အစောဆုံး CT အမှတ်အသား — grey-white differentiation ပျောက်တာ နဲ့ insular ribbon ပျောက်တာ**။ နာရီပိုင်းအတွင်း CT ပုံမှန်လို ဖြစ်နေတတ်တယ် (slide 43 ကြည့်)။'])

s(27,"CT Brain Metastasis",
  core="**Metastasis ရဲ့ ပုံစံက — အလုံး တစ်ခုထက် ပိုတယ် · ပတ်လည်မှာ ရောင်ရမ်းမှု (oedema) များတယ် · ဆေးရည်စွဲရင် ကွင်းပုံစံ (ring) ဖြစ်တယ်**။ ဒီပုံမှာ အလုံး ၂ ခုနဲ့ ပတ်လည် အမည်းကွင်းတွေ မြင်ရတယ်။")

s(28,"CT Brain Encephalitis",
  core="**Encephalitis က ဦးနှောက်တစ်သျှူး ရောင်ရမ်းတာ — အလုံး မဟုတ်ဘူး။ ဒါကြောင့် ပုံမှာ အနားသတ် မရှင်းတဲ့ အမည်းဒေသတွေ ပေါ်နေပြီး အလုံးလို ကွက်ကွက်ကွင်းကွင်း မရှိဘူး။**")

s(29,"Skull Base CT — အရောင်ခြယ်",
  core="ဦးခေါင်းခွံအောက်ခြေ (skull base) ကို **axial · coronal · sagittal ၃ ဖက်လုံးနဲ့ တစ်ပြိုင်တည်း ပြထားတာ**၊ အရိုးတစ်ခုချင်းကို အရောင်နဲ့ ခွဲထား။ ခေါင်းစဉ် မပါဘူး။")

s(30,"Skull Base — Suture နဲ့ Fissure များ",
  core="ဦးခေါင်းခွံအောက်ခြေက **အရိုးချုပ်ကြောင်းတွေကို နာမည်တပ်ထားတယ်** — ဒါတွေကို **ကျိုးကြောင်း (fracture) လို့ မမှတ်မိဖို့** သိထားရတာ။",
  points=["အညွှန်းများ — **Sphenosquamous Suture · Petrosphenoidal Fissure · Petro-occipital Fissure · Occipitomastoid Suture**"])

s(31,"T1WI Axial", key=True,
  core="🔴 **T1 ကို 'anatomy ကြည့်တဲ့ sequence' လို့ မှတ်ပါ — အဆီက ဖြူ၊ ရေ (CSF) က မည်းတယ်။ ဒါကြောင့် ventricle တွေ မည်းနေပြီး ဦးနှောက်ဖွဲ့စည်းပုံက ရှင်းရှင်း ပေါ်တာ။**",
  high=['**T1 မှာ ဖြူတဲ့ အရာ ၃ ခု — အဆီ · သွေး (subacute) · gadolinium**။ ဒါကို မှတ်ထားရင် T1 ပုံကို ဖတ်လို့ရပြီ။'])

s(32,"Sagittal T1WI",
  core="T1 ကို ဘေးတိုက်ဖြတ်ရိုက်တာ — **corpus callosum · brainstem · cerebellum · pituitary** တို့ကို အကောင်းဆုံး ပြတဲ့ view။ CSF က မည်းနေတာ သတိပြုပါ (slide 31 နဲ့ တွဲဖတ်)။")

s(33,"T2WI Axial", key=True,
  core="🔴 **T2 က T1 ရဲ့ ပြောင်းပြန် — ရေက ဖြူတယ်။ ဒါကြောင့် ventricle တွေ ဖြူနေတာ။ ပြီးတော့ ရောဂါအများစုက ရောင်ရမ်းပြီး ရေဓာတ်များလာလို့ T2 မှာ ဖြူလာတယ် — 'ရောဂါရှာချင်ရင် T2' ဆိုတာ အဲဒါကြောင့်။**",
  high=['**T2 မှာ ဖြူတဲ့ အရာ — ရေ · oedema · ရောင်ရမ်းမှု · အကျိတ်အများစု**။ မှတ်နည်း — **"WW2" = Water is White on T2**။'])

s(34,"T2WI နဲ့ FLAIR — Infarct ကို ပြထားတာ", key=True,
  core="🔴 **FLAIR က T2 ပဲ၊ ဒါပေမယ့် CSF ရဲ့ အဖြူကို ဖျောက်ပစ်လိုက်တာ။ ဘာကြောင့်လဲဆိုတော့ — ventricle ဘေးနား ဒါမှမဟုတ် အနားသတ်နားက ရောဂါက CSF ရဲ့ အဖြူထဲ ပျောက်သွားတတ်လို့။ CSF မည်းသွားရင် ရောဂါက တစ်ခုတည်း ဖြူပြီး ပေါ်လာတယ်။**",
  points=["(a) **T2WI** — CSF က ဖြူနေ · (b) **FLAIR** — CSF မည်းသွားပြီး infarct ပဲ ဖြူနေ"],
  high=['🔴 **FLAIR ကို ဘာကြောင့် သုံးလဲ ဆိုတာ တိုက်ရိုက်မေးတယ် — CSF ဘေးနားက (periventricular) ရောဂါကို မြင်ရဖို့**။ MS plaque တွေကို FLAIR နဲ့ ရှာတာ။'])

s(35,"T2WI Oedema — Mass Lesion ကို ညွှန်ပြတာ",
  core="🔴 **တခါတရံ အလုံးကိုယ်တိုင်က မပေါ်ဘဲ သူ့ပတ်လည်က ရောင်ရမ်းမှု (oedema) က အရင် ပေါ်တယ်။ T2 မှာ အဲဒီ oedema က တောက်ဖြူပြီး လက်ညှိုးလို ညွှန်ပြပေးတယ် — ဒါကြောင့် slide ခေါင်းစဉ်က 'indicating' ဖြစ်တာ။**")

s(36,"MR T1WI BRAVO",
  core="**BRAVO က T1 ရဲ့ ၃ ဖက်မြင် အသေးစိတ် sequence** — အလွှာ အလွန်ပါးပါးနဲ့ ရိုက်ပြီး ဘယ်ထောင့်ကမဲ့ ပြန်ဖွဲ့လို့ရတယ်။ ဒီပုံမှာ coronal ပြန်ဖွဲ့ထားတာ။")

s(37,"TOF MRA", key=True,
  core="🔴 **TOF ရဲ့ အတွေးက လှပတယ် — ဆေးရည် လုံးဝ မထိုးဘဲ သွေးကြောကို ပြတာ။ ရွေ့နေတဲ့ သွေးက အသစ်ဝင်လာလို့ signal အပြည့်ရှိပြီး ဖြူတယ်၊ မရွေ့တဲ့ တစ်သျှူးက signal ကုန်သွားလို့ မည်းတယ်။**",
  points=["ပုံမှာ သွေးကြောတွေက **အဖြူအစက်တွေအဖြစ်** ပေါ်နေတာ မြင်ရ"],
  high=['**TOF MRA က ဆေးရည် မလိုဘူး** — ဒါကြောင့် **ကျောက်ကပ်ဆိုးတဲ့ လူနာ** မှာ aneurysm ရှာဖို့ ရွေးလို့ရတယ်။'])

s(38,"Aneurysm — MR နဲ့ MRA ပုံများ",
  core="**ခေါင်းစဉ် မပါဘူး။** ပုံတွေမှာ **သွေးကြောဖောင်းနေတဲ့ နေရာကို မြှားကြီးတွေနဲ့ ညွှန်ပြထားတယ်** — ရိုးရိုး MR ပုံနဲ့ MRA ပုံ နှစ်မျိုးလုံးမှာ တစ်နေရာတည်းကို ညွှန်ထားတာ။ Slide 12 က 'ရုတ်တရက် ပြင်းထန်စွာ ခေါင်းကိုက်' နဲ့ တွဲဖတ်ပါ။")

s(39,"MR Contrast T1WI",
  core="🔴 **ဆေးရည် (gadolinium) ထိုးပြီး T1 ရိုက်တာ။ ပုံမှန် ဦးနှောက်မှာ blood-brain barrier ရှိလို့ ဆေးရည် မထွက်ဘူး — ဒါကြောင့် ဆေးရည်စွဲနေတဲ့ နေရာက barrier ပျက်နေပြီ ဆိုတာ ပြောနေတာ (အကျိတ် · ရောင်ရမ်းမှု · ပိုးဝင်မှု)။**",
  high=['**Contrast စွဲတဲ့ ပုံစံက ရောဂါကို ခွဲပေးတယ် — ring enhancement = abscess ဒါမှမဟုတ် metastasis ဒါမှမဟုတ် high-grade tumour**။'])

s(40,"T2WI နဲ့ Contrast-Enhanced T1WI ယှဉ်ကြည့်တာ",
  core="**နှစ်ခုကို ဘေးချင်း ထားပြထားတာက အကြောင်းရှိတယ် — T2 က ရောဂါ ဘယ်လောက် ကျယ်လဲ (oedema အပါအဝင်) ပြပြီး၊ contrast T1 က အထဲက ဘယ်အပိုင်းက တကယ့် အကျိတ်လဲ ခွဲပြတယ်။**")

s(41,"MR Mass in Right Frontal Region with Marked Surrounding Oedema",
  core="ခေါင်းစဉ်ကိုယ်တိုင်က **ပုံစံနှစ်ခုကို ခွဲပြောထားတယ် — အလုံး (mass) နဲ့ သူ့ပတ်လည် ရောင်ရမ်းမှု (oedema)**။ ပုံ (A) မှာ အလုံးက ဆေးရည်စွဲပြီး ဖြူနေ၊ ပုံ (B) မှာ ပတ်လည် oedema က ကျယ်ကျယ်ပြန့်ပြန့် ရှိနေတာ မြင်ရတယ်။")

s(42,"DWI နဲ့ ADC", key=True,
  core="🔴 **ဒီနှစ်ခုကို အမြဲ တွဲကြည့်ရတယ်။ Acute infarct မှာ ဆဲလ်တွေ ဖောင်းပြီး ရေမွေကျူးတွေ မလှုပ်နိုင်တော့ဘူး — ဒါကို 'restricted diffusion' လို့ ခေါ်တယ်။ DWI မှာ ဖြူပြီး ADC မှာ မည်းရင် တကယ့် acute infarct ပါ။**",
  points=["ဘယ်ဘက် **DWI** — တောက်ဖြူ · ညာဘက် **ADC map** — အဲဒီနေရာမှာ မည်း"],
  trap=["**DWI မှာ ဖြူရုံနဲ့ မလုံလောက်ဘူး** — တခြားအကြောင်းနဲ့လည်း ဖြူနိုင်တယ် (T2 shine-through)။ **ADC မှာ မည်းမှ အတည်ဖြစ်တယ်။**"],
  high=['🔴 **DWI ဖြူ + ADC မည်း = acute infarct။ DWI ဖြူ + ADC ဖြူ = T2 shine-through (infarct မဟုတ်)**။ ဒါက neuro MCQ ရဲ့ အကြိုက်ဆုံး တွဲချက်။'])

s(43,"DWI — Restricted Acute Infarct",
  core="Slide 42 ရဲ့ သဘောတရားကို **လူနာတစ်ဦးမှာ ပြထားတာ** — ဘယ်ဘက်ခြမ်းမှာ တောက်ဖြူတဲ့ ဒေသ။ 🔴 **CT မှာ နာရီပိုင်းအတွင်း မပေါ်သေးတဲ့ infarct ကို DWI က ချက်ချင်း ပြနိုင်တယ် — ဒါက stroke မှာ MRI ရဲ့ အကြီးဆုံး အားသာချက်။**",
  high=['🔴 **DWI က infarct ကို မိနစ်ပိုင်းအတွင်း ပြတယ် · CT က 6–24 နာရီ ကြာမှ ပြတယ်**။ ဒါကြောင့် stroke မှာ MRI က အာရုံခံနိုင်စွမ်း ပိုမြင့်တာ။'])

s(44,"MR SWAN",
  core="🔴 **SWAN က သွေးထွက်မှုအတွက် အထူးထိရှတဲ့ sequence — သံဓာတ် (သွေးဟောင်း) ရှိတဲ့နေရာမှာ signal ကို သတ်ပစ်လို့ အမည်းစက်လေးတွေအဖြစ် ပေါ်လာတယ်။ အလွန်သေးတဲ့ သွေးထွက်မှုတွေကို ဒါနဲ့မှ တွေ့တာ။**",
  high=['**SWAN/SWI က calcification နဲ့ သွေးထွက်မှု နှစ်ခုလုံးကို မည်းစေတယ်** — ခွဲဖို့ phase image ကြည့်ရတယ်။'])

s(45,"MRI Hemorrhage · Microbleeds",
  core="Slide 44 ရဲ့ SWAN နည်းကို လက်တွေ့ပြတာ — **အလုံးကြီးတစ်ခုအပြင် ဘေးမှာ အမည်းစက်ကလေးတွေ (microbleeds)** ပေါ်နေတယ်။ အဲဒီ အစက်ကလေးတွေက ရိုးရိုး sequence မှာ မမြင်ရဘူး။")

s(46,"DWI Restriction နဲ့ Microhemorrhage",
  core="ပုံ (a) (b) (c) မှာ **DWI ရဲ့ restriction နဲ့ microhaemorrhage နှစ်ခုကို တစ်ပြိုင်တည်း ပြထားတယ်** — infarct ဖြစ်ပြီးနောက် သွေးထွက်လာတာ (haemorrhagic transformation) ဆိုတဲ့ အခြေအနေမှာ ဒီနှစ်ခု တွဲတွေ့တယ်။")

s(47,"MRI Sequence ၄ မျိုး — a · b · c · d",
  core="**ခေါင်းစဉ် မပါဘူး။** လူနာတစ်ဦးကို **sequence ၄ မျိုးနဲ့ ရိုက်ပြီး ဘေးချင်းယှဉ်ထားတာ** — (a) T2 · (b) FLAIR ပုံစံ · (c) DWI (တောက်ဖြူ) · (d) ADC map။ **တစ်ခုတည်းနဲ့ မဆုံးဖြတ်ဘဲ အားလုံး တွဲဖတ်ရတယ်** ဆိုတာ ဒီ slide ရဲ့ သဘောတရားပါ။")

s(48,"Have a nice day", core="နိဂုံး slide — ဦးနှောက် ကာတွန်းပုံ။")

C = {
  "title": "09 · Neuro Imaging",
  "subtitle": "48 slides · US · CT · MRI sequence တစ်ခုချင်းက ဘာပြလဲ · MCQ core ideas",
  "abbrev": {
    "ICH": "Intracranial Haemorrhage", "SAH": "Subarachnoid Haemorrhage",
    "EDH": "Extradural Haematoma", "SDH": "Subdural Haematoma",
    "MCA": "Middle Cerebral Artery", "T1WI": "T1-Weighted Image",
    "T2WI": "T2-Weighted Image", "FLAIR": "Fluid-Attenuated Inversion Recovery",
    "DWI": "Diffusion-Weighted Imaging", "ADC": "Apparent Diffusion Coefficient",
    "TOF": "Time-of-Flight", "MRA": "Magnetic Resonance Angiography",
    "SWAN": "Susceptibility-Weighted Angiography",
    "NICU": "Neonatal Intensive Care Unit", "CSF": "Cerebrospinal Fluid",
    "BRAVO": "Brain Volume Imaging",
  },
  "top": [
    "**US brain က မွေးကင်းစမှာပဲ ရတယ် — fontanelle ပွင့်နေမှ အသံလှိုင်း ဝင်လို့** (slide 4–6)",
    "**CT ရဲ့ အားသာချက် = မြန်တာ (15–20 မိနစ်) · အားနည်းချက် = ရောင်ခြည် နဲ့ contrast** (slide 11)",
    "**CT indication — trauma · haemorrhage · skull fracture · hydrocephalus · stroke** (slide 12)",
    "**ICH ၆ မျိုး — သွေးက ဘယ်အလွှာမှာ စုနေလဲ ဆိုတာနဲ့ ခွဲတယ်** (slide 21)",
    "🔴 **EDH = biconvex (suture ကို မကျော်နိုင်လို့) · SDH = crescent (ဟန့်တားတာ မရှိလို့)** (slide 24, 25)",
    "**SAH = cistern နဲ့ fissure တွေ ဖြူသွားတာ · ပုံမှန် calcification နဲ့ မမှားစေနဲ့** (slide 23)",
    "**Infarct = ပိုမည်း · Haemorrhage = ပိုဖြူ (CT မှာ)** (slide 22, 26)",
    "🔴 **T1 = ရေ မည်း (anatomy) · T2 = ရေ ဖြူ (ရောဂါ) · FLAIR = T2 ဒါပေမယ့် CSF ကို ဖျောက်ထား** (slide 31, 33, 34)",
    "🔴 **Acute infarct = DWI ဖြူ + ADC မည်း။ DWI တစ်ခုတည်းနဲ့ မဆုံးဖြတ်နဲ့** (slide 42)",
    "**DWI က CT မပေါ်သေးတဲ့ infarct ကို နာရီပိုင်းအတွင်း ပြနိုင်တယ်** (slide 43)",
    "**TOF MRA — ဆေးရည် မထိုးဘဲ သွေးကြောကို ပြတယ် (ရွေ့နေတဲ့ သွေးက ဖြူ)** (slide 37)",
    "**SWAN = သွေးထွက်/microbleed အတွက် အထိရှဆုံး** (slide 44, 45)",
    "**Contrast T1 မှာ စွဲတာ = blood-brain barrier ပျက်နေပြီ** (slide 39)",
  ],
  "foot": "09 Neuro Imaging · 48 slides · slide မှာ ရေးထားတာကို ပြန်မကူးဘဲ ရှင်းပြထားတယ်။ ပုံသက်သက် slide တွေကို တစ်ကြောင်းတည်းနဲ့ ဖြတ်ထားတယ်။",
  "slides": S,
}
json.dump(C, open(__file__.replace(".py", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("slides:", len(S), "| key:", sum(1 for v in S.values() if v.get("key")))
