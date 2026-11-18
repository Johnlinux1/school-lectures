# -*- coding: utf-8 -*-
# 04 GI — 109 slides. Claude reads the slides, Claude writes the Myanmar (TASTE #75).
# Rule: only what is ON the slide goes in points[]. Added exam knowledge goes in high[] (🌟 box).
import json
S = {}
def s(n, t, core=None, points=None, high=None, trap=None, key=False):
    S[str(n)] = {k: v for k, v in
                 dict(t=t, core=core, points=points or [], high=high or [], trap=trap or [], key=key).items() if v}

s(1,"GI Tract ၏ အနာတမီ",
  core="အစာအိမ်လမ်းကြောင်း တစ်ခုလုံးကို ပုံနဲ့ ပြထားတယ် — ပါးစပ်ကနေ စအိုအထိ။",
  points=["ဘယ်ဘက်ပုံ — Salivary glands · Oral cavity · Pharynx · Esophagus · Liver · Gallbladder · Pancreas · Stomach · Duodenum · Colon · Cecum · Appendix · Rectum · Anus",
          "အပေါ်ညာပုံ — Esophagus · Stomach · Duodenum · **Jejunum** နဲ့ **Ileum** · Colon · Appendix · Rectum",
          "အောက်ညာပုံ — Anatomy of Large Intestine — Ascending colon · Hepatic flexure · Transverse colon · Splenic flexure · Descending colon · Sigmoid colon · Cecum · Rectum"])

s(2,"Imaging Modalities ၅ မျိုး", key=True,
  core="GI ကို ကြည့်လို့ရတဲ့ နည်းလမ်း ၅ မျိုး။",
  points=["**Plain film**","**Fluoroscopy**","**Ultrasound**","**CT**","**MRI**"],
  high=["Plain film က **လေ (obstruction, perforation)** အတွက်။ Fluoroscopy က **အတွင်းနံရံ (mucosa)** အတွက်။ CT က **နံရံအပြင်ဘက် ပျံ့နှံ့မှု (staging)** အတွက်။"])

s(3,"Fluoroscopy — သုံးတဲ့ ဆေးရည်နဲ့ ဖလင်",
  core="Barium မျိုပြီး တိုက်ရိုက်ကြည့်တာ။ **အပေါက်ရှိမယ် သံသယဆိုရင် barium မသုံးရ**။",
  points=["**Contrast : Barium sulfate mixture**","**If suspected leakage use water soluble contrast agent**",
          "**Fluoroscopy** (တိုက်ရိုက်ကြည့်)","**Spot film** (တစ်ချက်ချင်း ရိုက်)","**Overhead film** (အပေါ်ကနေ ရိုက်)"],
  high=["🔴 **Barium က peritoneum ထဲ ပေါက်ကျရင် barium peritonitis ဖြစ်ပြီး သေနိုင်တယ်။** ဒါကြောင့် perforation သံသယရှိရင် **water-soluble contrast (Gastrografin)** ကိုပဲ သုံးရတယ်။ ဒါ အမေးအများဆုံး ထောင်ချောက်။"])

s(4,"Fluoroscopy — အားသာချက် နဲ့ အားနည်းချက်", key=True,
  core="အားသာချက်က **တိုက်ရိုက်၊ လှုပ်ရှားမှု မြင်ရ**။ အားနည်းချက်က **ဓာတ်ရောင်ခြည်နဲ့ လူကျွမ်းကျင်မှု လိုတာ**။",
  points=["**Advantage**","· **See mucosal / intraluminal lesion** (အတွင်းနံရံ ရောဂါ မြင်ရ)",
          "· **Real time** (တိုက်ရိုက်)","· **Dynamic study [anatomy and movement]** (ပုံသဏ္ဌာန်ရော လှုပ်ရှားမှုရော)",
          "**Disadvantage**","· **Radiation**","· **Contrast use: barium or water soluble contrast**",
          "· **Need experience of performer**"],
  high=["**Fluoroscopy က CT မလုပ်ပေးနိုင်တာ တစ်ခု လုပ်ပေးတယ် — လှုပ်ရှားမှု (motility)။** Achalasia လို ရောဂါမျိုးက ဒီနည်းနဲ့ပဲ ရှာလို့ရတယ်။"])

s(5,"Abnormal Barium Study ၏ ပုံစံ ၅ မျိုး", key=True,
  core="🔴 **Barium ပုံ မမှန်ရင် ဒီ ၅ မျိုးထဲက တစ်မျိုးပဲ ဖြစ်မယ်။ ဒါက GI radiology တစ်ခုလုံးရဲ့ အခြေခံ ဘာသာစကား။**",
  points=["**Intrinsic filling defect** — **Polyp or malignancy** (အတွင်းက အရာက barium နေရာ ယူထား)",
          "**Narrowing of lumen** — **Stenosis, circumferential mass** (ပြွန် ကျဉ်းသွား)",
          "**Outpouching lesion** — **Ulcer, diverticulum** (အပြင်ဘက်ကို ဖောင်းထွက်)",
          "**Extrinsic pressure effect** (အပြင်က အရာ ဖိထား)",
          "**Leakage of contrast (extravasation)** (barium ယိုထွက်)",
          "ညာဘက်ပုံ — A မှ E အထိ ပုံစံ ၅ မျိုးကို ပုံကြမ်းနဲ့ ပြထား"],
  high=["🔴 **မှတ်နည်း — ထဲကို ဝင်နေရင် filling defect (အကျိတ်)၊ အပြင်ကို ထွက်နေရင် ulcer/diverticulum၊ ဘေးက ဖိထားရင် extrinsic။**"])

s(6,"Intrinsic vs Extrinsic — ထောင့် (angle) နဲ့ ခွဲနည်း", key=True,
  core="🔴 **အကျိတ်နဲ့ နံရံ ဆုံတဲ့ ထောင့်ကို ကြည့်ပါ — ချွန်ရင် အတွင်းက၊ ကျယ်ရင် အပြင်က။**",
  points=["**Mucosal (အတွင်းနံရံ)** — **acute angle** (ထောင့် ချွန်)",
          "**Submucosal (နံရံအောက်)** — **less acute angle** (ထောင့် နည်းနည်း ကျယ်)",
          "**Extrinsic (အပြင်က ဖိ)** — **obtuse angle, smooth surface** (ထောင့် ကျယ်၊ မျက်နှာပြင် ချောမွေ့)",
          "ဘယ်ဘက်ပုံ — မြှားဝါနဲ့ **Acute angle** ကို ညွှန်ပြ","ညာဘက်ပုံ — မြှားဝါနဲ့ **Obtuse angle, smooth surface** ကို ညွှန်ပြ"],
  high=["🔴 **Acute angle = mucosal lesion (polyp, carcinoma)။ Obtuse angle + ချောမွေ့ = extrinsic (အပြင်က အကျိတ်/အင်္ဂါက ဖိနေတာ)။** ဒါ တိုက်ရိုက် မေးတယ်။"])

s(7,"Stenosis vs Annular Lesion",
  core="နှစ်ခုလုံး ပြွန်ကျဉ်းစေတယ်။ **အနားသတ် ချောမွေ့လား မညီညာလား** နဲ့ ခွဲရတယ်။",
  points=["ဘယ်ဘက် ၂ ချပ် — ရှည်လျားပြီး ချောမွေ့တဲ့ ကျဉ်းမှု (stenosis)",
          "ညာဘက် ၂ ချပ် — တိုတောင်းပြီး အနားသတ် ရုတ်တရက်ပြတ်တဲ့ ကျဉ်းမှု (annular lesion)"],
  high=["**Benign stenosis** — ရှည်၊ အနားသတ် ချောမွေ့၊ တဖြည်းဖြည်း ကျဉ်းသွား။",
        "**Malignant (annular)** — တို၊ အနားသတ် ရုတ်တရက် ပြတ် (shouldering)၊ မညီညာ — ဒါက **apple core** (slide 91)။"])

s(8,"Fluoroscopy Study ၄ မျိုး — ဘယ်အထိ ကြည့်လဲ", key=True,
  core="🔴 **Study တစ်ခုချင်းစီက ဘယ်အစိတ်အပိုင်း ကြည့်လဲ ဆိုတာ တိတိကျကျ မှတ်ရမယ်။ တိုက်ရိုက် မေးတယ်။**",
  points=["1. **Barium swallowing (esophagography)** — swallowing function, **oropharynx, hypopharynx, esophagus, EG junction, fundus and cardia of stomach**",
          "2. **Upper GI series (Barium meal)** — **esophagus, EG junction, stomach, duodenum, duodenojejunal junction**",
          "3. **Barium meal follow through** — upper GI series **+ jejunum, ileum, IC valve**",
          "4. **Barium enema** — **rectum, descending, transverse, ascending colon, cecum, appendix, IC valve, terminal ileum**"],
  high=["🔴 **အလွတ်မှတ်နည်း — Swallow = လည်ချောင်း+အစာပြွန်။ Meal = အစာအိမ်+duodenum။ Follow through = small bowel။ Enema = large bowel။**",
        "**Terminal ileum ကို နည်းလမ်း ၂ ခုနဲ့ ရောက်နိုင်တယ် — follow through (အပေါ်ကနေ) နဲ့ enema (အောက်ကနေ)။**"])

s(9,"Barium Swallowing",
  core="အစာပြွန်ကို ကြည့်တာ။ **မျိုချနိုင်မနိုင် (function) ပါ တစ်ခါတည်း ကြည့်လို့ရတယ်**။",
  points=["**Evaluate esophagus**","**Swallowing function**","**Contrast** — Barium sulphate · Water-soluble contrast",
          "**Spot Films**","**Overhead Films**",
          "ညာဘက်ပုံ — အစာပြွန် အနာတမီ — Oropharynx · Epiglottis · Piriform recess · Cricopharyngeal constriction · **Aortic constriction** · Left main bronchus · **Inferior esophageal sphincter** · Diaphragm · Fundus of stomach"],
  high=["အစာပြွန်မှာ သဘာဝအရ **ကျဉ်းတဲ့နေရာ ၃ ခု** ရှိတယ် — **cricopharyngeus · aortic arch · left main bronchus (နဲ့ diaphragm)**။ **Foreign body တွေ ဒီနေရာတွေမှာ တိတယ်။**"])

s(10,"Small Bowel — ပုံမှန် အတိုင်းအတာများ", key=True,
  core="🔴 **ကိန်းဂဏန်း ၃ ခု — အချင်း ၃ စင်တီမီတာအောက်၊ fold ၃ mm အောက်၊ ၄ နာရီအတွင်း colon ရောက်ရမယ်။**",
  points=["**Small bowels: diameter ≤ 3 cm, fold ≤ 3 mm**","**Small bowel transit time within 4 hours**",
          "**Folds: feathery appearance** — **jejunum > ileum** (jejunum မှာ fold ပိုများ)",
          "**Jejunum: LUQ (ဘယ်အပေါ်)၊ ileum: RLQ (ညာအောက်)**",
          "**Spot films : same as upper GI series**","**Serial films : 15 mins, 30 mins, 1 hr ….**"],
  high=["🔴 **Jejunum နဲ့ ileum ခွဲနည်း — jejunum က ဘယ်အပေါ်၊ fold များ၊ အမွေးအမှင်ပုံ (feathery)။ Ileum က ညာအောက်၊ fold နည်း၊ ချောမွေ့။**"])

s(11,"Upper GI Series — Spot Films",
  core="Barium မျိုပြီး အစာအိမ်ကို ထောင့်စုံကနေ တစ်ချက်ချင်း ရိုက်ထားတာ။",
  points=["Fluoroscopy spot film ၁၂ ချပ်","အစာပြွန်၊ အစာအိမ် (fundus, body, antrum)၊ duodenum ကို ထောင့်အမျိုးမျိုးကနေ ရိုက်ထား",
          "အချို့ပုံမှာ barium ပါးပါးလွှမ်းပြီး လေဖြင့် ဖောင်းထား (double contrast) — mucosa အသေးစိတ် မြင်ရ"])

s(12,"Upper GI Series — Spot Films (ဆက်)",
  core="အပေါ် slide နဲ့ တူညီတဲ့ ပုံစုံ — ထောင့်များစွာကနေ ရိုက်ရတဲ့ အကြောင်းရင်းကို ပြတာ။",
  points=["Fluoroscopy spot film ၁၂ ချပ် (slide 11 နှင့် တူ)"],
  high=["အစာအိမ်မှာ **ထောင့်တစ်ခုတည်းနဲ့ မလုံလောက်ဘူး** — barium က မြေဆွဲအားအတိုင်း ရွေ့လို့ လူနာကို လှည့်ပြီး ထောင့်စုံ ရိုက်ရတယ်။"])

s(13,"Upper GI Series — Spot Films (ဆက်လက်)",
  core="ထပ်မံ spot film များ — အစာအိမ်နဲ့ duodenum ကို အနီးကပ်။",
  points=["Fluoroscopy spot film ၆ ချပ်","အစာအိမ် အတွင်းနံရံ (rugae) နဲ့ duodenal cap ကို မြင်ရ"])

s(14,"Upper GI Series — Overhead Films",
  core="အပေါ်ကနေ ရိုက်တဲ့ ဖလင်ကြီး — အစာအိမ်တစ်ခုလုံးနဲ့ duodenum ကို တစ်ပြင်တည်း မြင်ရ။",
  points=["Overhead film ၂ ချပ်","အစာအိမ်၊ duodenal C loop နဲ့ jejunum အစပိုင်း မြင်ရ",
          "လက်ရေးမှတ်ချက် — **nothing by mouth after 10 pm** (ည ၁၀ နာရီနောက်ပိုင်း ဘာမှ မစားရ)"],
  high=["Upper GI series မလုပ်ခင် **အနည်းဆုံး ၆ နာရီ အစာရှောင်ရမယ်** — အစာအိမ်ထဲ အစာကျန်ရင် filling defect လို ထင်ရပြီး အကျိတ်နဲ့ မှားတတ်တယ်။"])

s(15,"Barium Meal Follow Through", key=True,
  core="Small bowel ကို ကြည့်တဲ့ study။ **Barium က colon ရောက်တဲ့အထိ အချိန်ယူပြီး ဆက်ရိုက်တာ**။",
  points=["**Long GI study or Small bowel series**","**NPO at least 6 hr** (အနည်းဆုံး ၆ နာရီ အစာရှောင်)",
          "**Barium / water soluble contrast**","**Terminate when barium reach colon** (colon ရောက်ရင် ရပ်)",
          "**Indications: suspected small bowel lesions**","· **Chronic abdominal pain**","· **Palpable mass**",
          "· **Chronic diarrhea**","· **Unexplained blood loss**"],
  high=["🔴 **Small bowel ရောဂါ သံသယရှိရင် ရွေးရမယ့် study — barium meal follow through။** Endoscopy က small bowel အလယ်ပိုင်းကို မရောက်နိုင်လို့။"])

s(16,"Follow Through — Serial Films (15 နှင့် 30 မိနစ်)",
  core="Barium ရွေ့သွားတာကို အချိန်အလိုက် လိုက်ရိုက်တာ။",
  points=["ဘယ်ဘက် — **15 mins** ဖလင်","ညာဘက် — **30 mins** ဖလင်",
          "အချိန်ကြာလာတာနဲ့အမျှ barium က small bowel ထဲ ပိုပြီး အဝေးရောက်သွား"])

s(17,"Follow Through — Serial Films (ဆက်)",
  core="တူညီတဲ့ serial films — small bowel loop တွေ ပြည့်လာတာ မြင်ရတယ်။",
  points=["**15 mins** နဲ့ **30 mins** ဖလင် ၂ ချပ် (slide 16 နှင့် တူ)"])

s(18,"Barium Enema",
  core="အောက်ကနေ barium ထည့်ပြီး large bowel ကြည့်တာ။",
  points=["ခေါင်းစဉ် slide — **Barium enema**"])

s(19,"Barium Enema — Contraindications ၅ ခု", key=True,
  core="🔴 **ဒီ ၅ ခုရှိရင် barium enema လုံးဝ မလုပ်ရ။ အူပေါက်ပြီး သေနိုင်တယ်။**",
  points=["**Bowel perforation**","**Peritonitis**","**Severely acute inflammatory bowel disease**",
          "**Toxic megacolon**","**Recent rectal biopsy using large forceps**"],
  high=["🔴 **စာရင်းလိုက် အမေးများဆုံး slide တစ်ခု။ ၅ ခုလုံး အလွတ်ရအောင် ကျက်ပါ။**",
        "မှတ်နည်း — **အူနံရံ ပါးနေတာ သို့ ပေါက်ပြီးသား ဖြစ်နေတာ အားလုံး contraindication**။"],
  trap=["**Recent rectal biopsy** က မမေ့တတ်ဘူး — forceps ကြီးနဲ့ ယူထားရင် နံရံ ပါးနေလို့ barium ဖိအားနဲ့ ပေါက်သွားနိုင်တယ်။"])

s(20,"Barium Enema — Contraindications (ထပ်မံ)",
  core="ဆရာက ဒီ slide ကို ၂ ခါ ပြထားတယ် — အရေးကြီးတဲ့ သဲလွန်စ။",
  points=["**Bowel perforation**","**Peritonitis**","**Severely acute inflammatory bowel disease**",
          "**Toxic megacolon**","**Recent rectal biopsy using large forceps**"],
  high=["Slide 19 နဲ့ အတူတူ ပြန်ပြထားတာ — **စာမေးပွဲမှာ ပါဖို့ များတယ်**။"])

s(21,"Barium Sulfate Mixture နဲ့ Rectal Tube",
  core="Barium enema လုပ်ဖို့ သုံးတဲ့ ကိရိယာများ။",
  points=["ဘယ်ဘက် — fluoroscopy စက်ပုံ","ညာဘက် — **rectal tube (enema tip)** ပုံ၊ ဘေးမှာ အပေါက်များ ပါ"])

s(22,"Double Contrast Barium Enema — Supine နဲ့ Prone", key=True,
  core="**Barium (အဖြူ) နဲ့ လေ (အမည်း) နှစ်ခုလုံး သုံးတာ** — mucosa ကို အသေးစိတ်ဆုံး မြင်ရတယ်။",
  points=["ဘယ်ဘက် — **supine** (ပက်လက်အိပ်)","ညာဘက် — **Prone** (မှောက်အိပ်)",
          "Colon တစ်ခုလုံး barium ပါးပါးလွှမ်းပြီး လေနဲ့ ဖောင်းနေ","Appendix ကိုပါ မြင်ရ"],
  high=["🔴 **Double contrast က polyp သေးသေးလေးတွေ ရှာဖို့ single contrast ထက် အများကြီး ပိုကောင်းတယ်။** ဒါကြောင့် screening အတွက် ဒါကို သုံးတယ်။",
        "လူနာကို လှည့်ရတဲ့ အကြောင်းရင်း — **barium က မြေဆွဲအားအတိုင်း ရွေ့တယ်။ လှည့်မှ colon အပိုင်းတိုင်း အလှည့်ကျ လွှမ်းတယ်။**"])

s(23,"Double Contrast Barium Enema — Lateral Decubitus",
  core="ဘေးစောင်း အိပ်ပြီး ရိုက်တာ — အပေါ်ရောက်နေတဲ့ အူပိုင်းက လေနဲ့ ပြည့်ပြီး အကောင်းဆုံး မြင်ရတယ်။",
  points=["ဘယ်ဘက် — **Lt. Lateral decubitus** (ဘယ်ဘက်စောင်းအိပ်)",
          "ညာဘက် — **Rt. Lateral decubitus** (ညာဘက်စောင်းအိပ်)",
          "လက်ရေးမှတ်ချက် — **Better**"],
  high=["**ဘယ်ဘက်စောင်းအိပ်ရင် ညာဘက် (ascending) colon က အပေါ်ရောက်ပြီး လေပြည့်လို့ ကောင်းကောင်းမြင်ရတယ်။ ညာဘက်စောင်းအိပ်ရင် ပြောင်းပြန်။**"])

s(24,"Double Contrast Barium Enema — Lateral Decubitus (ထပ်မံ)",
  core="တူညီတဲ့ ရိုက်ကွက် — Lt နဲ့ Rt lateral decubitus။",
  points=["**Lt. Lateral decubitus** နဲ့ **Rt. Lateral decubitus** (slide 23 နှင့် တူ)"])

s(25,"Barium Enema Spot Films — Rectum · Flexures",
  core="Colon ရဲ့ အပိုင်းတစ်ခုချင်းစီကို အနီးကပ် ရိုက်ထားတာ။",
  points=["ဘယ်ဘက် — **Rectum** (spot film at rectum)","အလယ် — **Hepatic flexure** (ညာဘက် ကွေ့)",
          "ညာဘက် — **Splenic flexure** (ဘယ်ဘက် ကွေ့)"],
  high=["**Splenic flexure က hepatic flexure ထက် ပိုမြင့်တယ်** — ပုံမှန်ပါ။ ဒါကို ရောဂါလို့ မမှတ်ပါနဲ့။"])

s(26,"Barium Enema Spot Films — Caecum · Sigmoid",
  core="Caecum နဲ့ sigmoid colon ကို အနီးကပ် ရိုက်ထားတာ။",
  points=["ဘယ်ဘက် — **Caecum** (spot film at caecum)","ညာဘက် — **Sigmoid colon**",
          "Sigmoid မှာ လိမ်ကွေ့နေတဲ့ အပိုင်း မြင်ရ"],
  high=["**Sigmoid colon က လိမ်ကွေ့နေလို့ ထောင့်အမျိုးမျိုးကနေ ရိုက်မှ ရောဂါ မလွတ်ဘူး** — အထူးသဖြင့် diverticulum နဲ့ carcinoma အဖြစ်များတဲ့ နေရာ။"])

s(27,"Ileocecal Valve နဲ့ Terminal Ileum",
  core="Small bowel နဲ့ large bowel ဆုံတဲ့ နေရာ — ရောဂါများစွာ ဒီမှာ စတယ်။",
  points=["ခေါင်းစဉ် — **Ileocecal valve & terminal ileum**","Spot film ၂ ချပ်",
          "IC valve ကနေ barium က terminal ileum ထဲ ပြန်ဝင်နေတာ မြင်ရ"],
  high=["🔴 **Terminal ileum က Crohn's disease နဲ့ TB ရဲ့ အဖြစ်အများဆုံး နေရာ** (slide 77 ကြည့်)။ ဒါကြောင့် barium enema တိုင်းမှာ ဒီနေရာကို မဖြစ်မနေ ကြည့်ရတယ်။"])

s(28,"Disease of Esophagus",
  core="အစာပြွန် ရောဂါများ အပိုင်း စတင်ခြင်း။",
  points=["ခေါင်းစဉ် slide — **Disease of esophagus**"])

s(29,"CA Esophagus — အမျိုးအစားနဲ့ ပုံစံ ၄ မျိုး", key=True,
  core="🔴 **အများစုက SCC (squamous cell carcinoma)။ Barium မှာ ပုံစံ ၄ မျိုး ပေါ်တယ်။**",
  points=["**Most are SCC (squamous cell carcinoma)**","**Radiologic pattern:**",
          "· **Polypoid type** (အထဲကို ထွက်နေ)","· **Infiltrative type** (နံရံထဲ စိမ့်ဝင်၊ ရှည်ကျဉ်း)",
          "· **Ulcerative type** (အနာကြီး)","· **Varicoid type** (varices နဲ့ တူ)"],
  high=["🔴 **ပုံစံ ၄ မျိုး အလွတ်ကျက် — Polypoid · Infiltrative · Ulcerative · Varicoid။**",
        "**SCC က အပေါ်ပိုင်း/အလယ်ပိုင်း (upper–middle third)၊ adenocarcinoma က အောက်ပိုင်း (lower third, Barrett ကနေ)။**"])

s(30,"CA Esophagus — Ulcerative နဲ့ Polypoid Type",
  core="ပုံစံ ၂ မျိုးကို ဘေးချင်းယှဉ်ပြထားတယ်။",
  points=["ဘယ်ဘက် — **Ulcerative type**၊ မြှားနဲ့ ညွှန်ပြ၊ barium အကျိုင်း ဝင်နေတဲ့ အနာ",
          "ညာဘက် — **Polypoid type**၊ ပြွန်ထဲကို ထိုးထွက်နေတဲ့ အလုံး၊ barium ကို ဖယ်ထား (filling defect)"])

s(31,"CA Esophagus — Infiltrative Type",
  core="နံရံထဲ စိမ့်ဝင်သွားလို့ **ပြွန်က ရှည်ရှည် ကျဉ်းသွားတယ်**။",
  points=["CA esophagus ဖလင် ၃ ချပ်","ပြွန်က ရှည်လျားစွာ ကျဉ်းနေပြီး အနားသတ် မညီညာ",
          "စာတန်း — **Infiltrative type**"],
  high=["**Infiltrative type မှာ အထက်ပိုင်းက ဖောင်းနေတယ် (proximal dilatation)** — အပိတ်ကြောင့်။"])

s(32,"Barium Swallow — CA Oesophagus (Lower Third)",
  core="အောက်ပိုင်း ၁/၃ မှာ **polypoid + ulcerated mass**။",
  points=["Barium swallow spot film","အစာပြွန် အောက်ပိုင်းမှာ အလုံးကြီး၊ အလယ်မှာ အနာ ဝင်နေ",
          "ခေါင်းစဉ် — **Barium Swallow (CA oesophagus lower third polypoid ulcerated mass)**"])

s(33,"Barium Swallow — CA Oesophagus",
  core="အစာပြွန် အလယ်ပိုင်းမှာ အနားသတ် မညီညာတဲ့ ကျဉ်းမှု။",
  points=["Barium swallow ဖလင်","ကျဉ်းနေတဲ့ အပိုင်းက **အနားသတ် ခြစ်ရာထင်နေသလို မညီညာ (irregular)**",
          "အထက်ပိုင်း အနည်းငယ် ဖောင်းနေ","စာတန်း — Barium swallow - CA oesophagus"],
  high=["**Malignant stricture ရဲ့ ၃ ချက် — တို · အနားသတ်မညီညာ · ရုတ်တရက်ပြတ် (shoulder)။** Benign stricture က ရှည်ပြီး ချောမွေ့တယ်။"])

s(34,"Barium Swallow — CA Oesophagus (ထပ်မံ)",
  core="တူညီတဲ့ လူနာ — polypoid ulcerated mass။",
  points=["Barium swallow spot film (slide 32 နှင့် တူ)",
          "ခေါင်းစဉ် — Barium Swallow (CA oesophagus lower third polypoid ulcerated mass)"])

s(35,"Barium Swallow — CA Oesophagus (ဆက်)",
  core="တစ်ဆက်တည်း ဖလင် — ကျဉ်းနေတဲ့ အပိုင်းကို ထပ်ပြထား။",
  points=["Barium swallow ဖလင်","အနားသတ် မညီညာတဲ့ ကျဉ်းမှု","စာတန်း — Barium swallow - CA oesophagus"])

s(36,"Varicoid CA vs Esophageal Varices", key=True,
  core="🔴 **နှစ်ခုလုံး တွန့်ကွေးနေတဲ့ အရိပ် ပေါ်တယ် — ဒါပေမဲ့ တစ်ခုက ကင်ဆာ၊ တစ်ခုက သွေးကြောဖောင်း။ ခွဲရမယ်။**",
  points=["ဘယ်ဘက် — **Varicoid type** (CA esophagus)၊ မြှား ၂ ခုနဲ့ ညွှန်ပြ",
          "ညာဘက် — **Esophageal varices**","အလယ်မှာ မြှားဝါ ၂ ဖက်ညွှန် — နှစ်ခု ယှဉ်ကြည့်ရန်",
          "လက်ရေးမှတ်ချက် — **irregular outline, not well-defined margin** (varicoid CA ရဲ့ လက္ခဏာ)"],
  high=["🔴 **Varicoid CA — အနားသတ် မညီညာ၊ တည်နေရာ မပြောင်း၊ ခက်မာနေ။**",
        "🔴 **True varices — အနားသတ် ချောမွေ့၊ **အသက်ရှူတာနဲ့ Valsalva လုပ်တာနဲ့ ပုံပြောင်းတယ်** (slide 38)။**",
        "မှတ်နည်း — **ပြောင်းလဲရင် varices၊ မပြောင်းရင် ကင်ဆာ။**"])

s(37,"CA Oesophagus — CT",
  core="CT က **နံရံအပြင်ဘက် ဘယ်လောက် ပျံ့သွားပြီလဲ** ဆိုတာ ပြတယ် — barium က မပြနိုင်တာ။",
  points=["Contrast CT axial (ရင်ဘတ်)","မြှားဝါနဲ့ ညွှန်ပြ",
          "စာတန်း — **Esophageal cancer invading surrounding mediastinal structures**",
          "လက်ရေးမှတ်ချက် — **CECT** (contrast-enhanced CT)"],
  high=["🔴 **Barium က အတွင်းနံရံပဲ ပြတယ်။ Staging (ဘယ်လောက် ပျံ့သွားပြီလဲ) ကတော့ CT ပဲ ပြောနိုင်တယ်။** ဒါ အမေးများ။"])

s(38,"Esophageal Varices", key=True,
  core="🔴 **Worm-like (တီကောင်ပုံ) filling defect — ဒါ varices ရဲ့ buzzword။**",
  points=["ဘယ်ဘက် — barium swallow၊ တွန့်ကွေးနေတဲ့ အရိပ်များ","ညာဘက် — အနီးကပ်၊ မြှားနဲ့ **Varices** ကို ညွှန်ပြ",
          "**Worm-liked filling defect: serpiginous**","**Well seen in mucosal-relief view** (barium ပါးပါးလွှမ်းတဲ့ ပုံမှာ အကောင်းဆုံးမြင်ရ)",
          "**Change during respiration and valsalva** (အသက်ရှူတာ/Valsalva နဲ့ ပုံပြောင်းတယ်)"],
  high=["🔴 **Varices က portal hypertension ကြောင့် — အဓိက အကြောင်းရင်းက liver cirrhosis။**",
        "**Mucosal-relief view မှာ အကောင်းဆုံး မြင်ရတာက barium ပါးပါးလွှမ်းမှ တွန့်ကွေးမှုတွေ ပေါ်လို့။ Barium အပြည့်ဖြည့်ထားရင် ပျောက်သွားတယ်။**"])

s(39,"Leiomyoma — Benign Submucosal Tumour", key=True,
  core="**နံရံအောက် (submucosal) မှာ ဖြစ်တဲ့ အကျိတ်ဆိုးမဟုတ်။ မျက်နှာပြင် ချောမွေ့ပြီး ထောင့်က less acute။**",
  points=["ဘယ်ဘက် — barium ဖလင်၊ မြှားများနဲ့ ချောမွေ့တဲ့ အလုံးကို ညွှန်ပြ",
          "ညာဘက် — intrinsic/extrinsic ပုံကြမ်း၊ **submucosal (less acute angle)** ကို အဝါရောင်ဘောင်နဲ့ ကွက်ပြထား",
          "**Leiomyoma : Benign tumor**","**Smooth submucosal mass**"],
  high=["🔴 **Leiomyoma က အစာပြွန်ရဲ့ အဖြစ်အများဆုံး benign tumour။**",
        "ခွဲနည်း — **Leiomyoma = ချောမွေ့ + submucosal (less acute angle)။ Carcinoma = မညီညာ + mucosal (acute angle)။**"])

s(40,"Leiomyoma (ထပ်မံ)",
  core="တူညီတဲ့ slide — submucosal mass ရဲ့ ထောင့်ကို ထပ်အလေးပေးထားတယ်။",
  points=["**Leiomyoma : Benign tumor · Smooth submucosal mass** (slide 39 နှင့် တူ)",
          "ပုံကြမ်းမှာ **submucosal** ကို အဝါရောင်ဘောင်နဲ့ ကွက်ပြထား"])

s(41,"Corrosive Esophagitis", key=True,
  core="အက်ဆစ်/အယ်ကာလီ သောက်မိလို့ အစာပြွန် လောင်ကျွမ်းတာ။ **ရှည်လျားတဲ့ ကျဉ်းမှု** ဖြစ်တယ်။",
  points=["**Acute stage: avoid esophagography** (စစချင်း barium မရိုက်ရ)",
          "**If necessary use water soluble contrast**","**Long segment of narrowing** (ရှည်လျားစွာ ကျဉ်း)",
          "**Irregular mucosa** (အတွင်းနံရံ မညီညာ)","**Mostly involve dependent areas** (အောက်ခြေ/ငုတ်နေတဲ့ နေရာများ)",
          "ညာဘက်ပုံ — မြှားနဲ့ **Irregular narrowing** ကို ညွှန်ပြ","လက်ရေးမှတ်ချက် — **suicidal tendency**"],
  high=["🔴 **Corrosive = ရှည်လျားတဲ့ ကျဉ်းမှု။ Carcinoma = တိုတောင်းတဲ့ ကျဉ်းမှု။** ဒါ ခွဲမေးတတ်တယ်။",
        "**Acute stage မှာ barium မသုံးရတဲ့ အကြောင်းရင်း — နံရံပါးနေလို့ ပေါက်နိုင်တယ်။**"],
  trap=["Corrosive injury ဖြစ်ပြီး **၁၅–၂၀ နှစ်အကြာမှာ SCC ဖြစ်နိုင်ခြေ တက်တယ်** — ရေရှည် စောင့်ကြည့်ရမယ်။"])

s(42,"Corrosive Gastritis",
  core="အက်ဆစ်/အယ်ကာလီက အစာအိမ်ကိုပါ လောင်ကျွမ်းစေတယ် — အစာအိမ် ကျုံ့ပြီး သေးသွားတယ်။",
  points=["Barium ဖလင် ၂ ချပ်","အစာအိမ်က ပုံပျက်ပြီး သေးနေ","အတွင်းနံရံ မညီညာ","ခေါင်းစဉ် — Corrosive Gastritis"],
  high=["Corrosive injury မှာ **antrum (အစာအိမ်အောက်ပိုင်း) က အထိခိုက်အများဆုံး** — gastric outlet obstruction ဖြစ်နိုင်တယ်။"])

s(43,"Candida Esophagitis", key=True,
  core="🔴 **Shaggy contour (မွေးထူထပ်သလို ကြမ်းတမ်းတဲ့ အနားသတ်) — ဒါ Candida ရဲ့ buzzword။**",
  points=["ဘယ်ဘက် — **Multiple plaque-like lesions** (အပြားလိုက် အကွက်များ)၊ မြှားနဲ့ ညွှန်ပြ",
          "ညာဘက် — **Shaggy contour : innumerable plaques and pseudomembranes**",
          "ခေါင်းစဉ် — **Infectious esophagitis : Candida esophagitis**"],
  high=["🔴 **Candida esophagitis = ခုခံအားကျဆင်းနေသူ (HIV, ကင်ဆာကုသနေသူ, steroid သုံးသူ)။**",
        "**Candida = plaque များ (shaggy)။ Herpes = ulcer သေးသေးများ (slide 44)။** ဒီ ၂ ခု ခွဲမေးတယ်။"])

s(44,"Herpes Esophagitis",
  core="**အနာသေးသေးလေးများစွာ (multiple small ulcers)** — Candida နဲ့ ဒီနေရာမှာ ကွာတယ်။",
  points=["Barium ဖလင်","မြှားများနဲ့ အနာသေးသေးလေးများကို ညွှန်ပြ","ခေါင်းစဉ် — **Herpes esophagitis : multiple small ulcers**"],
  high=["🔴 **Herpes = သီးခြားစီ ရှိနေတဲ့ ulcer သေးသေးများ၊ ကြားထဲက mucosa က ပုံမှန်။**",
        "**CMV နဲ့ HIV မှာတော့ ulcer က ကြီးပြီး နက်တယ် (giant ulcer)** — ဒါလည်း ခွဲစရာ တစ်ခု။"])

s(45,"Achalasia", key=True,
  core="🔴 **Bird-beak (ငှက်နှုတ်သီးပုံ) — ဒါ achalasia ရဲ့ buzzword။ အောက်က valve မပွင့်လို့ အပေါ်က ဖောင်းနေတာ။**",
  points=["**Abnormality of Auerbach plexus** (အာရုံကြောကွန်ရက် ချို့ယွင်း)",
          "**Fail to relaxation of lower esophageal sphincter** (အောက်က valve မပွင့်)",
          "**Bird-beak appearance**","**Dilated esophagus with absent of primary peristalsis** (ပြွန်ဖောင်း + လှုပ်ရှားမှု မရှိ)",
          "ညာဘက်ပုံ — မြှားနဲ့ **Dilated esophagus** နဲ့ **Bird beak appearance** ကို ညွှန်ပြ",
          "လက်ရေးမှတ်ချက် — **proximal dilatation** (အထက်ပိုင်း ဖောင်းတာ)"],
  high=["🔴 **Achalasia = Auerbach (myenteric) plexus ပျက်စီးမှု။ ဒါက pathology ရဲ့ အခြေခံ။**",
        "**Bird-beak က ချောမွေ့ပြီး တစ်ညီတည်း ကျဉ်းတယ်။ Carcinoma ရဲ့ ကျဉ်းမှုက မညီညာတယ်** — ဒါ ခွဲစရာ အဓိက အချက်။"],
  trap=["⚠️ **Pseudoachalasia — အောက်ပိုင်း carcinoma က achalasia လို ပုံစံ ဖန်တီးနိုင်တယ်။** အသက်ကြီးသူ၊ ရောဂါက ချက်ချင်းစတာ၊ ကိုယ်အလေးချိန် ကျတာဆိုရင် **endoscopy မဖြစ်မနေ လုပ်ရမယ်။**"])

s(46,"Achalasia — Normal နှင့် ယှဉ်ကြည့်ခြင်း",
  core="ပုံကြမ်းနဲ့ ယှဉ်ပြထားတယ် — ပုံမှန်က ပြွန်ပါးပါး၊ achalasia က အပေါ်ဖောင်းပြီး အောက်က ချွန်သွားတယ်။",
  points=["ဘယ်ဘက် — **Normal** — အစာပြွန် ပါးပါး၊ အစာအိမ်နဲ့ ချောမွေ့စွာ ဆက်နေ",
          "ညာဘက် — **Achalasia cardia** — အစာပြွန် အထက်ပိုင်း အလွန်ဖောင်း၊ အောက်ဆုံးမှာ ချွန်ပြီး ကျဉ်းသွား"])

s(47,"Achalasia — Barium Film",
  core="အစာပြွန်တစ်ခုလုံး ဖောင်းပြီး barium ဝေစည်နေတာ၊ အောက်ဆုံးမှာ ပါးသွားတယ်။",
  points=["Barium swallow ဖလင်","အစာပြွန် အလွန်ဖောင်းနေပြီး barium များစွာ ဝေစည်နေ",
          "မြှားဝါနဲ့ အောက်ဆုံး ချွန်နေတဲ့ နေရာကို ညွှန်ပြ"])

s(48,"Sigmoid Esophagus — Achalasia အဆင့်နောက်ဆုံး",
  core="ကြာရှည်တဲ့ achalasia မှာ အစာပြွန်က **sigmoid (S ပုံ) လိမ်ကွေ့သွားတယ်**။",
  points=["ဘယ်ဘက် — CXR၊ အစာပြွန် ဖောင်းပြီး လိမ်ကွေ့နေတာ ရင်ဘတ်ထဲမှာ မြင်ရ၊ စာတန်း **Sigmoid esophagus**",
          "ညာဘက် — barium spot film၊ စာတန်း **Achalasia**"],
  high=["**Achalasia ကြာရင် CXR သာမန်မှာတောင် ပေါ်တယ် — mediastinum ကျယ်တာ၊ air-fluid level၊ gastric bubble ပျောက်တာ။**"])

s(49,"Sliding Hiatus Hernia", key=True,
  core="အစာအိမ်အပေါ်ပိုင်းက **diaphragm အပေါက်ကနေ ရင်ဘတ်ထဲ တက်သွားတာ**။",
  points=["ဘယ်ဘက်ပုံကြမ်း — **Normal** (အပေါ်) နဲ့ **Hiatal Hernia** (အောက်)",
          "ပုံကြမ်းမှာ — Esophagus · Lower Esophageal Sphincter · Flap Valve · Diaphragm · Stomach · Pylorus · Duodenum",
          "ညာဘက် — barium ဖလင်၊ အစာအိမ်အပိုင်း diaphragm အထက်ရောက်နေတာ မြင်ရ"],
  high=["🔴 **Sliding (Type 1) က ၉၅% — EG junction ကိုယ်တိုင် အထက်တက်တယ်။ Rolling/paraoesophageal (Type 2) က EG junction နေရာမှာပဲ ရှိပြီး fundus က ဘေးကနေ တက်တယ်။**",
        "Sliding hernia က **GERD** ရဲ့ အဓိက အကြောင်းရင်း။"])

s(50,"Sliding Hernia — အမည်တပ်ထားသော ဖလင်",
  core="Diaphragm အထက်မှာ gastric fundus ရောက်နေတာကို အမည်တပ်ပြထားတယ်။",
  points=["Barium ဖလင် (lateral)","အမည်တပ်ချက် — **Esophagus** · **EG junction** · **Gastric fundus** · **Diaphragm**",
          "Gastric fundus က diaphragm ရဲ့ **အထက်** မှာ ရောက်နေ","စာတန်း — Sliding hernia"],
  high=["**Hernia ရှိကြောင်း အတည်ပြုနည်း — EG junction (Z line) က diaphragm အထက် ၂ စင်တီမီတာ ကျော်နေရမယ်။**"])

s(51,"Foreign Body — Opaque (Coin)",
  core="သတ္တုပစ္စည်းက X-ray မှာ **ဖြူဖြူ ပေါ်တယ်** — ကလေးတွေမှာ အဖြစ်များ။",
  points=["လည်ပင်း AP view X-ray","အလယ်မှာ **ဝိုင်းပြီး ဖြူနေတဲ့ ဒင်္ဂါးပြား** ရှင်းရှင်း မြင်ရ",
          "လက်ရေးမှတ်ချက် — **in child** (ကလေးမှာ)"],
  high=["ကလေး foreign body မျိုမိရင် **လည်ပင်း + ရင်ဘတ် + ဝမ်းဗိုက် ၃ နေရာလုံး ရိုက်ရမယ်** — ဘယ်အထိ ရောက်သွားပြီလဲ သိရအောင်။"])

s(52,"Coin in Esophagus vs Trachea", key=True,
  core="🔴 **AP ဖလင်မှာ ဒင်္ဂါးပြားက ဝိုင်းနေရင် အစာပြွန်ထဲ၊ မျဉ်းတန်းလို ပါးလျားနေရင် လေပြွန်ထဲ။**",
  points=["ပုံကြမ်း ၂ ခု","ဘယ်ဘက် — **Esophagus** — ဒင်္ဂါးပြားက **ဝိုင်းပြီး မြင်ရ** (coronal plane မှာ ပြားနေ)",
          "ညာဘက် — **Trachea** — ဒင်္ဂါးပြားက **မျဉ်းတန်းလို ပါးလျား မြင်ရ** (sagittal plane မှာ ပြားနေ)"],
  high=["🔴 **အကြောင်းရင်း — အစာပြွန်က ရှေ့နောက် ပြားနေတယ်၊ လေပြွန်က ဘေးတိုက် ပြားနေတယ်။ ဒင်္ဂါးပြားက ကျယ်တဲ့ဘက်ကို လိုက်ပြီး နေတယ်။**",
        "**AP မှာ ဝိုင်း = esophagus။ AP မှာ မျဉ်း = trachea။** ဒါ တိုက်ရိုက် မေးတဲ့ classic MCQ။"])

s(53,"Foreign Body — Fish Bone",
  core="ငါးရိုးက **radio-opaque ဆိုရင်** X-ray မှာ ပေါ်တယ် — များသောအားဖြင့် **C6 အဆင့်** မှာ တိတယ်။",
  points=["လည်ပင်း lateral X-ray","မြှားနဲ့ ညွှန်ပြထား","လက်ရေးမှတ်ချက် — **radio-opaque tubular structure at C6**"],
  high=["**C6 က cricopharyngeus ရှိတဲ့ အဆင့် — အစာပြွန်ရဲ့ အကျဉ်းဆုံး နေရာ။** ဒါကြောင့် foreign body အများဆုံး တိတဲ့ နေရာ။"],
  trap=["**ငါးရိုးအားလုံး X-ray မှာ မပေါ်ဘူး** — မျိုးစိတ်ပေါ်မူတည်တယ်။ မပေါ်ဘူးဆိုပြီး မရှိဘူးလို့ မဆိုနိုင်ဘူး။"])

s(54,"Gastric Ulcer — အခြေခံ ပုံသဏ္ဌာန်", key=True,
  core="**အနာက အပြင်ဘက်ကို တူးဝင်နေတာ** — ဒါကြောင့် barium က ထဲမှာ ဝင်ကျန်နေတယ်။",
  points=["ပုံကြမ်း ၂ ခု — **PROFILE VIEW** (ဘေးတိုက်) နဲ့ **EN FACE VIEW** (မျက်နှာချင်းဆိုင်)",
          "အမည်တပ်ချက် — **ulcer collar** · **ulcer crater** · **incisura** · **radiating folds**",
          "ခေါင်းစဉ်အောက် — **BENIGN GASTRIC ULCER**"],
  high=["🔴 **Profile view (ဘေးတိုက်) မှာ benign ulcer က နံရံမျဉ်းကို ကျော်ပြီး အပြင်ကို ထွက်နေတယ်။ ဒါက အရေးအကြီးဆုံး အချက်။**",
        "**En face (မျက်နှာချင်းဆိုင်) မှာတော့ barium ဝိုင်းလေး အဖြစ် မြင်ရပြီး fold တွေက ဗဟိုကို စုလာတယ်။**"])

s(55,"Benign Gastric Ulcer — လက္ခဏာများ", key=True,
  core="🔴 **Hampton's line နဲ့ ulcer collar — ဒါ benign ဆိုတာ ပြောတဲ့ အချက်တွေ။**",
  points=["**Ulcer crater** (အနာတွင်း)","**Edema** (ရောင်ရမ်းမှု)","**Profile view:**",
          "· **Hampton's line** (အနာအဝမှာ ပါးလွှာတဲ့ အမည်းမျဉ်း)","· **Ulcer collar : > 1 mm**",
          "· **Ulcer mound : filling defect** (အနားက ဖောင်းနေတာ)","**En face view: Halo defect**",
          "**Incisura** (အစာအိမ်နံရံ ခေါက်ဝင်နေတာ)","**Radiating fold** (အနာဆီ စုညွှန်နေတဲ့ အခေါက်များ)",
          "လက်ရေးမှတ်ချက် — lesser curvature မှာ ဖြစ်လေ့ရှိ၊ **Ulcer mound** ကို မြှားနဲ့ ညွှန်ပြ"],
  high=["🔴 **Hampton's line = benign ရဲ့ အယုံကြည်ရဆုံး လက္ခဏာ။** အနာအဝမှာ mucosa မထိခိုက်ဘဲ ကျန်နေလို့ ပါးလွှာတဲ့ မျဉ်း ပေါ်တာ။",
        "**Radiating folds က အနာအထိ တန်းရောက်ရင် benign။ အနာမရောက်ခင် ရပ်သွား/ထူလာရင် malignant။**"])

s(56,"Benign Gastric Ulcer — အဓိက ၃ ချက်", key=True,
  core="🔴 **Benign ulcer က နံရံမျဉ်းကို ကျော်ထွက်တယ်။ Malignant ulcer က မကျော်ဘူး။ ဒါက အခွဲအခြားအကြီးဆုံး။**",
  points=["**Ulcer crater protrude beyond gastric luminal outline** (အနာက အစာအိမ်နံရံမျဉ်းကို ကျော်ထွက်)",
          "**Smooth surface** (မျက်နှာပြင် ချောမွေ့)","**Improved in 4–6 wks after Rx** (ဆေးကုပြီး ၄–၆ ပတ်အတွင်း သက်သာ)",
          "**if not > gastroscope** (မသက်သာရင် endoscopy လုပ်ရမယ်)",
          "ညာဘက်ပုံ — မြှားနဲ့ **Hampton line** ကို ညွှန်ပြ"],
  high=["🔴 **၄–၆ ပတ် ကုပြီး မသက်သာရင် ကင်ဆာလို့ သံသယရှိရမယ် — endoscopy + biopsy မဖြစ်မနေ လုပ်ရမယ်။** ဒါ စီမံခန့်ခွဲမှု အမေးများ။"])

s(57,"Benign Gastric Ulcer — Radiating Folds",
  core="အနာဆီကို အခေါက်တွေ တန်းစုညွှန်နေတာ — **spasm သို့ fibrosis** ကြောင့်။",
  points=["Barium ဖလင် အနီးကပ်","မြှားနဲ့ ညွှန်ပြချက် ၂ ခု — **Radiating fold: spasm or fibrosis** နဲ့ **Ulcer crater**",
          "စာတန်း — **Benign Gastric Ulcer**"],
  high=["**Radiating fold တွေက အနာအဝအထိ တန်းရောက်နေတယ် = benign။** Malignant ဆိုရင် အနားမရောက်ခင် ရပ်တာ၊ ထူလာတာ၊ ပေါင်းစည်းသွားတာ ဖြစ်တယ်။"])

s(58,"Benign Gastric Ulcer — Barium Film",
  core="လက်တွေ့ ဖလင် — အနာနဲ့ အနားက အခေါက်များ။",
  points=["Barium ဖလင် ၂ ချပ် (အနီးကပ်နဲ့ အပြင်ပုံ)","အနာတွင်းမှာ barium ဝင်ကျန်နေ","စာတန်း — Benign gastric ulcer"])

s(59,"CA Stomach — ပုံစံ ၃ မျိုး", key=True,
  core="🔴 **အများစုက adenocarcinoma။ Barium မှာ ပုံစံ ၃ မျိုး — fungating · infiltrative · ulcerative။**",
  points=["**Most common : adenoCA** (adenocarcinoma)","**Findings:**",
          "· **Fungating (polypoid) type** (အထဲကို ထွက်နေ)",
          "· **Infiltrative type : \"linitis plastica\"** (နံရံတစ်ခုလုံး မာသွား)",
          "· **Ulcerative type : DDx — benign gastric ulcer** (benign နဲ့ ခွဲရမယ်)"],
  high=["🔴 **Linitis plastica = leather bottle appearance (သားရေဘူးပုံ)** — အစာအိမ်တစ်ခုလုံး ကျုံ့ပြီး မာသွားတာ (slide 63)။",
        "**Ulcerative type က benign ulcer နဲ့ အခွဲအခက်ဆုံး — slide 56, 60, 62 ရဲ့ ခွဲခြားချက်တွေ သုံးပါ။**"])

s(60,"Malignant Gastric Ulcer — အဓိက ၃ ချက်", key=True,
  core="🔴 **အနာက အလုံးထဲမှာ ရှိပြီး နံရံမျဉ်းကို မကျော်ဘူး။ Benign နဲ့ ဒီနေရာမှာ ဆန့်ကျင်ဘက်။**",
  points=["**Ulcer within mass, not protrude beyond luminal outline** (အလုံးထဲက အနာ၊ နံရံမျဉ်း မကျော်)",
          "**Irregular surface** (မျက်နှာပြင် မညီညာ)","**Not improved after Rx** (ဆေးကုလည်း မသက်သာ)",
          "လက်ရေးမှတ်ချက် — benign နဲ့ ခွဲရန်၊ **၄–၆ ပတ်** ကုပြီး မသက်သာရင် malignant"],
  high=["🔴 **ဇယားလိုမှတ် —**",
        "**Benign** — နံရံမျဉ်း **ကျော်ထွက်** · ချောမွေ့ · Hampton's line ရှိ · fold တွေ အနာအထိ ရောက် · ၄–၆ ပတ်နဲ့ ပျောက်",
        "**Malignant** — နံရံမျဉ်း **မကျော်** · မညီညာ · အလုံးထဲမှာ · fold တွေ အနားမှာ ရပ်/ထူ · မပျောက်"])

s(61,"Carman Meniscus Sign", key=True,
  core="🔴 **Carman meniscus sign = malignant gastric ulcer ရဲ့ buzzword။**",
  points=["Barium ဖလင်၊ မြှားများနဲ့ ညွှန်ပြ","**Carman Meniscus sign**",
          "**Large, flat ulcer with heaped-up edges** (ကြီးပြီး ပြားတဲ့ အနာ၊ အနားတွေ ပုံနေ)",
          "**The edges of the ulcer trap a lenticular barium collection that is convex relative to the lumen** (အနားတွေက barium ကို မှန်ဘီလူးပုံ ပိတ်မိထားပြီး အထဲဘက်ကို ကွေးနေ)"],
  high=["🔴 **Convex relative to the lumen ဆိုတာ အရေးကြီးတယ် — benign ulcer မှာ barium က အပြင်ဘက် (concave) ကွေးတယ်။ Malignant မှာ အထဲဘက် (convex) ကွေးတယ်။**"])

s(62,"Malignant vs Benign Gastric Ulcer — ယှဉ်ကြည့်ခြင်း", key=True,
  core="နှစ်ခုကို ဘေးချင်းယှဉ်ပြထားတယ် — **U** က ulcer နေရာ။",
  points=["ဘယ်ဘက် — **Malignant gastric ulcer**၊ **U** အမည်တပ်၊ မြှားများနဲ့ အနားက ထူထဲမညီညာတဲ့ အစွန်းများကို ညွှန်ပြ",
          "ညာဘက် — **Benign gastric ulcer**၊ **U** အမည်တပ်၊ အနာက ချောမွေ့ပြီး နံရံကို ကျော်ထွက်နေ"],
  high=["🔴 **ဒီ slide ကို သေချာကြည့်ပါ — စာမေးပွဲမှာ ပုံ ၂ ခု ပြပြီး \"ဘယ်ဟာက malignant လဲ\" လို့ မေးတတ်တယ်။**"])

s(63,"Linitis Plastica — Leather Bottle Appearance", key=True,
  core="🔴 **Leather bottle (သားရေဘူး) appearance = linitis plastica = CA stomach infiltrative type။**",
  points=["Barium ဖလင်","အစာအိမ်တစ်ခုလုံး **ကျုံ့ပြီး သေးနေ**၊ ပုံသဏ္ဌာန် မပြောင်းနိုင်တော့",
          "အတွင်းက rugae (အခေါက်) တွေ ပျောက်နေ",
          "စာတန်း — **CA stomach infiltrative type (Linitis plastica)** · **Leather bottle appearance**"],
  high=["🔴 **Linitis plastica မှာ အစာအိမ်က barium ထည့်လည်း မဖောင်းဘူး** — နံရံတစ်ခုလုံး ကင်ဆာနဲ့ မာနေလို့။ ဒါ pathognomonic။",
        "Histology — **signet ring cell carcinoma** နဲ့ ဆက်စပ်တယ်။"])

s(64,"CA Stomach — CECT Abdomen",
  core="CT မှာ အစာအိမ်နံရံ ထူထဲနေတာနဲ့ အနားပတ်လည် ပျံ့နှံ့မှုကို မြင်ရတယ်။",
  points=["Contrast CT axial (ဝမ်းဗိုက်)","အစာအိမ်နံရံ ထူထဲနေ","စာတန်း — **CECT(abdomen) - CA stomach**"],
  high=["**CT က CA stomach ရဲ့ staging အတွက် — နံရံအထူ၊ lymph node၊ အသည်းကို ပျံ့မပျံ့၊ ascites ရှိမရှိ ကြည့်တယ်။**"])

s(65,"Linitis Plastica — CT Abdomen",
  core="CT မှာ အစာအိမ်နံရံ တစ်ခုလုံး အညီအမျှ ထူနေတာ မြင်ရတယ်။",
  points=["(a) — CT axial၊ မြှားနဲ့ ထူနေတဲ့ အစာအိမ်နံရံကို ညွှန်ပြ",
          "ညာဘက် — အရောင်ခြယ် ခန္ဓာဗေဒပုံ၊ မြှားနဲ့ တူညီတဲ့ နေရာကို ညွှန်ပြ",
          "ခေါင်းစဉ် — **CA stomach (Linitis plastica) CT abdomen**"])

s(66,"CA Stomach — Polypoid Type · GIST · Polyp",
  core="အထဲကို ထိုးထွက်နေတဲ့ အလုံးများ — ကင်ဆာ၊ GIST နဲ့ polyp ခွဲရမယ်။",
  points=["ဘယ်ဘက် — **GIST**၊ မြှားများနဲ့ ညွှန်ပြ၊ ကြီးမားတဲ့ အလုံး",
          "အပေါ်ညာ — မြှားများနဲ့ မညီညာတဲ့ အလုံးများ","အောက်ညာ — **Polyp**၊ မြှားနဲ့ ညွှန်ပြ၊ သေးငယ်ပြီး ချောမွေ့တဲ့ အလုံး",
          "ခေါင်းစဉ် — **CA stomach (polypoid type)**"],
  high=["**GIST (Gastrointestinal Stromal Tumour) က submucosal — ချောမွေ့ပြီး ကြီးတတ်တယ်၊ အလယ်မှာ အနာ (ulcer) ပါတတ်တယ်။** Adenocarcinoma က mucosal — မညီညာတယ်။"])

s(67,"Duodenal Diverticulum",
  core="Duodenum နံရံကနေ **အပြင်ဘက် ဖောင်းထွက်နေတဲ့ အိတ်** — များသောအားဖြင့် အန္တရာယ်မရှိ။",
  points=["Barium spot film ၃ ချပ်","Duodenum ဘေးမှာ barium ပြည့်နေတဲ့ အိတ်ကလေး ဖောင်းထွက်နေ",
          "ခေါင်းစဉ် — **Duodenal diverticulum**"],
  high=["**Duodenal diverticulum အများစုက ဒုတိယအပိုင်း (second part) ရဲ့ အတွင်းဘက် (medial)** မှာ ဖြစ်ပြီး **ampulla နဲ့ နီးလို့ ERCP လုပ်ရာမှာ အခက်အခဲ ဖြစ်စေတယ်။**"])

s(68,"Widening C Loop", key=True,
  core="🔴 **Duodenal C loop ကျယ်နေရင် ကြားထဲက pancreas head မှာ အကျိတ်/ရောင်ရမ်းမှု ရှိနေတယ်။**",
  points=["Barium ဖလင်","Duodenal loop (C ပုံ) က ပုံမှန်ထက် ကျယ်နေ",
          "ခေါင်းစဉ် — **Widening C loop (duodenal loop)**"],
  high=["🔴 **Widening of C loop ရဲ့ အကြောင်းရင်း — pancreatic head carcinoma · pancreatitis · lymph node ကြီးခြင်း။**",
        "**Pancreas head က duodenal C loop ရဲ့ ကြားထဲမှာ ထိုင်နေတာ** — ဒါကြောင့် pancreas ကြီးလာရင် loop ကို တွန်းကျယ်စေတယ်။"])

s(69,"Multiple Air-Fluid Levels — Small Bowel Obstruction", key=True,
  core="**အူပိတ်ရင် အထဲမှာ လေနဲ့ အရည် ခွဲနေပြီး မျဉ်းဖြောင့်တွေ ဖြစ်တယ်** (မတ်တတ်ဖလင်မှာသာ)။",
  points=["ဝမ်းဗိုက် X-ray (erect)","စာတန်း — **Multiple air fluid levels denoting a small bowel obstruction**",
          "စက်ဝိုင်းတွေနဲ့ air-fluid level များကို ဝိုင်းပြထား"],
  high=["🔴 **Air-fluid level ကို erect (မတ်တတ်) ဖလင်မှာပဲ မြင်ရတယ်။ Supine မှာ မပေါ်ဘူး။**",
        "⚠️ ဒါပေမဲ့ slide 74 မှာ ဆရာက ပြောထားတာ — **air-fluid level က specific လည်း မဟုတ်၊ sensitive လည်း မဟုတ်ဘူး** (အောက်မှာ ဖတ်ပါ)။"])

s(70,"Multiple Air-Fluid Level — Erect Film",
  core="မတ်တတ်ရိုက်ထားတဲ့ ဖလင် — လှေကားထစ်လို air-fluid level များ။",
  points=["ဝမ်းဗိုက် X-ray၊ **ERECT** လို့ အမှတ်အသား ပါ",
          "စက်ဝိုင်းတွေနဲ့ air-fluid level များကို ဝိုင်းပြထား",
          "ခေါင်းစဉ် — **Multiple air fluid level — Small bowel obstruction**"],
  high=["**Air-fluid level တွေက လှေကားထစ် (step-ladder) ပုံစံ တန်းစီနေရင် small bowel obstruction ကို ပိုညွှန်တယ်။**"])

s(71,"Plain X-ray Abdomen — Small Bowel Obstruction",
  core="Supine ဖလင် — အူသေးတွေ **အလယ်ဗဟိုမှာ** ဖောင်းနေတာ မြင်ရတယ်။",
  points=["ဝမ်းဗိုက် X-ray (supine)","အူသေးများ **အလယ်ဗဟို (central)** မှာ ဖောင်းနေ",
          "အူနံရံမှာ မျဉ်းတွေက **တစ်ဖက်ခြမ်းလုံး ဖြတ်နေ** (valvulae conniventes)",
          "ခေါင်းစဉ် — **PXR(abdomen) - Small bowel obstruction**"])

s(72,"Large Bowel Obstruction",
  core="အူမကြီး ပိတ်ရင် **အနားစွန်း (peripheral)** မှာ ဖောင်းတယ်။",
  points=["ဝမ်းဗိုက် X-ray","အူမကြီးများ **အနားစွန်းမှာ** ဖောင်းနေ","ခေါင်းစဉ် — **Large bowel obstruction**"])

s(73,"Small Bowel နှင့် Large Bowel ခွဲခြားနည်း", key=True,
  core="🔴 **ဒါက ဒီ lecture ရဲ့ အရေးအကြီးဆုံး slide တစ်ခု။ ၃ ချက်နဲ့ ခွဲတယ် — နေရာ · အခေါက် · အထဲမှာ ဘာရှိလဲ။**",
  points=["**Small bowel**","· **Central** (အလယ်ဗဟို)","· **Valvulae conniventes** (နံရံတစ်ဖက်လုံး ဖြတ်တဲ့ အခေါက်)",
          "· **Contains air or fluid**",
          "**Large bowel**","· **Peripheral** (အနားစွန်း)","· **Haustral folds** (တစ်ဖက်လုံး မဖြတ်တဲ့ အခေါက်)",
          "· **Contains air or faeces** (ဝမ်းပါ ပါနိုင်)"],
  high=["🔴 **အလွတ်ကျက် — Small = အလယ် · valvulae conniventes · အပြည့်ဖြတ်။ Large = အနား · haustra · မပြည့်ဖြတ်။**"])

s(74,"AXR — SBO vs LBO ဇယား", key=True,
  core="🔴 **ကိန်းဂဏန်းနဲ့ ၃ ချက် ဇယား — 3 cm vs 6 cm · plicae vs haustra · central vs peripheral။**",
  points=["**Findings: Small (SBO) vs Large Bowel Obstructions (LBO)**",
          "**Look at caliber, lines, and location to differentiate SBO vs LBO**",
          "⚠️ **Air fluid levels on upright x-ray are neither specific nor sensitive and cannot help distinguish ileus, enteritis, or partial from complete SBO**",
          "**ဇယား —**","· **SMALL: 3 cm max diameter** · **LARGE: 6 cm max diameter**",
          "· **SMALL: Lines all the way across the bowel (Plicae Circulares)** · **LARGE: Lines not fully across (Haustra)**",
          "· **SMALL: Central** · **LARGE: Peripheral**"],
  high=["🔴 **ကိန်းဂဏန်း — small bowel ၃ စင်တီမီတာ၊ large bowel ၆ စင်တီမီတာ၊ caecum ၉ စင်တီမီတာ (3-6-9 rule)။**"],
  trap=["⚠️ **ဒီ slide က တိုက်ရိုက် သတိပေးထားတယ် — air-fluid level က ယုံကြည်ရလောက်တဲ့ အချက် မဟုတ်ဘူး။** ileus လား obstruction လား၊ တစ်ပိုင်းလား အပြည့်လား ခွဲလို့ မရဘူး။ **Caliber · lines · location ၃ ချက်ကိုပဲ အားကိုးပါ။**"])

s(75,"CA Descending Colon — Large Bowel Obstruction",
  core="အူမကြီး ပိတ်ရတဲ့ အကြောင်းရင်း အဖြစ်များဆုံး — **ကင်ဆာ**။",
  points=["ဘယ်ဘက် — ဝမ်းဗိုက် X-ray၊ အူမကြီး ဖောင်းနေ၊ မြှားနဲ့ ညွှန်ပြ",
          "ညာဘက် — CT coronal၊ ကျဉ်းနေတဲ့ အပိုင်းကို မြှားဝါနဲ့ ညွှန်ပြ",
          "ခေါင်းစဉ် — **CA descending colon — Large bowel obstruction**"],
  high=["🔴 **လူကြီးမှာ large bowel obstruction ရဲ့ အဖြစ်အများဆုံး အကြောင်းရင်း = colorectal carcinoma။** ပြီးရင် volvulus နဲ့ diverticular stricture။"])

s(76,"Abnormal Thickening of Small Bowel Fold",
  core="ပုံမှန်ဆို fold က ၃ mm အောက်။ ထူလာရင် ပုံမှန်မဟုတ်တော့ဘူး။",
  points=["ဘယ်ဘက် — **Abnormal thicken fold of small bowel** — fold တွေ ထူထဲနေ",
          "ညာဘက် — **Normal** — GI follow through 15 mins၊ fold တွေ ပါးပါးလှလှ"],
  high=["Small bowel fold ထူရတဲ့ အကြောင်းရင်း — **ရောင်ရမ်းမှု · အရည်စိမ့်ဝင်မှု (hypoalbuminaemia) · သွေးယိုစီးမှု · lymphoma · infiltration**။"])

s(77,"Terminal Ileum Lesion — Crohn's vs TB", key=True,
  core="🔴 **Terminal ileum မှာ အနာဖြစ်တဲ့ အဓိက ရောဂါ ၂ ခု — Crohn's disease နဲ့ TB။ မြန်မာနိုင်ငံမှာ TB ကို အရင်စဉ်းစားရမယ်။**",
  points=["ဘယ်ဘက် — **Crohn disease**၊ စက်ဝိုင်းတွေနဲ့ အနာများကို ဝိုင်းပြ",
          "ညာဘက် — **TB**၊ မြှားနဲ့ ညွှန်ပြ",
          "လက်ရေးမှတ်ချက် — **ulcer ဖြစ်တယ် (Crohn နဲ့ TB)**"],
  high=["🔴 **ခွဲနည်း — TB မှာ ileocecal valve က ပုံပျက်ပြီး caecum က ကျုံ့သွားတယ်။ Crohn's မှာ terminal ileum က ကျဉ်းပြီး (string sign) caecum က ပုံမှန်ကျန်တယ်။**",
        "TB ရဲ့ အမှတ်အသား — **Fleischner sign (ileocecal valve ထူဖောင်း)** နဲ့ **Stierlin sign (caecum က barium မကိုင်ထားနိုင်)**။"])

s(78,"Hidebound Sign — Scleroderma", key=True,
  core="🔴 **Hidebound sign = Scleroderma။ အူက ဖောင်းနေပေမဲ့ အခေါက်တွေက ပါးလျားအတိုင်း တိုးကပ်နေတာ။**",
  points=["Barium ဖလင်","**Hidebound sign**","**Scleroderma**",
          "**Generalised bowel dilatation with closely approximated valvulae conniventes which are normal in thickness despite dilatation of bowel lumen**",
          "လက်ရေးမှတ်ချက် — **CCT Dis** (connective tissue disease)"],
  high=["🔴 **ဆန့်ကျင်ဘက် အဓိပ္ပာယ် — အူဖောင်းရင် fold တွေ ကွာသွားရမယ်။ Scleroderma မှာတော့ ကပ်လျက်ပဲ ကျန်နေတယ် — ဒါကြောင့် hidebound (သားရေတင်းနေသလို) လို့ခေါ်တာ။**",
        "Scleroderma မှာ **အစာပြွန်လည်း ထိခိုက်တယ်** — peristalsis ပျောက်ပြီး reflux ဖြစ်တယ်။"])

s(79,"Colonic Polyp — အမျိုးအစား ၃ မျိုး", key=True,
  core="**Adenomatous polyp ကပဲ ကင်ဆာ ဖြစ်နိုင်တယ်** — ဒါကြောင့် အရောင်ခြယ်ပြထားတာ။",
  points=["Barium ဖလင်၊ မြှားဝါနဲ့ polyp ကို ညွှန်ပြ","**Hyperplastic**","**Hamartomatous**",
          "**Adenomatous** (slide မှာ အရောင်မတူ ခွဲပြထား)"],
  high=["🔴 **Adenomatous polyp တစ်ခုတည်းက premalignant (ကင်ဆာဖြစ်နိုင်)။ Hyperplastic နဲ့ hamartomatous က မဖြစ်ဘူး။** ဒါ တိုက်ရိုက် မေးတယ်။",
        "**Villous adenoma က အန္တရာယ် အရှိဆုံး** — tubular ထက် ကင်ဆာဖြစ်နိုင်ခြေ ပိုများ။"])

s(80,"Colonic Polyp — အရွယ်နဲ့ ကင်ဆာဖြစ်နိုင်ခြေ", key=True,
  core="🔴 **ကိန်းဂဏန်း ၃ ခု — ၁ စင်တီအောက် ၁%၊ ၁–၂ စင်တီ ၁၀–၂၀%၊ ၂ စင်တီအထက် ၄၀–၅၀%။**",
  points=["**Size :**","· **< 1 cm ; 1% malignancy**","· **1–2 cm ; 10–20% malignancy**","· **> 2 cm ; 40–50% malignancy**",
          "**Surface** — smooth, irregular","**Shape** — sessile, pedunculated",
          "ညာဘက်ပုံ — မြှားနဲ့ polyp ကို ညွှန်ပြ"],
  high=["🔴 **ဒီ ကိန်းဂဏန်း ၃ ခုက အမေးအများဆုံး။ အရွယ်ကြီးလေ ကင်ဆာဖြစ်နိုင်ခြေ များလေ။**",
        "**Sessile (ခြေတံမရှိ) က pedunculated (ခြေတံရှိ) ထက် ကင်ဆာဖြစ်နိုင်ခြေ ပိုများတယ်။**"])

s(81,"Pedunculated Polyp",
  core="**ခြေတံနဲ့ တွဲလောင်းနေတဲ့ polyp** — ခြေတံရှိတာက အားရစရာ လက္ခဏာ။",
  points=["Barium ဖလင် ၂ ချပ်","မြှားများနဲ့ polyp နဲ့ သူ့ခြေတံ (stalk) ကို ညွှန်ပြ",
          "ခေါင်းစဉ် — **Pedunculated polyp**"],
  high=["**ခြေတံရှိရင် colonoscopy နဲ့ ဖြတ်ထုတ်လို့ လွယ်တယ်။** Sessile ဆိုရင် ခွဲစိတ်ရနိုင်တယ်။"])

s(82,"Cecal Polyp",
  core="Caecum ထဲက polyp — barium ကြားထဲမှာ အမည်းကွက်လို ပေါ်တယ်။",
  points=["Barium enema spot film ၂ ချပ်","မြှားဝါများနဲ့ caecum ထဲက polyp ကို ညွှန်ပြ",
          "ခေါင်းစဉ် — **Cecal polyp**"])

s(83,"CT Abdomen — Multiple Colon Polyps (Axial)",
  core="CT မှာလည်း polyp တွေ မြင်ရတယ် — အူနံရံကနေ အထဲကို ထွက်နေတဲ့ အလုံးများ။",
  points=["CT axial","မြှားနီ ၃ ခုနဲ့ **Multiple colon polyps** ကို ညွှန်ပြ"])

s(84,"CT Abdomen — Multiple Colon Polyps (Coronal)",
  core="Coronal ပုံမှာ colon တစ်လျှောက် polyp တွေ တန်းစီနေတာ မြင်ရတယ်။",
  points=["CT coronal reconstruction","မြှားနီများနဲ့ **Multiple colon polyps** ကို ညွှန်ပြ"],
  high=["**CT colonography (virtual colonoscopy) က polyp screening အတွက် အသုံးတိုးလာတယ်** — colonoscopy မခံနိုင်တဲ့ လူနာအတွက်။"])

s(85,"CT Abdomen — Diverticula",
  core="အူနံရံကနေ အပြင်ဘက် ဖောင်းထွက်နေတဲ့ အိတ်ကလေးများ — CT မှာ လေပါတဲ့ ကွက်ကလေးတွေအဖြစ် မြင်ရ။",
  points=["CT axial ၂ ချပ်","မြှားဝါများနဲ့ **Diverticula** များကို ညွှန်ပြ",
          "လက်ရေးမှတ်ချက် — **Plural : Diverticula** (အနည်းကိန်း = diverticulum)"],
  high=["**Diverticulosis = အိတ်တွေ ရှိနေတာ (ရောဂါလက္ခဏာ မရှိ)။ Diverticulitis = အဲဒီအိတ်တွေ ရောင်ရမ်းတာ (နာကျင်၊ ဖျား)။** ဒီ ၂ လုံး ရောမသုံးပါနဲ့။"])

s(86,"CA Sigmoid Colon",
  core="Sigmoid colon မှာ ကင်ဆာ — barium ရဲ့ လမ်းကြောင်း ကျဉ်းသွားတယ်။",
  points=["Barium enema ဖလင်","Sigmoid colon မှာ ကျဉ်းနေတဲ့ အပိုင်း",
          "စာတန်း — **CA. colon at sigmoid colon**"],
  high=["**Sigmoid နဲ့ rectum က colorectal carcinoma ရဲ့ အဖြစ်အများဆုံး နေရာ — ၅၀% ကျော်။**"])

s(87,"CA Descending Colon — Apple Core Sign", key=True,
  core="🔴 **Apple core (ပန်းသီးအူတိုင်) = colonic carcinoma ရဲ့ classic buzzword။**",
  points=["Barium enema ဖလင်","Descending colon မှာ တိုတောင်းပြီး အနားသတ် ရုတ်တရက်ပြတ်တဲ့ ကျဉ်းမှု",
          "ခေါင်းစဉ် — **CA Descending colon — Apple core sign**"],
  high=["🔴 **Apple core ရဲ့ ၃ ချက် — တို (short segment) · အနားသတ် ရုတ်တရက်ပြတ် (shouldering) · မညီညာ (irregular mucosa)။**"])

s(88,"CA Hepatic Flexure",
  core="Hepatic flexure (ညာဘက်ကွေ့) မှာ ကင်ဆာ။",
  points=["Barium enema ဖလင်","Hepatic flexure နေရာမှာ စက်ဝိုင်းနဲ့ ဝိုင်းပြထား၊ barium လမ်းကြောင်း ကျဉ်းနေ",
          "ခေါင်းစဉ် — **CA hepatic flexure**"])

s(89,"CA Hepatic Flexure — CT",
  core="CT မှာ အူနံရံ ထူထဲနေတာ မြင်ရတယ်။",
  points=["CT axial (ဝမ်းဗိုက်)","Hepatic flexure နေရာမှာ အူနံရံ ထူထဲနေ",
          "ခေါင်းစဉ် — **CA hepatic flexure**"],
  high=["**ညာဘက် colon ကင်ဆာက ပိတ်ဆို့မှု မဖြစ်ဘဲ သွေးအားနည်းခြင်းနဲ့ လာတတ်တယ်** (အူက ကျယ်ပြီး အထဲက အရာက အရည်လို့)။ **ဘယ်ဘက်က ပိတ်ဆို့မှုနဲ့ လာတတ်တယ်။**"])

s(90,"Barium Enema — CA Descending Colon",
  core="Descending colon ကင်ဆာကို barium enema နဲ့ ပြထားတာ။",
  points=["Barium enema ဖလင်","Descending colon မှာ ကျဉ်းနေတဲ့ အပိုင်း",
          "ခေါင်းစဉ် — **Barium enema - CA descending colon**"])

s(91,"Apple Core Appearance", key=True,
  core="🔴 **ပန်းသီးကို စားပြီးကျန်တဲ့ အူတိုင်ပုံစံ — အလယ်က ကျဉ်းပြီး နှစ်ဖက်စလုံး ရုတ်တရက် ကျယ်သွားတာ။**",
  points=["Barium enema spot film ၂ ချပ်","အလယ်မှာ တိုတောင်းစွာ ကျဉ်းနေတဲ့ အပိုင်း",
          "နှစ်ဖက်စလုံးမှာ ရုတ်တရက် အနားသတ် ပြတ်နေ (shouldering)",
          "ခေါင်းစဉ် — **Apple core appearance**"],
  high=["🔴 **Apple core = annular constricting carcinoma။ Colon ကင်ဆာရဲ့ အထင်ရှားဆုံး ပုံစံ။**"])

s(92,"Apple Core Appearance (ထပ်မံ)",
  core="တူညီတဲ့ လက္ခဏာ — မြှားနဲ့ ရှင်းရှင်း ညွှန်ပြထားတယ်။",
  points=["Barium enema ဖလင်","မြှားဖြူနဲ့ ကျဉ်းနေတဲ့ အပိုင်းကို ညွှန်ပြ",
          "ခေါင်းစဉ် — **Apple Core Appearance**"],
  high=["ဆရာက **apple core ကို slide ၃ ခု ဆက်တိုက် ပြထားတယ် (91, 92, 93)** — အလေးထားကြောင်း သက်သေ။"])

s(93,"Apple Core Appearance (ဆက်လက်)",
  core="တတိယအကြိမ် — ဒီလက္ခဏာက အရေးအကြီးဆုံး ဆိုတာ ပြတယ်။",
  points=["Barium enema ဖလင်","မြှားဖြူနဲ့ ကျဉ်းနေတဲ့ အပိုင်းကို ညွှန်ပြ",
          "ခေါင်းစဉ် — **Apple Core Appearance**"])

s(94,"Colonic Polyposis",
  core="Polyp တွေ **အများကြီး တစ်ပြိုင်နက်** ရှိနေတာ — မျိုးရိုးလိုက် ရောဂါကို သံသယရှိရမယ်။",
  points=["Barium enema ဖလင် ၂ ချပ်","Colon တစ်လျှောက် polyp များစွာ (အမည်းကွက်ကလေးများ)",
          "လက်ရေးမှတ်ချက် — **plural** (polyposis = အများကိန်း)"],
  high=["🔴 **Familial Adenomatous Polyposis (FAP) — polyp ရာနဲ့ချီ ရှိတယ်၊ ကုသမှု မခံရင် ၄၀ နှစ်မတိုင်ခင် ကင်ဆာ ၁၀၀% ဖြစ်တယ်။** ဒါကြောင့် အူဖြတ်ထုတ်ရတယ်။"])

s(95,"Extrinsic Compression to Colon",
  core="အူပြင်ဘက်က အကျိတ်တစ်ခုက colon ကို **တွန်းဖယ်** ထားတာ — အူနံရံက ပုံမှန်ကျန်တယ်။",
  points=["Barium enema ဖလင် ၂ ချပ်","Sigmoid colon က နေရာရွှေ့သွားပြီး ချောမွေ့စွာ ဖိခံထားရ",
          "စာတန်း — **Displaced sigmoid colon caused by soft tissue mass in lower abdomen**"],
  high=["**Extrinsic compression ရဲ့ လက္ခဏာ — obtuse angle · ချောမွေ့ · mucosa ပုံမှန် · နေရာရွှေ့သွားတာ** (slide 6 နဲ့ ချိတ်ဆက်)။",
        "အမျိုးသမီးမှာ အဖြစ်များတဲ့ အကြောင်းရင်း — **ovarian mass နဲ့ fibroid**။"])

s(96,"Diverticulosis — Barium Enema နဲ့ Post-evacuation",
  core="Barium ထုတ်ပြီးနောက် ဖလင်မှာ **အိတ်ကလေးတွေထဲ barium ကျန်နေတာ** ပိုရှင်းရှင်း မြင်ရတယ်။",
  points=["ဘယ်ဘက် — **Barium enema** — colon တစ်လျှောက် အိတ်ကလေးများ ဖောင်းထွက်နေ",
          "ညာဘက် — **Post evacuation film** — barium ထုတ်ပြီးနောက်၊ အိတ်ကလေးတွေထဲ barium ကျန်နေ",
          "ခေါင်းစဉ် — **Diverticulosis**"],
  high=["**Post-evacuation film က diverticula ရှာဖို့ အသုံးဝင်ဆုံး** — အူထဲက barium ထွက်သွားပြီး အိတ်ထဲကပဲ ကျန်နေလို့။",
        "Diverticulosis က **sigmoid colon မှာ အဖြစ်အများဆုံး** — ဖိအား အမြင့်ဆုံး နေရာ။"])

s(97,"Colonic Diverticulum — Myochosis Coli",
  core="Diverticula တွေနဲ့အတူ **အူကြွက်သား ထူလာပြီး အခေါက်တွေ တိုးကပ်နေတာ**။",
  points=["ဘယ်ဘက် — barium enema spot film၊ အိတ်ကလေးများ ဖောင်းထွက်နေ",
          "ညာဘက် — အခေါက်တွေ တိုးကပ်ပြီး အူက တိုသွားနေ",
          "စာတန်း — **Myochosis coli**","ခေါင်းစဉ် — **Colonic diverticulum**"],
  high=["**Myochosis coli = အူကြွက်သားထူခြင်း + diverticula + အူတိုသွားခြင်း။** Diverticular disease ရဲ့ အဆင့်မြင့် ပုံစံ။"])

s(98,"Ulcerative Colitis (UC)", key=True,
  core="🔴 **Leadpipe (ခဲပြွန်) appearance = ulcerative colitis။ Haustra တွေ ပျောက်ပြီး ပြွန်ချောလို ဖြစ်သွားတာ။**",
  points=["**Mucosal granularity** (အတွင်းနံရံ ကြမ်းတမ်းနေ — granular mucosal pattern)",
          "**Backwash ileitis** (terminal ileum ထဲ ပြန်စိမ့်ဝင်တဲ့ ရောင်ရမ်းမှု)",
          "**Patulous IC valve** — ပွင့်ဟနေတဲ့ valve",
          "**Leadpipe appearance** (haustra ပျောက်ပြီး ပြွန်ချောလို)"],
  high=["🔴 **Leadpipe colon = UC ရဲ့ buzzword။ Haustra ပျောက်တာက ကြွက်သားအလွှာ ပျက်စီးလို့။**",
        "**UC က rectum ကနေ စပြီး အထက်ကို ဆက်တိုက် (continuous) တက်တယ်။ Skip lesion မရှိဘူး။**"])

s(99,"Crohn's Disease", key=True,
  core="**Aphthoid ulcer (သေးသေးလေး) ကနေ စပြီး နောက်ပိုင်းမှာ ulcer ကြီးတွေ ဖြစ်လာတယ်။ ကြားထဲက mucosa က ပုံမှန်။**",
  points=["ဘယ်ဘက် — မြှားများနဲ့ **Aphthoid ulcer** များကို ညွှန်ပြ",
          "အပေါ်ညာ — မြှားဝါနဲ့ **Large Ulcer** ကို ညွှန်ပြ",
          "အောက်ညာ — barium follow through **4 HR** ဖလင်၊ စက်ဝိုင်းနီနဲ့ ရောဂါဖြစ်နေတဲ့ အပိုင်းကို ဝိုင်းပြ",
          "လက်ရေးမှတ်ချက် — **TB ဖြစ်နိုင်** (TB နဲ့ ခွဲရမယ်)"],
  high=["🔴 **Cobblestone appearance (ကျောက်ခင်းလမ်းပုံ) = Crohn's ရဲ့ classic — ulcer တွေက ထောင်လိုက်/လျားလိုက် ဖြတ်ပြီး ကြားထဲက mucosa က ကျွန်းလို ကျန်နေတာ။**",
        "**String sign — terminal ileum က အလွန်ကျဉ်းသွားလို့ barium က ကြိုးတစ်ချောင်းလို ဖြစ်နေတာ။**"])

s(100,"Crohn's Disease (ဆက်လက်)",
  core="ထပ်မံ ဖလင်များ — ရောဂါက အပိုင်းလိုက် ခုန်ခုန်ပြီး ဖြစ်နေတာ မြင်ရတယ်။",
  points=["Barium ဖလင် ၄ ချပ်","အူအပိုင်းအချို့မှာ ကျဉ်းပြီး မညီညာ၊ အချို့မှာ ပုံမှန်",
          "ခေါင်းစဉ် — **Crohn's disease**"],
  high=["**Skip lesion = ရောဂါဖြစ်တဲ့ အပိုင်းနဲ့ ပုံမှန်အပိုင်း ကျော်ကျော်ဖြစ်နေတာ။ ဒါက Crohn's ရဲ့ အထင်ရှားဆုံး လက္ခဏာ။**"])

s(101,"UC vs Crohn's Disease — ဇယား", key=True,
  core="🔴 **ဒီ slide က ဒီ lecture ရဲ့ အမေးအများဆုံး ဇယား။ အလွတ်ကျက်ပါ။**",
  points=["**UC (Ulcerative Colitis)**","· **Begins in rectum, spreads retrogradely** (rectum ကနေ အထက်ကို)",
          "· **Continuous** (ဆက်တိုက်)","· **Symmetric** (ညီညာ)","· **Mucosal granularity**",
          "· **Ulcer on background of granular mucosa** (ကြမ်းနေတဲ့ mucosa ပေါ်က ulcer)",
          "· **Relate colon cancer** (ကင်ဆာနဲ့ ဆက်စပ်)",
          "**Crohn's disease**","· **Any segment (right-sided colon, terminal ileum)** (ဘယ်နေရာမဆို)",
          "· **Discontinuous (skip lesion)** (ခုန်ခုန်ဖြစ်)","· **Asymmetric** (မညီညာ)",
          "· **Aphthoid ulcers**","· **Ulcer on background of normal mucosa** (ပုံမှန် mucosa ပေါ်က ulcer)",
          "· **Sinus tract, fistula, abscess, anal & perianal disease**"],
  high=["🔴 **အလွယ်မှတ် — UC: rectum ကနေ · ဆက်တိုက် · ညီညာ · mucosa ကြမ်း · ကင်ဆာ။**",
        "🔴 **Crohn's: ဘယ်နေရာမဆို · ခုန်ခုန် · မညီညာ · mucosa ပုံမှန် · fistula/abscess။**",
        "**Fistula နဲ့ perianal disease တွေ့ရင် Crohn's ပဲ — UC မှာ မဖြစ်ဘူး။** ဒါ အခိုင်မာဆုံး ခွဲခြားချက်။"])

s(102,"Radiation Proctitis",
  core="ဓာတ်ရောင်ခြည် ကုသပြီးနောက် rectum ရောင်ရမ်းပြီး ကျဉ်းသွားတာ။",
  points=["Barium enema ဖလင်","Rectum နဲ့ sigmoid က ကျဉ်းပြီး ဖြောင့်တန်းနေ",
          "ခေါင်းစဉ် — **Radiation Proctitis**"],
  high=["**အမျိုးသမီးမှာ cervical carcinoma ကို ဓာတ်ရောင်ခြည်နဲ့ ကုပြီးနောက် အဖြစ်များတယ်။** Rectum က တင်ပါးဆုံထဲမှာ တည်ငြိမ်နေလို့ ဓာတ်ရောင်ခြည် အခံရဆုံး။"])

s(103,"Lymphoid Hyperplasia of Terminal Ileum",
  core="Terminal ileum မှာ lymphoid အစုအဝေးတွေ ဖောင်းလာတာ — **ကလေးမှာ ပုံမှန် ဖြစ်နိုင်တယ်**။",
  points=["Barium ဖလင် ၂ ချပ်","Terminal ileum မှာ တူညီတဲ့ အရွယ် ဝိုင်းကလေးများ (nodule) ပြန့်နေ",
          "စာတန်း — **Lymphoid hyperplasia of terminal ileum**"],
  high=["**ကလေးမှာ lymphoid hyperplasia က ပုံမှန် (normal variant)။ လူကြီးမှာ ဆိုရင် ပိုးဝင်ခြင်း သို့ immunodeficiency ကို စဉ်းစားရမယ်။**",
        "**Nodule တွေက အရွယ်တူပြီး ပြန့်ညီနေတာက benign ရဲ့ လက္ခဏာ။** မညီရင် lymphoma စဉ်းစားရမယ်။"])

s(104,"Intussusception — Coil Spring Appearance", key=True,
  core="🔴 **Coil spring (စပရိန်ခွေပုံ) = intussusception။ အူတစ်ပိုင်းက နောက်တစ်ပိုင်းထဲ ချောင်းလို ဝင်သွားတာ။**",
  points=["Barium enema ဖလင်","စက်ဝိုင်းဝါနဲ့ ရောဂါဖြစ်နေတဲ့ နေရာကို ဝိုင်းပြ၊ မြှားနဲ့ ညွှန်ပြ",
          "**Coil spring appearance** (barium က အူထပ်နေတဲ့ ကြားထဲ ဝင်ပြီး ခွေပုံ ဖြစ်နေ)",
          "လက်ရေးမှတ်ချက် — **in child** (ကလေးမှာ)"],
  high=["🔴 **ကလေး (၃ လ – ၃ နှစ်) မှာ အဖြစ်အများဆုံး — ileocolic type။ လက္ခဏာ — ရုတ်တရက် ငိုယို၊ ခြေကောက်တင်၊ redcurrant jelly ဝမ်း၊ ဗိုက်မှာ sausage-shaped mass။**",
        "🔴 **ကုသမှု — air သို့ barium enema နဲ့ တွန်းလှန်ပေးလို့ ရတယ် (reduction)။ ဒါက ရှာတာရော ကုတာရော တစ်ခါတည်း။**"])

s(105,"USG — Intussusception (Target Sign)", key=True,
  core="🔴 **Ultrasound က ကလေး intussusception အတွက် ပထမဆုံး ရွေးစရာ — ရောင်ခြည်မပါဘူး။**",
  points=["Ultrasound ပုံ","မြှားနီ ၂ ခုနဲ့ ညွှန်ပြချက် —",
          "· **hypoechoic edematous outer loop of bowel** (အပြင်က ရောင်နေတဲ့ အူ — အမည်း)",
          "· **hyperechoic compressed loop of bowel telescoping within** (အထဲ ဝင်နေတဲ့ အူ — အဖြူ)"],
  high=["🔴 **Target sign / doughnut sign — ဖြတ်ပိုင်းမှာ ပစ်မှတ်ကွင်းလို ကွင်းထပ်နေတာ။**",
        "**Longitudinal (အလျားလိုက်) ဖြတ်ရင် pseudokidney sign (ကျောက်ကပ်တုပုံ) ခေါ်တယ်။**"])

s(106,"USG — Abdomen · Intussusception",
  core="နောက်ထပ် ultrasound ပုံ — ကွင်းထပ်နေတာ ရှင်းရှင်း မြင်ရတယ်။",
  points=["Ultrasound ပုံ (ဝမ်းဗိုက်)","အူပိုင်းတစ်ခုက နောက်တစ်ခုထဲ ဝင်နေလို့ ကွင်းများ ထပ်နေ",
          "စာတန်း — **USG(abdomen) - Intussusception**"])

s(107,"Ileo-colic Intussusception — CECT Abdomen",
  core="CT မှာ အူထဲ အူဝင်နေတာနဲ့ ကြားထဲ ပါလာတဲ့ အဆီ/သွေးကြောတွေ မြင်ရတယ်။",
  points=["Contrast CT axial","ညာဘက် ဝမ်းဗိုက်မှာ ကွင်းထပ်နေတဲ့ အူပိုင်း",
          "ခေါင်းစဉ် — **Ileo-colic intussusception (CECT abdomen)**"],
  high=["**လူကြီးမှာ intussusception ဖြစ်ရင် အမြဲ အကြောင်းရင်း (lead point) ရှာရမယ် — polyp, tumour, Meckel's diverticulum။** ကလေးမှာတော့ အများစုက idiopathic။"])

s(108,"Intussusception — CT · Target Sign",
  core="CT axial မှာ ပစ်မှတ်ကွင်းပုံ (target) ရှင်းရှင်း မြင်ရတယ်။",
  points=["CT axial (ဝမ်းဗိုက်)","ညာဘက်မှာ ကွင်းထပ်နေတဲ့ အူပိုင်း — အလယ်မှာ အဆီပါတဲ့ အလွှာ"])

s(109,"Intussusception — CT · နောက်ဆုံး slide",
  core="နောက်ဆုံး ပုံ — target sign ကို ထပ်မံ အတည်ပြုပြထားတယ်။",
  points=["CT axial (ဝမ်းဗိုက်)","ကွင်းထပ်နေတဲ့ အူပိုင်း (target sign) ရှင်းရှင်း မြင်ရ"],
  high=["**ဒီ deck က intussusception နဲ့ အဆုံးသတ်တယ် — ultrasound (105, 106) နဲ့ CT (107, 108, 109) ၅ ခုဆက်တိုက် ပြထားတာက အလေးထားကြောင်း သက်သေ။**"])

C = {
  "title": "04 · GI Radiology",
  "subtitle": "109 slides · Barium study နဲ့ plain film ဖတ်နည်း · အစာပြွန် · အစာအိမ် · အူသေး · အူမကြီး",
  # deck-local short forms — safe here because this whole deck is GI (TASTE #77)
  "abbrev": {
    "SBO": "Small Bowel Obstruction", "LBO": "Large Bowel Obstruction",
    "UC": "Ulcerative Colitis", "SCC": "Squamous Cell Carcinoma",
    "GIST": "Gastrointestinal Stromal Tumour", "NPO": "Nil Per Os — အစာရှောင်ခြင်း",
    "PXR": "Plain X-ray", "CECT": "Contrast-Enhanced CT",
    "LUQ": "Left Upper Quadrant", "RLQ": "Right Lower Quadrant",
    "EG": "Esophago-Gastric", "IC": "Ileocecal", "FAP": "Familial Adenomatous Polyposis",
    "GERD": "Gastro-Esophageal Reflux Disease", "CMV": "Cytomegalovirus",
  },
  "top": [
    "🔴 **Barium abnormality ၅ မျိုး** — filling defect · narrowing · outpouching · extrinsic · leak (slide 5)",
    "🔴 **Acute angle = အတွင်းက (mucosal) · Obtuse angle = အပြင်က (extrinsic)** (slide 6)",
    "**Perforation သံသယရှိရင် barium မသုံးရ — water-soluble ကိုသုံး** (slide 3)",
    "**Barium enema contraindication ၅ ခု** (slide 19)",
    "**Small vs Large bowel** — အလယ်/valvulae/3 cm vs အနား/haustra/6 cm (slide 73, 74)",
    "**Benign ulcer က နံရံမျဉ်း ကျော်ထွက် · Malignant က မကျော်** (slide 56, 60)",
    "**Buzzwords —** Bird-beak=Achalasia · Leather bottle=Linitis plastica · Carman meniscus=Malignant ulcer",
    "**Buzzwords —** Apple core=Colon CA · Leadpipe=UC · Coil spring/Target=Intussusception · Hidebound=Scleroderma",
    "**UC vs Crohn's ဇယား** — ဆက်တိုက်/ညီညာ/rectum vs ခုန်ခုန်/မညီညာ/fistula (slide 101)",
    "**Polyp အရွယ်နဲ့ ကင်ဆာဖြစ်နိုင်ခြေ** — <1cm 1% · 1–2cm 10–20% · >2cm 40–50% (slide 80)",
    "**Coin: AP မှာ ဝိုင်း = esophagus · မျဉ်း = trachea** (slide 52)",
  ],
  "foot": "04 GI · 109 slides · slide ပေါ်မှာ တကယ်ရှိတာကိုပဲ points မှာ ရေးထားတယ်။ 🌟 Exam box က ထပ်ဖြည့် အသိပညာ။",
  "slides": S,
}
json.dump(C, open(__file__.replace(".py", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("slides:", len(S), "| key:", sum(1 for v in S.values() if v.get("key")))
