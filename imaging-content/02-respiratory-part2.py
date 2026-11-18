# -*- coding: utf-8 -*-
# 02 Respiratory Part 2 — 31 slides. Claude reads the slides, Claude writes the Myanmar (TASTE #75).
# Rule: only what is ON the slide goes in points[]. Added exam knowledge goes in high[] (🌟 box).
import json
S = {}
def s(n, t, core=None, points=None, high=None, trap=None, key=False):
    S[str(n)] = {k: v for k, v in
                 dict(t=t, core=core, points=points or [], high=high or [], trap=trap or [], key=key).items() if v}

s(1,"CA Lung & Mediastinal Lymph Node — CT",
  core="Contrast CT က **အကျိတ်** နဲ့ **mediastinal lymph node** နှစ်ခုလုံးကို တစ်ချက်တည်းနဲ့ ပြတယ်။ ဒါကြောင့် lung CA ကို **staging** လုပ်ဖို့ CT ကို သုံးတယ်။",
  points=["ညာဘက် hilum နားမှာ soft tissue mass ကြီး","Mediastinum ထဲမှာ node တွေ ကြီးလာပြီး ကြီးမားတဲ့ သွေးကြောတွေနဲ့ ကပ်နေ",
          "Contrast ထည့်ထားတော့ သွေးကြောတွေ ဖြူနေတယ် — node နဲ့ ခွဲလို့ရ"],
  high=["CXR က အကျိတ်ရှိမရှိပဲ ပြတယ်။ **ဘယ်လောက် ပျံ့သွားပြီလဲ (staging) ကတော့ CT ပဲ ပြောနိုင်တယ်။**"])

s(2,"Brain Metastasis",
  core="Lung CA ဟာ ဦးနှောက်ကို အပျံ့နှံ့ဆုံးပါ။ ဒါကြောင့် CT ရိုက်ရင် ရင်ဘတ်တင် မဟုတ်ဘဲ **ဦးနှောက်ပါ** တွဲရိုက်တယ်။",
  points=["ဘယ်ဘက်ပုံ — ရင်ဘတ် CT မှာ mediastinum/hilum mass","ညာဘက်ပုံ — ဦးနှောက် CT"],
  high=["Lung CA ရဲ့ အဖြစ်များတဲ့ metastasis နေရာ ၄ ခု — **ဦးနှောက် · အရိုး · အသည်း · adrenal gland**။ MCQ မှာ ဒီစာရင်း မေးတတ်တယ်။"])

s(3,"CT-guided Biopsy",
  core="အကျိတ်က အတွင်းပိုင်း (deep) ဖြစ်နေရင် US နဲ့ မမြင်ရဘူး — **CT နဲ့ ကြည့်ရင်း အပ်စိုက်** ယူတယ်။",
  points=["CT ပုံပေါ်မှာ အပ် (needle) က ညာဘက်အဆုတ်ထဲက nodule ကို တည့်တည့် ထိုးဝင်နေတာ မြင်ရ","အနားမှာ အရွယ်အစား တိုင်းထားတယ် — **2.0 cm**"],
  high=["Peripheral / chest wall lesion → **US-guided**။ Deep သို့ central lesion → **CT-guided**။ ဒါ ခွဲမေးတတ်တယ်။",
        "CT-guided lung biopsy ရဲ့ အဖြစ်များဆုံး ဘေးထွက်ဆိုးကျိုး — **pneumothorax**။"])

s(4,"Fibrosing Alveolitis (Interstitial Fibrosis)",
  core="အဆုတ်အကြည်လွှာ (interstitium) မာသွားတာ။ CT မှာ **အနားပိုင်း (subpleural)** မှာ ကွန်ရက်လို အဖြူစင်းတွေ ပေါ်တယ်။",
  points=["CT lung window ၂ ပုံ","အဆုတ်နှစ်ဖက်လုံး **အပြင်နားစွန်း** မှာ ကြမ်းတမ်းတဲ့ reticular (ကွန်ရက်ပုံ) အဖြူများ",
          "အဆုတ်အလယ်ပိုင်းက အနက်ကျန်နေပြီး အနားပိုင်းက ပိုပျက်နေတယ်"],
  high=["Fibrosis ရဲ့ ပုံစံ — **subpleural (အနားကပ်) + basal (အောက်ပိုင်း)**။ ဒါ IPF ရဲ့ classic ပုံစံ။",
        "Fibrosis အဆုံးသတ်ရင် **honeycomb lung** ဖြစ်တယ် (slide 23, 24 ကြည့်)။"])

s(5,"Emphysema",
  core="အဆုတ်အိတ်ကလေးတွေ ပျက်ပြီး လေပိုဝင်နေတာ။ ပုံမှာ **အမည်းပိုများ၊ အဆုတ်ပိုကြီး**။",
  points=["CXR — အဆုတ်နှစ်ဖက် အမည်းပို (hyperlucent)၊ ဖောင်းကြီးနေ","CT lung window ၂ ပုံ — အဆုတ်တစ်ခုလုံးမှာ လေပေါက်ကလေးတွေ ပြန့်ကျဲနေ",
          "အဆုတ်သွေးကြောတွေ ပါးလျားပြီး နည်းသွား"],
  high=["CXR မှာ emphysema ရဲ့ အမှတ်အသား — **barrel chest၊ flat (ပြားနေတဲ့) diaphragm၊ ရင်ဘတ်အတွင်း အရှည်တိုးလာ၊ နှလုံး သေးသွား**။"])

s(6,"Silhouette Sign နဲ့ Fissures", key=True,
  core="Density တူတဲ့ အရာ ၂ ခု ကပ်နေရင် **အနားသတ်မျဉ်း ပျောက်သွားတယ်**။ ဘယ်မျဉ်း ပျောက်လဲ ကြည့်ပြီး ရောဂါက **ဘယ် lobe မှာလဲ** ဆိုတာ ပြောနိုင်တယ်။",
  points=["ဘယ်ဘက်ပုံ (PA) — ညာအောက်ပိုင်းမှာ အဖြူ၊ မြှားညွှန်ထားတဲ့နေရာမှာ အနားသတ် ပျောက်နေ",
          "ညာဘက်ပုံ (Lateral) — major နဲ့ minor fissure တွေကို မြှားနဲ့ ပြထား"],
  high=["**ဒီ mapping ကို အလွတ်ကျက် — MCQ မှာ တိုက်ရိုက်မေးတယ်**",
        "ညာ **နှလုံးအနားသတ်** ပျောက် → **Right Middle Lobe**",
        "ညာ **diaphragm** အနားသတ် ပျောက် → **Right Lower Lobe**",
        "ဘယ် **နှလုံးအနားသတ်** ပျောက် → **Lingula**",
        "Aortic knuckle ပျောက် → **Left Upper Lobe**"],
  trap=["အဖြူတွေ့တိုင်း lobe တစ်ခုမှတ်လို့ မရဘူး — **အနားသတ်မျဉ်း တကယ် ပျောက်မှ** silhouette sign ပါ။ မျဉ်းက အဖြူထဲကနေ မြင်နေရသေးရင် ရောဂါက အရှေ့/အနောက် တခြားနေရာမှာ။"])

s(7,"Aspiration Pneumonia",
  core="အစာ/အရည် အဆုတ်ထဲ ဝင်သွားလို့ ဖြစ်တာ။ **မြေဆွဲအားအတိုင်း အောက်ဆုံးရောက်တဲ့ နေရာ** မှာ ဖြစ်တယ်။",
  points=["CXR PA","အဆုတ် အောက်ပိုင်း နှစ်ဖက်လုံးမှာ မှုန်ဝါးတဲ့ အဖြူ (consolidation)","မြှား ၂ ခုနဲ့ ညွှန်ပြထား"],
  high=["**လူနာ အိပ်နေရင် (supine)** → **upper lobe ရဲ့ posterior segment** နဲ့ **lower lobe ရဲ့ superior segment**",
        "**လူနာ ထိုင်နေရင် (erect)** → **lower lobe ရဲ့ basal segment**",
        "ညာဘက် bronchus က ပိုတည့်ပြီး ပိုကျယ်တာကြောင့် **ညာဘက် ပိုဖြစ်တယ်**။"])

s(8,"Bronchogenic Carcinoma — CXR",
  core="အဆုတ်ထဲမှာ အနားသတ် မညီညာတဲ့ အဖြူတုံး တစ်ခု — CXR နဲ့ စစစ်တာ ဒီပုံပါ။",
  points=["CXR မှာ ညာအပေါ်ပိုင်း/အလယ်ပိုင်းမှာ အဖြူတုံး ကြီး","မြှား ၃ ခုနဲ့ အနားသတ်ကို ညွှန်ပြထား","အနားသတ်က ချောမွေ့တာမဟုတ်ဘဲ မညီညာ (irregular)"],
  high=["**Malignant** ဆိုတာ ဖော်ပြတဲ့ အချက် — အနားသတ် မညီညာ/တွန့်ကြေ (spiculated)၊ အရွယ် **၃ စင်တီမီတာ အထက်**၊ တိုးလာတာ မြန်၊ calcification မရှိ။"])

s(9,"Lateral CXR — Tumour Mass Fills the Hilum",
  core="Lateral ပုံမှာ hilum နေရာက ပုံမှန်ဆို **အမည်းရှိရမယ်**။ အဖြူတုံးနဲ့ ပြည့်နေရင် အကျိတ်ပါ။",
  points=["Lateral chest X-ray","Hilum နေရာမှာ ပုံသဏ္ဌာန်မရှိတဲ့ အဖြူတုံး ပြည့်နေ","မြှား ၃ ခုနဲ့ ညွှန်ပြထား","အောက်မှာ စာတန်း — Tumor mass fills the hilum"],
  high=["PA ပုံမှာ hilum ကြီးနေတာ တွေ့ရင် **lateral ပုံ ထပ်ရိုက်** — သွေးကြောကြီးနေတာလား၊ အကျိတ်လား ခွဲလို့ရတယ်။"])

s(10,"Collapsed Left Lung with Mucous Bronchogram", key=True,
  core="**Air bronchogram ရဲ့ ပြောင်းပြန်။** လေပြည့်နေတဲ့ bronchus (အမည်း) မဟုတ်တော့ဘဲ **ချွဲပြည့်နေတဲ့ bronchus (အဖြူ)** ဖြစ်နေတာ — အပိတ်ကြောင့် ပြုတ်ကျတာ ဆိုတာ ပြတယ်။",
  points=["CT ၂ ပုံ (A နဲ့ B)","ဘယ်ဘက်အဆုတ် ပြုတ်ကျ (collapse) ပြီး သေးသွား၊ တစ်ခုလုံး အဖြူ",
          "ပြုတ်ကျနေတဲ့ အဆုတ်ထဲမှာ bronchus လိုင်းတွေက **အမည်းမဟုတ်ဘဲ အဖြူ** — ချွဲနဲ့ ပြည့်နေလို့"],
  high=["**Air bronchogram ရှိ** = bronchus က ပွင့်နေ → **pneumonia (consolidation)**",
        "**Mucous bronchogram / bronchogram မရှိ** = bronchus ပိတ်နေ → **obstructive collapse** (အကျိတ်၊ foreign body)"],
  trap=["Collapse ဖြစ်ရင် အဆုတ် **သေးသွားတယ်** — အနီးအနားက အရာတွေ (trachea, နှလုံး, diaphragm) က အဲဒီဘက်ကို **ဆွဲပါသွားတယ်**။ Effusion ကတော့ တွန်းဖယ်တယ် — ဆန့်ကျင်ဘက်။"])

s(11,"Pulmonary Thromboembolism — CTPA",
  core="သွေးခဲ က pulmonary artery ထဲ ရောက်နေတာ။ Contrast ဖြူဖြူထဲမှာ **အမည်းကွက် (filling defect)** အဖြစ် မြင်ရတယ်။",
  points=["Contrast CT ၂ ပုံ","Pulmonary artery တွေက contrast နဲ့ ဖြူနေ","ဖြူနေတဲ့ သွေးကြောထဲမှာ အမည်းကွက် — သွေးခဲ"],
  high=["PE သံသယရှိရင် ရွေးရမယ့် စစ်ဆေးမှု — **CT Pulmonary Angiography (CTPA)**။ ဒါ ပထမဆုံး ရွေးစရာ။"])

s(12,"Saddle Pulmonary Embolism", key=True,
  core="သွေးခဲက pulmonary artery **နှစ်ခွကွဲတဲ့နေရာ (bifurcation) ပေါ်မှာ ကုန်းခွစီးနေတာ** — မြင်းကုန်းနှီးလို။ အသက်အန္တရာယ် အရှိဆုံး ပုံစံ။",
  points=["CT ၆ ပုံ အထပ်လိုက်","Main pulmonary artery နှစ်ခွကွဲတဲ့နေရာမှာ အမည်းသွေးခဲ ကန့်လန့် ကပ်နေ","ဘယ်/ညာ နှစ်ဖက်လုံးကို ကူးနေတယ်"],
  high=["Saddle PE = **massive PE** — hypotension၊ right heart strain ဖြစ်နိုင်၊ **thrombolysis** ထည့်စဉ်းစားရတဲ့ အခြေအနေ။"])

s(13,"PE ရဲ့ ဇစ်မြစ် — ခြေထောက်က DVT", key=True,
  core="အဆုတ်ထဲက သွေးခဲက အဆုတ်မှာ စဖြစ်တာ မဟုတ်ဘူး — **ခြေထောက်/တင်ပါးဆုံ ကြောပြန်ထဲက ပြုတ်တက်လာတာ**။ ဒါကြောင့် PE တွေ့ရင် ခြေထောက် ရှာရတယ်။",
  points=["အပေါ်ပုံ ၂ ပုံ — Doppler ultrasound (အရောင် flow ပါ)","စာတန်း — LEFT EXT ILIAC VEIN THROMBOSIS",
          "အောက်ပုံ ၂ ပုံ — တင်ပါးဆုံ CT","စာတန်း — FEMORAL VEIN THROMBOSIS"],
  high=["DVT ရှာဖို့ ရွေးရမယ့် စစ်ဆေးမှု — **Doppler ultrasound**။ ဖိလိုက်ရင် ကြောပြန် **ပိတ်မသွားတာ (non-compressible)** က အဓိက အမှတ်အသား။"])

s(14,"Air-Fluid Level — Lung Abscess", key=True,
  core="အဆုတ်ထဲ **အပေါက် (cavity)** ဖြစ်ပြီး ထဲမှာ ပြည်နဲ့ လေ နှစ်ခုလုံး ရှိနေရင် **မျဉ်းဖြောင့် အနားသတ်** ပေါ်တယ်။ ဒါက abscess ရဲ့ လက္ခဏာ။",
  points=["CXR PA","ညာဘက် အပေါ်/အလယ်ပိုင်းမှာ ဝိုင်းနေတဲ့ အပေါက် တစ်ခု","အပေါက်ထဲမှာ အောက်က အဖြူ (ပြည်)၊ အပေါ်က အမည်း (လေ)၊ ကြားမှာ **မျဉ်းဖြောင့်**"],
  high=["Air-fluid level ကို **erect (ထိုင်/မတ်တတ်) ပုံမှာပဲ** မြင်ရတယ်။ **Supine (အိပ်) ပုံမှာ မပေါ်ဘူး** — မြေဆွဲအားက အရည်ကို ပြန့်သွားစေလို့။"],
  trap=["Cavity ရှိတိုင်း abscess မဟုတ်ဘူး — **TB၊ cavitating carcinoma၊ fungal ball** တွေလည်း အပေါက် ဖြစ်တယ်။ နံရံ ထူ+မညီညာ ဆိုရင် **ကင်ဆာ** ကို ပိုသံသယရှိရမယ်။"])

s(15,"Benign Lung Lesion",
  core="အနားသတ် **ချောမွေ့ပြီး ဝိုင်းစက်** နေတာ၊ calcification ပါတာ — အဲဒါ benign ရဲ့ လက္ခဏာ။",
  points=["X-ray ၂ ပုံ (နီးကပ်ချဲ့ထားတာ)","ဝိုင်းပြီး အနားသတ် ချောမွေ့တဲ့ အဖြူတုံး တစ်ခု","မြှားနဲ့ ညွှန်ပြထား"],
  high=["Benign nodule — အနားသတ်ချော၊ **၃ စင်တီမီတာအောက်**၊ calcification ပါ (popcorn/central/laminated)၊ ၂ နှစ်လောက် အရွယ် မတိုးဘူး။",
        "Malignant nodule — အနားသတ်တွန့်၊ **၃ စင်တီမီတာအထက်**၊ calcification မရှိ၊ မြန်မြန် တိုးလာ။"])

s(16,"Centrilobular Emphysema", key=True,
  core="အဆုတ်အခန်းငယ် (lobule) ရဲ့ **အလယ်ဗဟို** ကစပျက်တယ်။ **ဆေးလိပ်သောက်သူ** ရဲ့ ပုံစံ၊ **အပေါ်ပိုင်း (upper lobe)** မှာ များတယ်။",
  points=["ဘယ်ဘက် — ပုံကြမ်း၊ lobule ရဲ့ အလယ်မှာပဲ အပေါက်ကလေးတွေ (အနားသတ်တွေ ကျန်နေ)",
          "ညာဘက် — CT မှာ အဆုတ်ထဲ လေပေါက်ကလေးတွေ ပြန့်ကျဲနေ","ခေါင်းစဉ် — Severe centrilobular emphysema"],
  high=["**Centrilobular = ဆေးလိပ် = အပေါ်ပိုင်း။** ဒီ ၃ ချက် တွဲမှတ်။"])

s(17,"Pan-lobular Emphysema", key=True,
  core="Lobule **တစ်ခုလုံး တစ်ပြေးညီ** ပျက်တယ်။ **Alpha-1 antitrypsin deficiency** နဲ့ ဆက်စပ်၊ **အောက်ပိုင်း (lower lobe)** မှာ များတယ်။",
  points=["ဘယ်ဘက် — ပုံကြမ်း၊ lobule တစ်ခုလုံး ပျက်ပြီး ကျယ်သွား","ညာဘက် — CT မှာ အဆုတ် အောက်ပိုင်း လေပိုများနေ"],
  high=["**Panlobular = alpha-1 antitrypsin deficiency = အောက်ပိုင်း = ငယ်ငယ်ရွယ်ရွယ် ဆေးလိပ်မသောက်သူ။** Centrilobular နဲ့ တွဲမေးတတ်တယ်။"])

s(18,"Paraseptal Emphysema",
  core="**Septum အနားနဲ့ pleura အောက်နား (subpleural)** မှာပဲ ဖြစ်တယ်။ ဒါက **spontaneous pneumothorax** ရဲ့ အကြောင်းရင်း။",
  points=["ဘယ်ဘက် — ပုံကြမ်း၊ lobule ရဲ့ အနားစွန်း/septum တစ်လျှောက်မှာ အပေါက်ကလေးတွေ",
          "ညာဘက် — CT မှာ အဆုတ် အနားစွန်း (pleura အောက်) မှာ လေပေါက်တွေ တန်းစီနေ"],
  high=["Paraseptal → bulla ဖြစ် → **ပေါက်ကွဲရင် spontaneous pneumothorax**။ ငယ်ရွယ်ပိန်ပါးတဲ့ ယောက်ျားလေး ရုတ်တရက် အသက်ရှူကြပ်တဲ့ MCQ ဆိုရင် ဒါပဲ။"])

s(19,"Bullous Emphysema",
  core="လေပေါက် ပေါင်းစည်းပြီး **အကြီးကြီး တစ်ခု (bulla)** ဖြစ်သွားတာ — **၁ စင်တီမီတာ အထက်**။",
  points=["CT ၂ ပုံ (A နဲ့ B)","အဆုတ်ထဲမှာ လုံးဝ အမည်းဖြစ်နေတဲ့ ကြီးမားတဲ့ အပေါက် တစ်ခု","အနားက ကျန်တဲ့ အဆုတ်ကို ဖိထားလို့ သေးနေ"],
  trap=["**Giant bulla နဲ့ pneumothorax မှားတတ်တယ်။** Bulla မှာ အနားသတ်က **အတွင်းဘက်ကို ကွေးနေ (concave)**၊ pneumothorax မှာတော့ အဆုတ်အနားမျဉ်း ပေါ်ပြီး အပြင်ဘက် အကုန်လွတ်နေတယ်။ Bulla ကို chest tube ထိုးမိရင် အန္တရာယ်ကြီးတယ်။"])

s(20,"Types of Bronchiectasis", key=True,
  core="Bronchus တွေ **အမြဲတမ်း ကျယ်သွားတာ**။ ပုံသဏ္ဌာန် ၃ မျိုးနဲ့ ခွဲတယ် — **cylindrical · varicose · cystic**။",
  points=["ဘယ်ဘက်အပေါ် — ပုံကြမ်း ၄ ခု — Normal · Cylindrical · Varicose · Cystic",
          "Cylindrical — ပြွန်လို တစ်ပြေးညီ ကျယ်","Varicose — ကြိုးလို အထစ်ထစ် ကျယ်လိုက်ကျဉ်းလိုက်",
          "Cystic — အိတ်ကလေးတွေလို အစုလိုက် ဝိုင်းနေ","ညာဘက် — CT မှာ အဆုတ်တစ်ခုလုံး လေပေါက် အကြီးကြီးတွေ"],
  high=["CT မှာ bronchiectasis ရဲ့ အဓိက အမှတ်အသား — **Signet ring sign**။ Bronchus က အနားက artery ထက် **ပိုကြီး**နေရင် bronchiectasis ပါ။",
        "**HRCT က bronchiectasis ရဲ့ gold standard** — CXR မဟုတ်ဘူး။"])

s(21,"Bronchiectasis — CXR နဲ့ CT",
  core="CXR မှာ **tram-track (ရထားလမ်း) မျဉ်း** နဲ့ **ring shadow (လက်စွပ်ပုံ)** တွေ ပေါ်တယ်။",
  points=["ဘယ်ဘက် — CXR၊ အဆုတ်အောက်ပိုင်း နှစ်ဖက်လုံးမှာ ကြမ်းတမ်းတဲ့ မျဉ်းတွေနဲ့ ဝိုင်းကွင်းကလေးတွေ",
          "ညာဘက် — CT နီးကပ်ပုံ၊ ကျယ်နေတဲ့ bronchus တွေ အစုလိုက် ဝိုင်းနေ"],
  high=["ငယ်ငယ်ကတည်းက ချွဲများပြီး ချောင်းဆိုးနေတဲ့ လူနာ + ဒီပုံ → **bronchiectasis**။ အကြောင်းရင်း — အဆုတ်ရောင် အကြိမ်ကြိမ်၊ TB၊ cystic fibrosis၊ Kartagener syndrome။"])

s(22,"Bronchiectasis — နောက်ထပ် လူနာတစ်ယောက်",
  core="တူညီတဲ့ ရောဂါ၊ လူနာ တစ်ယောက်။ CXR က သံသယဖြစ်စေပြီး **CT က အတည်ပြုတယ်**။",
  points=["ဘယ်ဘက် — CXR၊ မြှားနဲ့ ညွှန်ထားတဲ့ ကြမ်းတမ်းသော အဖြူမျဉ်းများ","အလယ် နဲ့ ညာ — CT (A နဲ့ B) ၂ ပုံ",
          "CT မှာ bronchus တွေ ကျယ်နေပြီး နံရံ ထူနေတာ ရှင်းရှင်း မြင်ရ"])

s(23,"Honey Comb Lung — Lateral CXR",
  core="Fibrosis ရဲ့ **အဆုံးသတ် အခြေအနေ**။ ပျားအုံလို အပေါက်ကလေးတွေ တစ်ခုနဲ့တစ်ခု ကပ်လျက် ဖြစ်နေတယ်။",
  points=["Lateral chest X-ray","အဆုတ်တစ်ခုလုံး ကြမ်းတမ်းတဲ့ ကွန်ရက်ပုံ အဖြူများ","အောက်ပိုင်း/အနောက်ပိုင်းမှာ ပိုထူထပ်"])

s(24,"Honey Comb Lung — CT", key=True,
  core="CT မှာ **pleura အောက်နား (subpleural) မှာ အပေါက်ကလေးတွေ အတန်းလိုက် ထပ်နေတာ** — ဒါက honeycombing ရဲ့ အဓိပ္ပာယ်။",
  points=["CT lung window","အဆုတ်နှစ်ဖက်စလုံး အနားစွန်းမှာ အပေါက်ကလေးတွေ အစုလိုက်","အပေါက်တွေရဲ့ နံရံက ထူပြီး အတန်းလိုက် ကပ်နေ"],
  high=["Honeycombing တွေ့ရင် **fibrosis က irreversible (ပြန်မကောင်းနိုင်တော့)** ဆိုတာ ပြောတယ်။ **UIP pattern** ရဲ့ အဓိက အမှတ်အသား။"],
  trap=["Honeycombing နဲ့ **cystic bronchiectasis** ရောတတ်တယ်။ Honeycomb က **subpleural မှာ အတန်းလိုက်၊ သေးသေး၊ နံရံမျှ**။ Bronchiectasis က bronchus လမ်းကြောင်းအတိုင်း လိုက်ပြီး အနားမှာ artery ပါတယ် (signet ring)။"])

s(25,"Pleural Thickening and Calcification",
  core="Pleura က ထူလာပြီး **ထုံးဓာတ် (calcium) တက်သွားတာ** — အရင်က ဖြစ်ခဲ့တဲ့ ရောဂါရဲ့ အမာရွတ်။",
  points=["အပေါ်ပုံ (A) — CXR၊ အဆုတ်အနားတစ်လျှောက် အဖြူထူထဲ","အောက်ပုံ (B) — CT၊ pleura တစ်လျှောက် အရမ်းဖြူတဲ့ (calcified) အလွှာ",
          "ခေါင်းစဉ် — Pleural thickening and calcification"],
  high=["အကြောင်းရင်း ၃ ခု — **Asbestos ထိတွေ့မှု · အရင်က TB · အရင်က empyema/haemothorax**။ MCQ မှာ asbestos ကို အများဆုံး မေးတယ်။"])

s(26,"Intrathoracic (Retrosternal) Goitre", key=True,
  core="လည်ပင်းက thyroid က **ရင်ဘတ်ထဲ ဆင်းသွားတာ**။ Superior mediastinum မှာ mass ဖြစ်ပြီး **trachea ကို ဘေးတွန်း**တယ်။",
  points=["A — CXR PA၊ အပေါ်ဘက် mediastinum ကျယ်နေပြီး အဖြူတုံး၊ trachea က ဘေးကို တွန်းခံရ",
          "B — Lateral၊ ရင်ဘတ် အပေါ်ရှေ့ပိုင်း (retrosternal) မှာ အဖြူတုံး"],
  high=["Goitre ရဲ့ အမှတ်အသား — **လည်ပင်းက အကျိတ်နဲ့ ဆက်နေတယ်** (ဆက်သွယ်ချက် ပြတ်မသွား)၊ **trachea ကို တွန်း သို့ ကျဉ်းစေတယ်**။",
        "Contrast မထည့်ဘဲ CT ရိုက်ရင်တောင် thyroid က သဘာဝအရ **ဖြူတယ် (iodine ကြောင့်)** — ဒါနဲ့ ခွဲလို့ရတယ်။"])

s(27,"Thymic Tumour (Thymoma)",
  core="**Anterior mediastinum** ရဲ့ အဖြစ်များဆုံး အကျိတ်။ နှလုံးအပေါ်ဘက် ရှေ့ပိုင်းမှာ ထိုင်နေတယ်။",
  points=["CXR PA","Mediastinum ရဲ့ တစ်ဖက်မှာ အဖြူတုံး ထွက်နေ၊ အနားသတ် ချောမွေ့","အဆုတ်ကျန်တစ်ဖက် ပုံမှန်"],
  high=["**Thymoma + ကြွက်သားအားနည်း/မျက်ခမ်းစွဲ = Myasthenia Gravis**။ ဒါ အမေးအများဆုံး တွဲချက်ပါ။ Thymoma လူနာ ၃၀–၄၀% မှာ MG ရှိတယ်။"])

s(28,"Teratoma",
  core="Anterior mediastinum မှာ ဖြစ်တဲ့ germ cell tumour။ ထဲမှာ **အဆီ၊ ထုံး၊ သွား** တွေတောင် ပါနိုင်တယ်။",
  points=["ဘယ်ဘက် — CXR၊ mediastinum ဘေးမှာ ကြီးမားတဲ့ အဖြူတုံး","ညာဘက် — sagittal (ဘေးဖြတ်) CT၊ ရင်ဘတ်ရှေ့ပိုင်းမှာ အလွှာမတူတဲ့ အရာတွေ ပါတဲ့ mass"],
  high=["CT မှာ **အဆီ (fat) နဲ့ ထုံး (calcium) ရောနေတာ တွေ့ရင် teratoma** လို့ အတိအကျ ပြောနိုင်တယ်။ ဒါ pathognomonic ပါ။"])

s(29,"Lymphoma", key=True,
  core="Mediastinum ထဲက **lymph node တွေ အစုလိုက် ကြီးလာပြီး ပေါင်းစပ် (bulky) ဖြစ်နေတာ** — mediastinum ကို နှစ်ဖက်စလုံး ကျယ်စေတယ်။",
  points=["ဘယ်ဘက် — CXR၊ mediastinum က နှစ်ဖက်လုံး ကျယ်နေ၊ အနားသတ် လှိုင်းထနေ (lobulated)",
          "ညာဘက် — CT ၂ ပုံ၊ ရင်ဘတ်ရှေ့ပိုင်းမှာ soft tissue mass ကြီး၊ အနားက သွေးကြောတွေကို ဝိုင်းရံနေ"],
  high=["🔴 **Anterior mediastinal mass = 4 T's** — **Thymoma · Teratoma · Thyroid (retrosternal goitre) · Terrible lymphoma**။ Slide 26–29 က ဒီ ၄ ခုပဲ။ **ဒါ ဒီ lecture ရဲ့ အမေးအရှိဆုံး MCQ ပါ။**",
        "Mediastinum အခန်း ၃ ခု — **ရှေ့ (anterior): 4 T's · အလယ် (middle): lymph node, aortic aneurysm · နောက် (posterior): neurogenic tumour**။"])

s(30,"Pleural Effusion — Chest Ultrasound", key=True,
  core="US မှာ **အရည်က အမည်း (anechoic)**။ Effusion ကြီးရင် အဆုတ်ကို လုံးဝ တွန်းဖယ်ထားတာ မြင်ရတယ်။",
  points=["ညာဘက် pleural effusion ကြီးတစ်ခုရဲ့ chest ultrasound ပုံ",
          "**e** = အမည်းနေရာ — effusion၊ အဆုတ်ကို လုံးဝ တွန်းဖယ်ထားတယ်",
          "**d** = အဖြူစင်းကြီး — diaphragm","**l** = အသည်း (liver)"],
  high=["Pleural effusion ကို **ဆေးထိုးထုတ် (aspiration) ဖို့ လမ်းညွှန်တာ US ပါ** — CT မဟုတ်ဘူး။ လူနာ ကုတင်ဘေးမှာ လုပ်လို့ရတယ်။",
        "US က **CXR ထက် ပိုသိမ်မွေ့တယ်** — CXR မှာ မတွေ့တဲ့ အရည် အနည်းငယ်ကိုတောင် တွေ့တယ် (~5 mL)။"])

s(31,"Left Upper Lobe Atelectasis — PA နဲ့ Lateral", key=True,
  core="LUL ပြုတ်ကျရင် **ရှေ့ဘက် (anterior) ကို လှိမ့်တက်သွားတယ်** — ဒါကြောင့် PA မှာ မှုန်ဝါးတဲ့ ဖြူ (veil) ဖြစ်ပြီး lateral မှာ fissure က ရှေ့ကို ရွှေ့သွားတယ်။",
  points=["ဘယ်ဘက် — CXR PA၊ ဘယ်ဘက် အပေါ်ပိုင်း တစ်ခုလုံး မှုန်ဝါးဖြူနေ (veil-like)၊ မြှားနဲ့ ညွှန်ထား",
          "ညာဘက် — Lateral၊ major fissure က ရှေ့ဘက်ကို ရွှေ့တက်နေ၊ မြှား ၃ ခုနဲ့ ညွှန်ထား",
          "အောက်စာတန်း — LUL atelectasis"],
  high=["**Veil-like opacity (မှုန်ဝါးဖုံးနေတဲ့ ဖြူ) = LUL collapse ရဲ့ classic ပုံ။** ရှင်းလင်းတဲ့ အနားသတ် မရှိတာက ထူးခြားချက်။",
        "Collapse ရဲ့ အထွေထွေ အမှတ်အသား — **အဆုတ်သေးသွား၊ fissure ရွှေ့၊ trachea/နှလုံး အဲဒီဘက် ဆွဲပါ၊ diaphragm တက်လာ၊ နံရိုးကြား ကျဉ်း**။"])

C = {
  "title": "02 · Respiratory Radiology — Part 2",
  "subtitle": "31 slides · ပုံကြည့်ပြီး ရောဂါခန့်မှန်းတဲ့ lecture · MCQ အတွက် core idea များ",
  "top": [
    "**Silhouette sign** — ဘယ်အနားသတ် ပျောက်လဲ ကြည့်ပြီး lobe ပြော (slide 6)",
    "**Anterior mediastinal mass = 4 T's** — Thymoma · Teratoma · Thyroid · Terrible lymphoma (slide 26–29)",
    "**Emphysema ၃ မျိုး** — Centrilobular=ဆေးလိပ်/အပေါ်ပိုင်း · Panlobular=alpha-1/အောက်ပိုင်း · Paraseptal=pneumothorax (slide 16–18)",
    "**Air bronchogram = pneumonia · Mucous bronchogram = obstructive collapse** (slide 10)",
    "**PE → CTPA ရိုက်၊ ဇစ်မြစ် DVT ကို Doppler US နဲ့ ရှာ** (slide 11–13)",
    "**Air-fluid level က erect film မှာပဲ ပေါ်တယ်** (slide 14)",
    "**Bronchiectasis = signet ring sign၊ HRCT က gold standard** (slide 20)",
    "**Pleural effusion aspiration ကို guide လုပ်တာ US** (slide 30)",
    "**LUL collapse = veil-like opacity** (slide 31)",
  ],
  "foot": "02 Respiratory Part 2 · 31 slides · slide ပေါ်မှာ တကယ်ရှိတာကိုပဲ points မှာ ရေးထားတယ်။ 🌟 Exam box က ထပ်ဖြည့် အသိပညာ။",
  "slides": S,
}
json.dump(C, open(__file__.replace(".py", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("slides:", len(S), "| key:", sum(1 for v in S.values() if v.get("key")))
