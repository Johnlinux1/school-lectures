# -*- coding: utf-8 -*-
# 05 Hepatobiliary — 49 slides. Claude reads the slides, Claude writes the Myanmar (TASTE #75).
# Rule: only what is ON the slide goes in points[]. Added exam knowledge goes in high[] (🌟 box).
import json
S = {}
def s(n, t, core=None, points=None, high=None, trap=None, key=False):
    S[str(n)] = {k: v for k, v in
                 dict(t=t, core=core, points=points or [], high=high or [], trap=trap or [], key=key).items() if v}

s(1,"Methods of Imaging the Hepatobiliary System", key=True,
  core="အသည်း/သည်းခြေလမ်းကြောင်း စစ်ဖို့ နည်းလမ်း ၁၀ မျိုး။ **အမြဲတမ်း US ကနေ စတယ်** — ဈေးပေါ၊ ရောင်ခြည်မရှိ၊ ကျောက်တုံးနဲ့ duct ကြီးနေတာကို အကောင်းဆုံးပြတယ်။",
  points=["1. Plain film","2. US — transcutaneous · intraoperative · endoscopic",
          "3. CT — routine staging (portal venous phase) · triple phase characterization · CT cholangiography",
          "4. MRI","5. ERCP","6. PTC","7. Operative cholangiography",
          "8. Post-operative (T-tube) cholangiography","9. Angiography — diagnostic နဲ့ interventional",
          "10. Radionuclide imaging — static (colloid) · dynamic (iminodiacetic acid derivatives)"],
  high=["**Obstructive jaundice လာရင် ပထမဆုံး ရိုက်တာ US ပါ။** Duct ကြီးနေလား မကြီးလားကို အရင်ဖြေတယ်။",
        "**ERCP က ကုလည်း ကုလို့ရတယ်** — ကျောက်ထုတ်၊ stent ထည့်။ MRCP ကတော့ ပုံပဲရိုက်တယ်၊ မကုနိုင်ဘူး။",
        "Portal venous phase = staging အတွက်။ Triple phase = အကျိတ် ဘာအမျိုးအစားလဲ ခွဲခြားဖို့ (slide 17)။"])

s(2,"Surgical Segments of the Liver (Couinaud)", key=True,
  core="အသည်းကို **segment ၈ ခု** ခွဲထားတယ်။ Segment တစ်ခုစီမှာ **ကိုယ်ပိုင် portal သွေးကြော၊ ကိုယ်ပိုင် သည်းခြေပြွန်** ရှိလို့ တစ်ခုတည်းကို ဖြတ်ထုတ်လို့ရတယ် — ဒါကြောင့် 'surgical' segment လို့ခေါ်တာ။",
  points=["ပုံမှာ segment I မှ VIII အထိ နံပါတ်တပ်ထား","အပြာရောင်က portal vein အကိုင်းအခက်တွေ — segment တွေကြားမှာ ခွဲပေးနေ"],
  high=["**Segment I = caudate lobe။** သူက သွေးကို ညာနဲ့ဘယ် နှစ်ဖက်စလုံးက ရတယ်၊ ဒါကြောင့် cirrhosis မှာ သူတစ်ခုတည်း ကြီးလာတတ်တယ်။",
        "ညာ/ဘယ် အသည်းကို ခွဲတဲ့ မျဉ်းက **middle hepatic vein (Cantlie's line)** ပါ — အပြင်က မြင်ရတဲ့ falciform ligament မဟုတ်ဘူး။ MCQ မှာ ဒါ မေးတတ်တယ်။"],
  trap=["အပြင်ကမြင်ရတဲ့ lobe နဲ့ surgical segment က **မတူဘူး**။ Segment IV က falciform ligament ရဲ့ ညာဘက်မှာ ရှိပေမယ့် **ဘယ်အသည်းပိုင်** ဖြစ်တယ်။"])

s(3,"Liver Segments on CT — A နဲ့ B အလွှာ",
  core="Segment တွေကို CT ပေါ်မှာ ဘယ်လိုရှာလဲ ဆိုတာ ပြတဲ့ပုံ။ **အပေါ်အလွှာ (A) မှာ တစ်စုံ၊ အောက်အလွှာ (B) မှာ နောက်တစ်စုံ** တွေ့ရတယ်။",
  points=["A (အပေါ်ပိုင်း အလွှာ) — **VIII · IVa · II · VII · I**","B (အောက်ပိုင်း အလွှာ) — **V · IVb · III · VI**",
          "မျဉ်းတွေက hepatic vein တွေနဲ့ fissure တွေအတိုင်း ဆွဲထားတာ"],
  high=["မှတ်နည်း — **hepatic vein တွေက ဘေးတိုက် (ညာ/ဘယ်) ခွဲတယ်၊ portal vein က အပေါ်/အောက် ခွဲတယ်။** ဒါကြောင့် portal vein အလွှာရဲ့ အပေါ်မှာ IVa/VIII၊ အောက်မှာ IVb/V ဖြစ်တာ။"])

s(4,"Liver Segments on CT — ထပ်ပြထားတဲ့ ပုံ",
  core="Slide 3 နဲ့ **အတူတူပါပဲ** — ဆရာက ထပ်ပြထားတာ။ Slide 3 ရဲ့ segment စာရင်းကိုပဲ ပြန်ကြည့်ပါ။",
  points=["A — VIII · IVa · II · VII · I","B — V · IVb · III · VI"])

s(5,"ERCP · PTC · T-Tube Cholangiogram", key=True,
  core="သည်းခြေပြွန်ထဲ contrast ထည့်ဖို့ **နည်း ၃ မျိုး** — အောက်ကနေ (ERCP) · အသည်းကို အပ်ဖောက်ပြီး အပေါ်ကနေ (PTC) · ခွဲစိတ်ထားတဲ့ ပြွန်ကနေ (T-tube)။",
  points=["ဘယ်ဘက် — **ERCP**၊ endoscope က duodenum ထဲကနေ ampulla ကို ဝင်၊ duct တွေ အနက်ပေါ်လာ",
          "အလယ် — **PTC**၊ အသည်းကို အပ်နဲ့ တိုက်ရိုက်ဖောက်ပြီး အပေါ်ပိုင်း duct တွေကို ဖြည့်",
          "ညာဘက် — **T-tube cholangiogram**၊ ခွဲစိတ်ပြီး ထည့်ထားတဲ့ ပြွန်ကနေ ဆေးရည်ထည့်"],
  high=["**ERCP** — ပိတ်ဆို့မှုက **အောက်ပိုင်း (low obstruction)** ဖြစ်ရင် ရွေး။ ကျောက်ထုတ်တာ၊ stent ထည့်တာ တစ်ခါတည်း လုပ်လို့ရ။",
        "**PTC** — ပိတ်ဆို့မှုက **အပေါ်ပိုင်း (high / hilar)** ဖြစ်ရင် ဒါမှမဟုတ် ERCP မအောင်မြင်ရင် ရွေး။",
        "**T-tube cholangiogram** — CBD ကို ခွဲပြီး ကျောက်ထုတ်ပြီးနောက် **ကျောက်ကျန်မကျန်** စစ်ဖို့။ ပြွန်မဖြုတ်ခင် ရိုက်တယ်။"],
  trap=["PTC လုပ်ဖို့ **duct တွေ ကြီးနေဖို့ လိုတယ်** — မကြီးရင် အပ်နဲ့ မထိနိုင်ဘူး။ ဒါကြောင့် US နဲ့ duct ကြီးမကြီး အရင်ကြည့်တာ။"])

s(6,"Diffuse Fat Infiltration — US",
  core="အသည်းမှာ အဆီများလာရင် US မှာ **ပိုဖြူ (echoreflective) လာတယ်**။ ဘယ်လောက်ဖြူလဲ ဆိုတာကို **ညာဘက်ကျောက်ကပ်ရဲ့ cortex နဲ့ ယှဉ်** ပြီး ဆုံးဖြတ်တယ်။",
  points=["US ပုံမှာ LIVER နဲ့ RT-KIDNEY (ညာဘက်ကျောက်ကပ်) နှစ်ခု တစ်ပုံထဲမှာ ပါနေတယ်",
          "အသည်းက ကျောက်ကပ် cortex ထက် **သိသိသာသာ ပိုဖြူနေတယ်**",
          "Slide စာသား — liver is abnormally echoreflective compared with the cortex of the adjacent right kidney"],
  high=["ပုံမှန်ဆိုရင် အသည်းနဲ့ ကျောက်ကပ် cortex က **အလင်းအမှောင် နီးနီးပါးပါး တူတယ်**။ အသည်းက သိသိသာသာ ပိုဖြူသွားရင် **fatty liver**။",
        "အဆီများရင် အသည်းက အသံလှိုင်းကို စုပ်ယူလို့ **အောက်ပိုင်း (deep) မှာ မှုန်သွားတယ်** — diaphragm ကို မမြင်ရတော့တာ နောက်ထပ် အမှတ်အသားပါ။"])

s(7,"Diffuse Fat Infiltration — Unenhanced CT",
  core="အဆီက density ကို **လျှော့ချ** တယ်။ ပုံမှန်မှာ အသည်းက spleen ထက် ပိုဖြူပေမယ့် အဆီများရင် **ပြောင်းပြန်ဖြစ်သွားတယ်** — အသည်းက ပိုမည်း၊ သွေးကြောတွေက ဖြူနေတယ်။",
  points=["Unenhanced CT — contrast မထည့်ရသေးဘူး",
          "အသည်း parenchyma က **attenuation သိသိသာသာ ကျနေ** (ပိုမည်းနေ)",
          "Spleen နဲ့ သွေးကြောတွေနဲ့ ယှဉ်ရင် ပုံမှန် ဆက်ဆံရေး **ပြောင်းပြန်** ဖြစ်နေ",
          "Slide စာသား — the shape and vascular architecture of the liver are normal"],
  high=["ပုံမှန်မှာ အသည်းက spleen ထက် **8–10 HU ပိုမြင့်တယ်**။ **အသည်း < spleen ဖြစ်သွားရင် fatty liver**။",
        "Contrast မထည့်ဘဲ သွေးကြောတွေ **အဖြူပေါ်နေရင်** ဒါ fatty liver ရဲ့ ထင်ရှားတဲ့ အမှတ်အသားပါ — သွေးကြောက မဖြူတာ၊ အသည်းက မည်းသွားတာ။"],
  trap=["**ပုံသဏ္ဌာန်နဲ့ သွေးကြောအပြင်အဆင် ပုံမှန်ပဲ ရှိတယ်** ဆိုတာ အရေးကြီးတယ် — cirrhosis ဆိုရင် အနားသတ် ကြမ်းပြီး lobe တွေ အရွယ်ပြောင်းသွားမယ်။ Fatty liver မှာ ပုံစံ မပြောင်းဘူး။"])

s(8,"Hepatocellular Carcinoma in a Cirrhotic Liver — US",
  core="Cirrhosis အသည်းက ကြမ်းတမ်းနေပြီးသားမို့ အကျိတ်က **texture အရ သိပ်မကွဲဘူး**။ သူ့ကို ဖော်ထုတ်ပေးတာ **အနားသတ်ကို ဖောင်းပြီး ပုံပျက်စေတာ** နဲ့ **ပတ်ပတ်လည် အမည်းကွင်း (capsule)** ပါ။",
  points=["Abnormal mass က အသည်း **အနားသတ်ကို ပုံပျက်စေ** နေတယ်",
          "အကျိတ်ရဲ့ texture က ပတ်ဝန်းကျင် အသည်းနဲ့ **အနည်းငယ်ပဲ ကွာတယ်**",
          "ပတ်လည်မှာ **reduced echoreflectivity 'capsule'** ရှိလို့ ပိုသိသာလာတယ်",
          "အနားက cirrhotic အသည်းမျက်နှာပြင်က **nodular (arrowheads)**","**Ascites** ရှိလို့ အနားသတ်ကို ပိုမြင်ရတယ်"],
  high=["**Cirrhosis = HCC ရဲ့ အကြီးဆုံး အန္တရာယ်အချက်။** ဒါကြောင့် cirrhosis လူနာကို US + AFP နဲ့ ၆ လတစ်ခါ screening လုပ်တာ။",
        "Ascites ရှိတာက အသည်းလုပ်ငန်း ပျက်နေပြီ (decompensated) ဆိုတာ ပြတယ်။"])

s(9,"Cirrhosis — CT (A) Unenhanced နဲ့ (B) Portal Phase",
  core="Cirrhosis ကို CT မှာ **သဲလွန်စ ၃ ခု** နဲ့ ဖတ်တယ် — **အနားသတ် ကြမ်းနေတာ · ညာ lobe သေးသွားတာ · varices ပေါ်နေတာ**။",
  points=["(A) unenhanced နဲ့ (B) portal phase CT နှစ်ပုံ","**Nodular margin** — အသည်းအနားသတ် မညီညာ",
          "**Atrophy of the hepatic right lobe** — ညာဘက်အသည်း သေးသွား",
          "**Large spleno-renal varices** — spleen နဲ့ ကျောက်ကပ်ကြားမှာ သွေးကြောကြီးတွေ"],
  high=["Varices ပေါ်နေတာက **portal hypertension** ရှိပြီ ဆိုတာ ပြောနေတာ — cirrhosis ရဲ့ နောက်ဆက်တွဲပါ။",
        "Cirrhosis ရဲ့ CT အမှတ်အသား အစုံ — **အနားသတ် nodular · ညာ lobe သေး၊ caudate နဲ့ ဘယ် lateral segment ကြီး · varices · splenomegaly · ascites**။"])

s(10,"Haemochromatosis — Unenhanced CT",
  core="သံဓာတ်က density ကို **တင်** ပေးတယ်။ ဒါကြောင့် contrast မထည့်ဘဲ **အသည်းက spleen ထက် ပိုဖြူနေတယ်** — fatty liver ရဲ့ တိုက်ရိုက် ပြောင်းပြန်ပါ။",
  points=["Unenhanced CT section","အသည်းက **diffuse increased attenuation** — တစ်ခုလုံး ပိုဖြူနေ",
          "Spleen နဲ့ ယှဉ်ကြည့်ရင် အသည်းက သိသိသာသာ ပိုဖြူ"],
  high=["မှတ်ရလွယ်အောင် — **အဆီ = မည်း၊ သံ = ဖြူ** (contrast မထည့်ဘဲ ရိုက်တဲ့ CT မှာ)။",
        "Contrast ထည့်ပြီးရင် ဒီခြားနားချက် ပျောက်သွားတယ် — ဒါကြောင့် **unenhanced CT မှာပဲ ဖတ်လို့ရတာ**။"])

s(11,"Iron in the Liver — T2w MRI: Haemochromatosis vs Haemosiderosis", key=True,
  core="သံဓာတ်က T2 signal ကို **သတ်ပစ်တယ်** — အသည်း အမည်းကြီး ဖြစ်သွားတယ်။ နှစ်မျိုးလုံး အသည်းမည်းတယ်။ **ခွဲခြားပေးတာက spleen ပါ။**",
  points=["T2w MRI ၂ ပုံ — (A) Haemochromatosis · (B) Haemosiderosis",
          "နှစ်ခုလုံးမှာ **liver signal က ပုံမှန်မဟုတ် နိမ့်နေ (မည်းနေ)**",
          "Slide စာသား — haemosiderosis မှာ **spleen ပါ signal နိမ့်** တယ်၊ ဘာလို့လဲဆိုတော့ reticuloendothelial system (RES — spleen/bone marrow က ဖမ်းယူတဲ့ စနစ်) က သံဓာတ် ပြည့်သွားလို့",
          "Haemochromatosis မှာတော့ သံဓာတ်က **hepatocyte (အသည်းဆဲလ်) ထဲမှာပဲ** အဓိက စုတယ်"],
  high=["🔴 **MCQ ရဲ့ ခွဲခြားချက် တစ်ချက်တည်း — spleen ကို ကြည့်။**",
        "**Spleen ပါ မည်းနေ → Haemosiderosis** (သွေးသွင်းလွန်လို့ ဖြစ်တာ၊ RES မှာ စု)",
        "**Spleen ပုံမှန် → Haemochromatosis** (မျိုးရိုးလိုက် ရောဂါ၊ hepatocyte မှာ စု)",
        "Haemochromatosis က အသည်းဆဲလ်ကို ဖျက်လို့ **cirrhosis နဲ့ HCC (hepatocellular carcinoma) အထိ သွားတယ်**။ Haemosiderosis က အဲ့လောက် မဆိုးဘူး။"])

s(12,"Iron in the Liver — ထပ်ပြထားတဲ့ ပုံ",
  core="Slide 11 နဲ့ **အတူတူပါပဲ**။ ခွဲခြားချက် တစ်ချက်တည်းကို ပြန်မှတ် — **spleen ပါ မည်းရင် haemosiderosis၊ spleen ပုံမှန်ရင် haemochromatosis**။",
  points=["T2w MRI — (A) Haemochromatosis · (B) Haemosiderosis"])

s(13,"Liver Abscess — US",
  core="အပြည်းအိတ်က US မှာ **အတွင်းမည်း (အရည်) + နံရံထူပြီး မညီညာ** ဖြစ်တယ်။ နံရံ မညီညာတာက cyst ရိုးရိုးနဲ့ ခွဲတဲ့ အချက်ပါ။",
  points=["US ပုံမှာ အသည်းထဲမှာ အဝိုင်းပုံ အမည်းတစ်ခု",
          "**Reduced echoreflectivity** — အထဲက အရည်ကြောင့် မည်းနေတာ",
          "**Thickened irregular wall (arrowheads)** — မြှားညွှန်ထားတဲ့ နံရံက ထူပြီး မညီညာ"],
  high=["Simple cyst က **နံရံ ပါးပါး၊ ချောမွေ့၊ အထဲ လုံးဝ မည်း၊ နောက်ကွယ်မှာ အလင်းပိုတက် (posterior enhancement)**။ Abscess က **နံရံထူ၊ မညီညာ၊ အထဲမှာ အမှုန်တွေ ပါ**။"])

s(14,"Liver Abscess — Portal Phase CT",
  core="CT မှာ abscess က **အမည်းကွက်တွေ ပတ်လည်မှာ အဖြူကွင်း (ring enhancement)** နဲ့ ပေါ်တယ်။ ဒါပေမယ့် **ဒီပုံက metastasis နဲ့ ခွဲလို့ မရဘူး** — slide က အဲဒါကို တိုက်ရိုက် ပြောထားတယ်။",
  points=["Portal phase CT ၂ ခု — လူနာ ၂ ဦး ခွဲပြထား",
          "(A) **Multiple low attenuation lesions with ring enhancement (arrowheads)**",
          "Slide စာသား — ဒီပုံစံက **nonspecific** ဖြစ်ပြီး **metastatic deposits နဲ့ ထပ်တူနီးပါး တူတယ်**",
          "(B) မှာ **septae** (အတွင်းအကန့်) · အလယ်မှာ low attenuation · ဘေးမှာ **sympathetic pleural effusion** — ဒါတွေက ရောဂါရှာဖို့ ကူတယ်"],
  high=["**Sympathetic (reactive) pleural effusion** = ရောဂါက diaphragm အောက်မှာ ရှိလို့ အပေါ်ကနေ တုံ့ပြန်တဲ့ အရည်။ Abscess ဘက် ယိမ်းစေတဲ့ အချက်ပါ။",
        "အဖြေအတိအကျ လိုရင် **US/CT-guided aspiration** — အရည်က ပြည် ဟုတ်မဟုတ် တိုက်ရိုက်စစ်၊ ကုသတာလည်း တစ်ခါတည်း ဖြစ်သွားတယ်။"],
  trap=["CT ပုံတစ်ခုတည်းနဲ့ **abscess လား metastasis လား မဆုံးဖြတ်နဲ့**။ ဖျားလား၊ သွေးဖြူဥ တက်လား၊ ကင်ဆာ history ရှိလားဆိုတဲ့ **clinical picture က ဆုံးဖြတ်တာ**။"])

s(15,"Haemangioma — US",
  core="Haemangioma က အသည်းရဲ့ **အဖြစ်အများဆုံး အကျိတ်အနာမဲ့**။ US မှာ **ဖြူဖြူ၊ အနားသတ် ရှင်းရှင်း၊ သေးသေး** လေးအဖြစ် ပေါ်တယ်။",
  points=["**Sagittal section** — အသည်းရဲ့ ညာဘက် lobe ကို ဖြတ်ရိုက်ထား၊ ပုံပေါ်က label က RLL",
          "**Well-defined, echoreflective (ဖြူတဲ့) lesion** တစ်ခု",
          "အရွယ်အစား တိုင်းဖို့ + အမှတ်အသား ၂ ခု (calipers) ထားထား"],
  high=["Haemangioma က **အမျိုးသမီးတွေမှာ ပိုများ**၊ ပုံမှန်အားဖြင့် **ရောဂါလက္ခဏာ မပြဘူး** — တခြားအကြောင်းနဲ့ US ရိုက်လို့ မတော်တဆ တွေ့တာများတယ်။",
        "US က ဖြူတဲ့လုံး တွေ့ရင် haemangioma ဖြစ်နိုင်တယ် — ဒါပေမယ့် **အတည်ပြုဖို့ delayed CT ဒါမှမဟုတ် MRI လုပ်ရတယ် (slide 16)**။"])

s(16,"Haemangioma — Delayed CT: Gradual Infilling", key=True,
  core="Haemangioma ရဲ့ **လက်မှတ်**က အချိန်ပါ — contrast က **အနားကနေ စဖြူပြီး အလယ်ကို တဖြည်းဖြည်း ဖြည့်သွားတယ်**။ ဒါကြောင့် နောက်ကျမှ ရိုက်တဲ့ ပုံတွေ လိုတာ။",
  points=["Delayed CT ပုံ ၄ ပုံ — အချိန်အလိုက် တစ်ပုံပြီးတစ်ပုံ",
          "Slide စာသား — **typical enhancement pattern on delayed CT examination with gradual infilling by contrast medium**",
          "ပထမပုံတွေမှာ အလယ်က မည်းနေပြီး နောက်ပုံတွေမှာ တဖြည်းဖြည်း ဖြူလာတာ တွေ့ရ"],
  high=["🔴 **Peripheral nodular enhancement → centripetal (အလယ်ကို) infilling = haemangioma။** ဒါ MCQ မှာ တိုက်ရိုက် မေးတယ်။",
        "ဒါကြောင့် slide 17 မှာ **haemangioma ဆိုရင် 5 မိနစ် နဲ့ 10 မိနစ် delayed ပုံ ရိုက်ရမယ်** လို့ ပါတာ။",
        "Metastasis ကတော့ **ပြောင်းပြန်** — အနားက ဖြူပြီး အလယ်က နောက်ဆုံးထိ မည်းနေတယ် (necrosis)၊ ဘယ်တော့မှ မဖြည့်ဘူး။"])

s(17,"CT Phases — Single-phase · Triple · Quadruple", key=True,
  core="Contrast ထည့်ပြီး **ဘယ်အချိန်မှာ ရိုက်လဲ** ဆိုတာနဲ့ အဖြေ ပြောင်းတယ်။ အချိန်တွေကို အလွတ်မှတ်ပါ — ဒါ text slide ဖြစ်လို့ MCQ ထုတ်ရ အလွယ်ဆုံးပါ။",
  points=["**Single-phase (portal phase)** — bolus စထိုးပြီး **60–70 စက္ကန့်**",
          "**Early arterial** — **25 စက္ကန့်**","**Late arterial** — **35 စက္ကန့်**",
          "Early + late arterial + portal venous = **triple phase** — **hepatocellular cancer သံသယရှိရင်** သုံးတယ်",
          "**'Delayed' or 'equilibrium' phase — 180 စက္ကန့် = quadruple phase**",
          "တချို့ဌာနတွေမှာ triple phase ဆိုတာ arterial + portal + delayed လို့ ယူတယ်",
          "**Haemangioma — 5 မိနစ် နဲ့ 10 မိနစ်** မှာ delayed ပုံတွေ ရိုက်တယ်"],
  high=["🔴 မှတ်ရမယ့် တွဲချက် ၂ ခု — **Triple phase = HCC (hepatocellular carcinoma)** · **Delayed (5/10 မိနစ်) = haemangioma**။",
        "**Routine staging CT က portal venous phase** ပါ (slide 1) — အသည်းက ဒီအချိန်မှာ အဖြူဆုံးဖြစ်လို့ metastasis (မည်းတဲ့အစက်) တွေ အပေါ်လွင်ဆုံး ဖြစ်တယ်။",
        "HCC က **arterial သွေးကြောကနေ** သွေးရတယ် — ဒါကြောင့် arterial phase မှာ တောက်ဖြူလာပြီး portal phase မှာ ပြန်မှိန် (wash-out) သွားတယ်။"])

s(18,"Hepatocellular Carcinoma — Dynamic T1w MRI (Gadolinium)",
  core="CT ရဲ့ triple phase အတွေးအခေါ်ကို MRI မှာလည်း လုပ်လို့ရတယ် — **gadolinium မထိုးခင် နဲ့ ထိုးပြီး** နှစ်ပုံ ယှဉ်ကြည့်တာ။",
  points=["Dynamic T1w ပုံ ၂ ပုံ — (A) **before** နဲ့ (B) **after IV gadolinium DTPA (diethylenetriamine penta-acetic acid — MRI contrast ဆေး)** injection",
          "Slide စာသား — HCC ကို **detection လုပ်ရာမှာ ပိုကောင်းစေတယ်**",
          "အထူးသဖြင့် **optimal T2w imaging မရနိုင်တဲ့အခါ ဒါမှမဟုတ် artefact ကြောင့် ပုံပျက်နေတဲ့အခါ**"],
  high=["Gadolinium က **MRI ရဲ့ contrast** ပါ — CT မှာသုံးတဲ့ iodine contrast မဟုတ်ဘူး။ ကျောက်ကပ်ဆိုးနေရင် သတိထားရတယ်။"])

s(19,"Multiphase CT — တစ်နေရာတည်းကို အချိန်အမျိုးမျိုးမှာ ရိုက်ထားတဲ့ ပုံ",
  core="အလွှာတစ်ခုတည်းကို **အချိန် ၃ ခါ** ရိုက်ထားတဲ့ ပုံစုံပါ — slide 17 က phase သီအိုရီကို လက်တွေ့ပြတာ။",
  points=["Axial CT ၃ ပုံ — အလွှာ တစ်ခုတည်း၊ contrast အဆင့် မတူ",
          "ညာဘက်အခြမ်းမှာ လုံးဝိုင်း lesion တစ်ခု — ပထမပုံမှာ မှုန်နေပြီး နောက်ပုံတွေမှာ **တောက်ဖြူလာ**",
          "🔴 **ဒီ slide ရဲ့ စာတန်းကို ဆရာရဲ့ overlay အကွက်တွေက ဖုံးထားလို့ မဖတ်ရဘူး** — ရောဂါနာမည်ကို slide ကနေ အတည်မပြုနိုင်ပါ"],
  high=["Phase အလိုက် ဘယ်လိုပြောင်းလဲ ဆိုတာကို slide 16 (haemangioma — အနားက စဖြူ၊ အလယ်ကို ဖြည့်) နဲ့ slide 17 (အချိန်စာရင်း) နဲ့ တွဲဖတ်ပါ။"],
  trap=["ဒီ slide မှာ စာတန်း မရှိတော့လို့ **ရောဂါနာမည် ခန့်မှန်းပြီး မကျက်ပါနဲ့**။ Phase ဆိုတဲ့ သဘောတရားကိုပဲ ယူပါ။"])

s(20,"ERCP — Biliary Obstruction ကြောင့် Cholangitis",
  core="သည်းခြေပြွန် **ပိတ် → ဘက်တီးရီးယား ပွား → cholangitis**။ ERCP က ပိတ်နေတဲ့နေရာကို ပြရုံမက **ဖွင့်ပေးလို့လည်း ရတယ်** — ဒါကြောင့် ကုသမှုပါ ဖြစ်သွားတာ။",
  points=["ERCP ပုံ — endoscope က duodenum ထဲမှာ၊ contrast က duct တွေထဲ တက်သွား",
          "အနီရောင်ဝိုင်းပြထားတဲ့နေရာမှာ **obstruction**","အပေါ်ပိုင်း duct တွေ ကြီးနေ (dilated)"],
  high=["**Ascending cholangitis ရဲ့ Charcot's triad — ဖျား + ဝမ်းဗိုက်ညာဘက်အပေါ် နာ + အဝါရောင်။** Reynolds' pentad ဆိုရင် သွေးပေါင်ကျ + စိတ်ရှုပ် ထပ်ပေါင်း။",
        "Cholangitis က **emergency** ပါ — ပဋိဇီဝဆေးပေးပြီး **duct ကို အမြန် ဖွင့်ပေးရတယ် (ERCP drainage)**။"])

s(21,"Percutaneous Transhepatic Cholangiogram",
  core="အသည်းကို အပ်နဲ့ တိုက်ရိုက်ဖောက်ပြီး ဆေးရည်ထည့်တာ။ **အပေါ်ပိုင်း duct တွေကို အကောင်းဆုံးပြတယ်** — ERCP က အောက်ကနေ တက်လာလို့ အပေါ်ပိုင်းကို မရောက်နိုင်တဲ့အခါ သုံးတယ်။",
  points=["Duct တွေ အနက်ရောင် အကိုင်းအခက်ပုံစံနဲ့ ပေါ်နေတယ်",
          "အသည်းကို ဖြတ်ဝင်သွားတဲ့ အပ်ရဲ့ မျဉ်းကြောင်း မြင်ရ",
          "🔴 **ဒီ slide မှာ စာတန်း မပါဘူး** — ရှေ့က slide 5 ရဲ့ PTC ပုံနဲ့ တွဲဖတ်ပါ"],
  high=["PTC ရဲ့ အန္တရာယ်တွေ — **သွေးယိုစိမ့်၊ သည်းခြေယိုစိမ့် (bile leak/biliary peritonitis)၊ ရောဂါပိုး**။ သွေးခဲမှု ကောင်းမကောင်း အရင်စစ်ရတယ်။"])

s(22,"T-Tube Cholangiogram — Normal Biliary Anatomy", key=True,
  core="ဒီ slide က **သည်းခြေပြွန်ရဲ့ ပုံမှန် anatomy ကို နာမည်တပ်ပေးထားတဲ့ slide** ပါ။ ဒါက exam မှာ ပုံပြပြီး နာမည်မေးတတ်တဲ့ ပုံစံ။",
  points=["**Right hepatic duct** နဲ့ **left hepatic duct** — အပေါ်မှာ နှစ်ခု ပေါင်းဆုံ",
          "ပေါင်းဆုံပြီး **common hepatic duct** ဖြစ်လာ",
          "အောက်ဘက်မှာ **Common Bile Duct**","**T-tube** — အောက်ကနေ ကွေးဝင်နေတဲ့ ပြွန်"],
  high=["Cystic duct က common hepatic duct နဲ့ ပေါင်းလိုက်မှ **CBD** ဖြစ်တာ။ ဒါ anatomy ရဲ့ အခြေခံ။",
        "**CBD ရဲ့ ပုံမှန် အချင်း ≤ 6 mm**။ အသက် ၆၀ ကျော်ရင် ဆယ်စုနှစ်တစ်ခုကို 1 mm ထပ်ခွင့်ပြု၊ **သည်းခြေအိတ်ဖြတ်ထားရင် 10 mm အထိ** လက်ခံတယ်။",
        "T-tube cholangiogram ကြည့်ရမယ့် အချက် ၂ ခု — **ကျောက် ကျန်နေသလား** နဲ့ **duodenum ထဲကို contrast လွတ်လွတ်လပ်လပ် စီးသလား**။"])

s(23,"T-Tube Cholangiogram — ထပ်ပြထားတဲ့ ပုံ",
  core="Slide 22 နဲ့ **အတူတူပါပဲ**။ နာမည် ၅ ခုကို ပြန်ရွတ် — right hepatic duct · left hepatic duct · common hepatic duct · Common Bile Duct · T-tube။",
  points=["အညွှန်းတပ်ထားတဲ့ T-tube cholangiogram ပုံ"])

s(24,"Gallstones — US", key=True,
  core="US မှာ ကျောက်တုံးရဲ့ **အမှတ်အသား ၃ ခု — ဖြူတယ် · နောက်မှာ အရိပ် (shadow) ချတယ် · လူနာလှည့်ရင် ရွေ့တယ်**။ ၃ ခုလုံး ပြည့်မှ ကျောက်ပါ။",
  points=["US မှာ **multiple small shadowing stones** — သေးသေးလေးတွေ အများကြီး၊ နောက်မှာ အရိပ်ပါ",
          "Slide စာသား — **a normal fold lies near the gallbladder neck** — သည်းခြေအိတ်လည်ပင်းနားမှာ ပုံမှန် အခေါက်တစ်ခု ရှိတယ်"],
  high=["**US က gallstone အတွက် ~95% တိကျတယ်** — ပထမဆုံး ရွေးရမယ့် စစ်ဆေးမှု။",
        "**Gallstone ရဲ့ ~10–15% ပဲ plain X-ray မှာ ပေါ်တယ်** (ထုံးဓာတ်ပါတဲ့ အမျိုးအစားပဲ)။ ဒါကြောင့် X-ray နဲ့ မရှာတာ။",
        "**Kidney stone ကတော့ ပြောင်းပြန် — ~90% က X-ray မှာ ပေါ်တယ်။** ဒီနှစ်ခု လဲမှတ်တတ်လို့ MCQ မှာ ထောင်ချောက်ဆင်တယ်။"],
  trap=["🔴 **လည်ပင်းနားက ပုံမှန် fold ကို ကျောက်လို့ မမှတ်မိပါစေနဲ့** — slide က ဒါကို သီးသန့် ထောက်ပြထားတယ်။ Fold က **အရိပ်မချဘူး၊ လူနာလှည့်လည်း မရွေ့ဘူး**။"])

s(25,"Gallbladder Polyps — US",
  core="Polyp နဲ့ ကျောက်ကို ခွဲတဲ့ အချက် ၂ ခု — **polyp က အရိပ်မချဘူး (nonshadowing)** နဲ့ **နံရံမှာ ကပ်နေလို့ မရွေ့ဘူး (nondependent)**။",
  points=["(A) **Solitary, nondependent and nonshadowing polyp (arrow)** — တစ်ခုတည်း၊ မရွေ့၊ အရိပ်မချ",
          "(B) **Multiple, nonshadowing cholesterol polyps** — သေးသေးလေးတွေ အများကြီး"],
  high=["**Dependent = မြေဆွဲအားအတိုင်း အောက်ဆုံးကို ကျ (ကျောက်)။ Nondependent = နံရံမှာ တွယ်နေ (polyp)။** လူနာကို လှည့်ခိုင်းပြီး စစ်လို့ရတယ် — ကျောက်က ရွေ့မယ်၊ polyp က မရွေ့ဘူး။",
        "**Cholesterol polyp က အဖြစ်အများဆုံး၊ အနာမဲ့** ဖြစ်တယ်။",
        "Polyp က **10 mm ကျော်ရင် ကင်ဆာဖြစ်နိုင်ခြေ ရှိလို့ cholecystectomy** စဉ်းစားတယ်။"])

s(26,"Gallbladder Carcinoma — US နဲ့ CT", key=True,
  core="Polyp တစ်ခုက **အောက်က နံရံကို ဖောက်ထွက်နေပြီ ဆိုရင် ကင်ဆာ** ဖြစ်ပြီ။ နံရံရဲ့ အဆက်အစပ် ပြတ်သွားတာကို ကြည့်တာပါ။",
  points=["(A) **Polyp with breach of continuity of the underlying wall (arrow)** — polyp အောက်က နံရံ ဆက်စပ်မှု ပြတ်နေ",
          "(B) **Advanced carcinoma extending outside the fundus** — အိတ်ရဲ့ အောက်ဆုံးပိုင်းကနေ အပြင်ကို ထွက်နေ",
          "(B) မှာ **nodal metastasis posterior to the pancreatic head (arrow)** — pancreatic head နောက်မှာ lymph node ကြီးနေ",
          "Slide စာသား — **an associated stone can be seen in the gallbladder neck** — လည်ပင်းမှာ ကျောက်တစ်လုံး ပါနေ"],
  high=["**Gallstone က gallbladder carcinoma ရဲ့ အဓိက အန္တရာယ်အချက်** — ဒီ slide မှာတောင် ကျောက် ပါနေတာ။",
        "**Porcelain (ထုံးတက်နေတဲ့) gallbladder** လည်း ကင်ဆာနဲ့ ဆက်စပ်တယ်။",
        "Gallbladder carcinoma က အသည်းကို **တိုက်ရိုက် ကူးတယ်** (segment IVb/V) — အနီးဆုံးမို့လို့။"],
  trap=["**Polyp တိုင်း ကင်ဆာ မဟုတ်ဘူး။** ခွဲတဲ့အချက်က **အရွယ်အစား (>10 mm)** နဲ့ **နံရံကို ဖောက်ထားလား** ဆိုတာပါ။"])

s(27,"Acute Cholecystitis with Localized Perforation — US နဲ့ CT",
  core="နံရံထူပြီး **အပေါက်ပေါက်သွားတာ**။ US မှာ နံရံမှာ အကွက်လပ် (defect) မြင်ရပြီး CT မှာ ဘေးပတ်လည်မှာ အရည်နဲ့ အဆီရောင်ရမ်းမှု ပေါ်တယ်။",
  points=["(A) **US** — thickened gallbladder wall မှာ **local defect (arrow)**",
          "(B) **CT** — **small amount of intraperitoneal fluid** နဲ့ **oedema of adjacent fat**"],
  high=["**Acute cholecystitis ရဲ့ US အမှတ်အသား ၄ ခု** — နံရံ **3 mm ထက်ထူ** · လည်ပင်းမှာ **ကျောက်ညပ်** · **pericholecystic fluid** · **sonographic Murphy's sign** (probe နဲ့ ဖိရင် နာ)။",
        "Fat stranding (အဆီမှာ မှုန်ဝါးလာတာ) က **ရောင်ရမ်းမှု ရှိပြီ** ဆိုတဲ့ CT ရဲ့ အထင်ရှားဆုံး အချက်ပါ။"])

s(28,"Low Biliary Obstruction — Pancreatic Head Tumour", key=True,
  core="Pancreatic head အကျိတ်က **သူ့ကို ဖြတ်သွားတဲ့ ပြွန် ၂ ခုစလုံးကို ဖိပိတ်တယ်** — CBD နဲ့ pancreatic duct။ နှစ်ခုလုံး ကြီးနေတာကို **double duct sign** လို့ ခေါ်တယ်။",
  points=["**Multislice CT with curved coronal reformat** — ပြွန်တစ်ခုလုံးကို တစ်ပုံထဲမှာ ဖြောင့်အောင် ပြန်ဖွဲ့ပြထားတာ",
          "**Pancreatic head tumour (arrows)** က **common bile duct နဲ့ pancreatic duct နှစ်ခုလုံးကို obstruct** လုပ်နေ",
          "အပေါ်မှာ gallbladder ကြီးဖောင်းနေ"],
  high=["🔴 **Double duct sign = pancreatic head carcinoma ဖြစ်တယ်လို့ သက်သေမပြနိုင်မချင်း ယူဆရမယ်။** MCQ ရဲ့ အကြိုက်ဆုံး တစ်ခု။",
        "**Courvoisier's law** — နာကျင်မှုမရှိဘဲ အဝါရောင်ဖြစ်ပြီး **gallbladder ကို စမ်းမိရင် ကျောက်ကြောင့် မဟုတ်** (ကျောက်ဆိုရင် အိတ်က ကြုံ့နေပြီးသား)၊ **အကျိတ်** ဘက် စဉ်းစားရမယ်။",
        "**Curved / coronal reformat** က ပြွန်လိုက်နေတာကြောင့် ပြွန်တစ်ခုလုံးကို တစ်ပုံထဲမှာ ပြနိုင်တာ — axial ပုံမှာဆို ပြွန်က အပိုင်းပိုင်း ဖြတ်သွားတယ်။"])

s(29,"MRCP (Normal)", key=True,
  core="MRCP က **contrast မထိုးဘူး၊ အပ်မစိုက်ဘူး**။ ကိုယ်ခန္ဓာထဲက **အရည်ကိုပဲ ဖြူအောင် ပြတဲ့ MRI** ပါ — ဒါကြောင့် သည်းခြေရည်နဲ့ pancreatic juice တွေက အလိုလို ဖြူပေါ်လာတယ်။",
  points=["ခေါင်းစဉ် — **MRCP (Normal)**","**GB** = gallbladder — ဘယ်ဘက်မှာ ဖြူဖြူကြီး",
          "**D** = duodenum · **S** = stomach — အရည်ရှိလို့ သူတို့လည်း ဖြူနေတယ်",
          "မြှားတွေက duct တွေကို ညွှန်ထား၊ arrowhead တွေက pancreatic duct ကို ညွှန်ထား"],
  high=["🔴 **MRCP = ရောဂါရှာဖို့ (diagnostic သာ)။ ERCP = ရှာလည်းရ၊ ကုလည်းရ (diagnostic + therapeutic)။** ဒါ ခွဲမေးတတ်တယ်။",
        "ERCP မှာ **pancreatitis ဖြစ်နိုင်ခြေ (~3–5%)** ရှိလို့ **ကုဖို့မလိုရင် MRCP ကို ဦးစားပေးတယ်**။"],
  trap=["MRCP မှာ အစာအိမ်နဲ့ အူထဲက အရည်တွေလည်း ဖြူနေတယ် — **ဒါတွေကို duct လို့ မမှတ်မိစေနဲ့**။ ဒါကြောင့် slide မှာ S နဲ့ D ကို နာမည်တပ်ပေးထားတာ။"])

s(30,"MRCP — 3D Image",
  core="Slide 29 ရဲ့ အတူတူကို **3D ပုံစံနဲ့ ပြထားတာ** — သည်းခြေပြွန်စနစ် တစ်ခုလုံးကို အပင်တစ်ပင်လို မြင်ရတယ်။",
  points=["အပေါ်ဘယ်ဘက်မှာ **MRCP** လို့ ရေးထား","သည်းခြေပြွန် အကိုင်းအခက်တွေ · gallbladder · pancreatic duct — အားလုံး ဖြူဖြူပေါ်နေ",
          "ဘယ်ဘက်မှာ gallbladder ကြီး၊ ညာဘက်မှာ ပြွန်အကိုင်းအခက်များ"],
  high=["3D reconstruction က **ပိတ်နေတဲ့နေရာကို အပေါ်စီးကနေ ကြည့်ရသလို** ဖြစ်စေတယ် — ခွဲစိတ်ဆရာဝန်အတွက် အသုံးဝင်တယ်။"])

s(31,"Filling Defects in the CBD",
  core="**ဖြူနေတဲ့ ပြွန်ထဲမှာ အမည်းကွက်** = filling defect။ တစ်ခုခုက ဆေးရည်နေရာကို ယူထားလို့ မည်းနေတာ — အဖြစ်အများဆုံးက **ကျောက်**။",
  points=["ခေါင်းစဉ် — **Filling defects in CBD**","(A) နဲ့ (B) ပုံ ၂ ပုံ — ဖြူနေတဲ့ ပြွန်ထဲမှာ အမည်းကွက်တွေ",
          "(B) မှာ မြှားတွေနဲ့ အမည်းကွက်တွေကို ညွှန်ပြထား"],
  high=["**Filling defect ရဲ့ differential** — **ကျောက် (အများဆုံး) · အကျိတ် (cholangiocarcinoma) · သွေးခဲ · လေပူဖောင်း · သန်ကောင်**။",
        "ကျောက်က **အောက်ဘက် (dependent) မှာ နေတယ်၊ ဝိုင်းပြီး အနားရှင်း**။ အကျိတ်က **ပြွန်နံရံကနေ ထွက်လာပြီး အနားမညီညာ၊ ပြွန်ကို ကျဉ်းစေတယ်**။"],
  trap=["**လေပူဖောင်းကို ကျောက်လို့ မမှတ်မိစေနဲ့** — လေက **အပေါ်ဆုံးကို တက်တယ်၊ လူနာလှည့်ရင် နေရာပြောင်းတယ်**။ ကျောက်က အောက်မှာပဲ ကျန်ခဲ့တယ်။"])

s(32,"Methods of Imaging the Pancreas",
  core="Pancreas က **အူထဲက လေတွေ နောက်မှာ ပုန်းနေတယ်** — ဒါကြောင့် US က မကြာခဏ မမြင်ရဘူး။ **လက်တွေ့မှာ CT က အဓိက** ဖြစ်တယ်။",
  points=["1. Plain abdominal films","2. US — transcutaneous · intraoperative · endoscopic",
          "3. CT","4. MRI","5. ERCP","6. Arteriography — coeliac axis · superior mesenteric artery"],
  high=["🔴 **Pancreas အတွက် ရွေးချယ်မှု အဆင့်မြင့်ဆုံးက contrast-enhanced CT** ပါ — US က bowel gas ကြောင့် ယုံကြည်ရမှု နည်းတယ်။",
        "**Endoscopic US** က pancreas နဲ့ အနီးဆုံးမို့ **အသေးဆုံး အကျိတ်တွေကို အကောင်းဆုံးမြင်ရပြီး biopsy ပါ ယူလို့ရတယ်**။"])

s(33,"Plain X-ray Abdomen — Pancreatic Calcification", key=True,
  core="Plain film မှာ **ဗိုက်အလယ်၊ ကျောရိုး L1–L2 အတိုင်း ကန့်လန့်ဖြတ် အဖြူအစက်တွေ** တွေ့ရင် — ဒါ **chronic pancreatitis** ပါ။ ဒီတစ်ခုက plain film နဲ့ တန်းဖတ်လို့ရတဲ့ နည်းနည်းလေးထဲက တစ်ခု။",
  points=["ခေါင်းစဉ် — **Plain x ray abdomen · Pancreatic calcification**",
          "ကျောရိုး အပေါ်ပိုင်းရဲ့ ဘေးနှစ်ဖက်မှာ **အဖြူ အစက်အပြောက်တွေ (speckled calcification)**",
          "Pancreas ရဲ့ လမ်းကြောင်းအတိုင်း ကန့်လန့် ပြန့်နေတယ်"],
  high=["🔴 **Pancreatic calcification = chronic pancreatitis**။ ဒါက အလွန် တိကျတဲ့ အမှတ်အသားပါ။",
        "**Chronic pancreatitis ရဲ့ အဖြစ်အများဆုံး အကြောင်းရင်းက အရက်** (မြန်မာနိုင်ငံမှာလည်း)။",
        "**Acute pancreatitis မှာတော့ calcification မရှိဘူး** — အချိန်ယူရတဲ့ ပြောင်းလဲမှုမို့လို့။"])

s(34,"Pancreatic Calcification — ထပ်ပြထားတဲ့ ပုံ",
  core="Slide 33 နဲ့ **အတူတူပါပဲ**။ တစ်ကြောင်းတည်း ပြန်မှတ် — **L1–L2 အတိုင်း ကန့်လန့် အဖြူအစက် = chronic pancreatitis**။",
  points=["Plain x ray abdomen — pancreatic calcification"])

s(35,"Pancreas on US — Landmark Anatomy",
  core="Pancreas ကို US မှာ ရှာတဲ့နည်း — **သွေးကြောတွေကို အရင်ရှာ**။ Splenic vein က pancreas body ရဲ့ **ကျောပေါက်မှာ ကပ်နေတယ်** — အဲဒါက အကောင်းဆုံး landmark ပါ။",
  points=["အညွှန်းတပ်ထားတဲ့ US ပုံ — **pancreas · splenic vein · SMA (superior mesenteric artery) · portal confluence · IVC · aorta**",
          "Splenic vein က pancreas ရဲ့ နောက်ဘက်မှာ ကန့်လန့်ဖြတ် သွားနေ",
          "SMA က aorta ကနေ ထွက်ပြီး အောက်ကို ဆင်းသွား",
          "အောက်ဆုံးမှာ **IVC** နဲ့ **aorta** — ကျောရိုးရှေ့မှာ ဘေးချင်းယှဉ်"],
  high=["**Portal confluence** = splenic vein နဲ့ superior mesenteric vein ပေါင်းဆုံပြီး portal vein ဖြစ်တဲ့နေရာ — **pancreas neck ရဲ့ တည့်တည့်နောက်မှာ** ရှိတယ်။",
        "အကျိတ်က portal confluence ကို ဝိုင်းပတ်နေပြီဆိုရင် **ခွဲထုတ်လို့ မရတော့ဘူး (unresectable)** — ဒါကြောင့် staging မှာ ဒီနေရာကို အထူးကြည့်တာ။"])

s(36,"Normal Pancreas — US နဲ့ Arterial Phase CT",
  core="ပုံမှန် pancreas ဘယ်လိုရှိလဲ ဆိုတာ မှတ်ထားမှ ရောဂါကို ခွဲလို့ရမယ်။ **အနားသတ်က lobulated (အလုံးလေးတွေလို) ဖြစ်တာ ပုံမှန်ပါ**။",
  points=["(A) **Real-time US** — normal pancreatic parenchyma (black arrowheads) · pancreatic duct တစ်ပိုင်း (white arrowhead) · **SMA (superior mesenteric artery)** နဲ့ **SMV (superior mesenteric vein)** · **L = liver**",
          "(B) **Arterial phase CT** — normal pancreatic parenchyma (white arrows) နဲ့ **branching coeliac axis**",
          "Slide စာသား — **the normal lobulated contour of the pancreas is shown**"],
  high=["**Lobulated contour က ပုံမှန်ပါ — အကျိတ်လို့ မမှတ်မိစေနဲ့။** အသက်ကြီးလာရင် အဆီများလာလို့ ပိုသိသာလာတယ်။",
        "**Pancreatic duct ရဲ့ ပုံမှန် အချင်း ≤ 3 mm**။ ကြီးနေရင် အောက်ပိုင်းမှာ တစ်ခုခု ပိတ်နေပြီ။"])

s(37,"Mild Acute Pancreatitis — CT (A–C)", key=True,
  core="Acute pancreatitis မှာ ကြည့်ရမှာ **ဂလင်းကိုယ်တိုင်** မဟုတ်ဘူး — **ဂလင်းပတ်လည်က အဆီ ရောင်နေတာ (peripancreatic fat/fluid)** ကို ကြည့်တာ။",
  points=["(A) ဂလင်းက **mild swelling**၊ **uniformly enhance** ဖြစ်ပေမယ့် **indistinct margins** — peripancreatic **oedema** ကြောင့်",
          "(A) မှာ **coeliac axis ပတ်လည်မှာ inflammatory tissue (arrow)**",
          "(B) Pancreatic head အဆင့်မှာ **peripancreatic fat ထဲ infiltration** နဲ့ **Gerota's fascia ရဲ့ ရှေ့မှာ အရည် (arrows)**",
          "(C) လူနာ တစ်ယောက်တည်း မဟုတ် — **peripancreatic fluid ရှိပေမယ့် ဂလင်းက ပုံမှန် enhance** ဖြစ်နေ"],
  high=["🔴 **ဂလင်းက uniformly enhance ဖြစ်နေသေးရင် necrosis မဖြစ်သေးဘူး = mild** ပါ။ **Enhance မဖြစ်တဲ့ အပိုင်း ပေါ်လာမှ necrotizing pancreatitis**။",
        "**Acute pancreatitis ကို CT နဲ့ ရောဂါရှာတာ မဟုတ်ဘူး** — ရောဂါရှာတာ **clinical + serum amylase/lipase** ပါ။ CT က **၇၂ နာရီကျော်မှ** necrosis နဲ့ နောက်ဆက်တွဲတွေ ကြည့်ဖို့ ရိုက်တာ။",
        "**Gerota's fascia** = ကျောက်ကပ်ကို ဝိုင်းထားတဲ့ အမြှေး။ ဒါကို ကျော်ပြီး ပျံ့နေတာက ရောင်ရမ်းမှု ဘယ်လောက် ပြင်းလဲ ပြတယ်။"])

s(38,"Pancreatic Abscess — Dynamic CT",
  core="Pancreatitis ရဲ့ နောက်ဆက်တွဲ — **အရည်အိတ်တစ်ခု ဖြစ်လာပြီး ပတ်လည်မှာ ဆေးရည်စွဲတဲ့ အဖြူကွင်း (enhancing capsule)** ရှိလာတယ်။ ဒီကွင်းက **ရောဂါပိုးဝင်ပြီ** ဆိုတဲ့ သဲလွန်စ။",
  points=["Dynamic CT မှာ **fluid collection** ကြီးတစ်ခု",
          "ပတ်လည်မှာ **contrast-enhancing capsule (arrowheads)**",
          "Slide စာသား — **percutaneous aspiration showed the fluid to be pus**",
          "**The abscess was drained by percutaneous catheter** — အပေါက်ဖောက်ပြီး ပြွန်နဲ့ ထုတ်လိုက်တယ်"],
  high=["**Abscess ထဲမှာ လေပူဖောင်းလေးတွေ (gas bubbles) တွေ့ရင် ရောဂါပိုးရှိတာ သေချာပြီ** — အူနဲ့ ဆက်နေတာ မဟုတ်ရင်။",
        "ကုသမှုက **percutaneous catheter drainage** — ခွဲစိတ်တာထက် အန္တရာယ် နည်းတယ်။"])

s(39,"Developing Pancreatic Pseudocyst", key=True,
  core="Pancreatitis ဖြစ်ပြီး **၃ ပတ်ကြာတဲ့အထိ အရည်က မပျောက်ဘဲ ကျန်နေပြီး ပါးလွှာတဲ့ အကာ (capsule) စဖွဲ့လာရင်** — ဒါ pseudocyst ဖြစ်လာပြီ။",
  points=["Slide စာသား — **three weeks after the onset of acute pancreatitis, a fluid collection persists**",
          "**This is developing a thin capsule** — ပါးလွှာတဲ့ အကာ စဖွဲ့နေပြီ",
          "CT မှာ ဂလင်းရှေ့မှာ အရည်အိတ် အကြီးကြီး"],
  high=["🔴 **'Pseudo' ဖြစ်ရတဲ့ အကြောင်း — အတွင်းနံရံမှာ epithelium မရှိဘူး**၊ ရောင်ရမ်းပြီး ဖြစ်လာတဲ့ အမြှေးပဲ ရှိတယ်။ ဒါကို MCQ မှာ တိုက်ရိုက်မေးတယ်။",
        "**နံရံ အပြည့်အဝ ဖြစ်ဖို့ ၄–၆ ပတ် ယူတယ်။**",
        "**6 cm အောက်ဆိုရင် တစ်ဝက်နီးပါး အလိုလို ပျောက်တယ်** — ချက်ချင်း မကုဘဲ စောင့်ကြည့်တယ်။ ကြီးနေရင် ဒါမှမဟုတ် လက္ခဏာပြရင်မှ drainage လုပ်တယ်။"])

s(40,"CT Abdomen — Chronic Pancreatitis",
  core="Chronic pancreatitis ရဲ့ CT ပုံ — **ဂလင်းထဲမှာ အဖြူအစက်တွေ (calcification)**။ Slide 33 က plain film မှာ မြင်တာကို CT မှာ ပိုကြည်အောင် ပြတာပါ။",
  points=["ခေါင်းစဉ် — **CT abdomen · Chronic pancreatitis**",
          "ဂလင်းရဲ့ လမ်းကြောင်းအတိုင်း **အဖြူစက်ကလေးများ** ပြန့်နေတယ်",
          "ပုံက အနီးကပ် ချဲ့ထားလို့ အနားပတ်ဝန်းကျင်ကို သိပ်မမြင်ရဘူး"],
  high=["**Chronic pancreatitis ရဲ့ CT အမှတ်အသား ၃ ခု** — **calcification · pancreatic duct ကြီးပြီး အဖုအထစ်နဲ့ ('chain of lakes') · ဂလင်း သေးသွား (atrophy)**။"])

s(41,"Pancreatic Trauma — CT",
  core="ဗိုက်ကို တုံးတိတိ ဒဏ်ရာရရင် **pancreas က ကျောရိုးပေါ်မှာ ညပ်ပြီး အလယ်က ကျိုးသွားတယ် (fracture)**။ အရေးကြီးဆုံးက **main pancreatic duct ပါ ပြတ်သွားလား** ဆိုတာ။",
  points=["Slide စာသား — **following direct blunt trauma to the abdomen the pancreas is seen to be fractured (arrow)**",
          "**There was disruption of the main pancreatic duct** — ပင်မပြွန် ပြတ်သွားတယ်",
          "CT မှာ ဂလင်းကို ဖြတ်သွားတဲ့ မျဉ်းကြောင်း မြှားနဲ့ ညွှန်ပြထား"],
  high=["🔴 **Main pancreatic duct ပြတ်သွားလား ဆိုတာက ကုသမှုကို ပြောင်းပစ်တယ်** — ပြတ်ရင် ခွဲစိတ်ရတယ်။ မပြတ်ရင် စောင့်ကြည့်လို့ရတယ်။",
        "Pancreas က **retroperitoneal** ဖြစ်လို့ အစပိုင်းမှာ လက္ခဏာ မပေါ်တတ်ဘူး — **ပထမ CT မှာ ပုံမှန်လိုတောင် ဖြစ်နိုင်တယ်**၊ ဒါကြောင့် ပြန်ရိုက်ရတာ။"])

s(42,"Examination of the Spleen",
  core="Spleen စစ်ဖို့ နည်းလမ်း စာရင်း။ လက်တွေ့မှာ **US က ပထမ (အရွယ်အစားနဲ့ ဒဏ်ရာအတွက်)၊ CT က trauma မှာ အတိကျဆုံး**။",
  points=["Plain films of the abdomen","Ultrasound of the spleen","Computed tomography",
          "Magnetic resonance imaging","Scintigraphy","Portography"],
  high=["**Trauma လူနာမှာ spleen က ပေါက်ကွဲအလွယ်ဆုံး အင်္ဂါ** — သွေးပေါင်တည်ငြိမ်ရင် **contrast CT**၊ မတည်ငြိမ်ရင် **FAST US** နဲ့ ကုတင်ဘေးမှာ တန်းစစ်တယ်။",
        "**Scintigraphy** က spleen တစ်သျှူး တကယ်ရှိမရှိ ပြတယ် — splenectomy ပြီးနောက် **accessory spleen** ရှာဖို့ သုံးတယ်။"])

s(43,"Plain X-ray — Splenomegaly",
  core="Plain film မှာ **ဘယ်ဘက်အပေါ်ပိုင်းက အရိပ်ကြီး ကြီးလာပြီး အစာအိမ်နဲ့ အူတွေကို အလယ်/အောက်ကို တွန်းချ** ထားရင် splenomegaly ဖြစ်တယ်။",
  points=["ခေါင်းစဉ် — **plain x ray · splenomegaly**","ဘယ်ဘက် အပေါ်ပိုင်းမှာ soft tissue အရိပ်ကြီးတစ်ခု",
          "ဘေးက အူထဲက လေတွေ တွန်းခံထားရတယ်"],
  high=["**Spleen ရဲ့ ပုံမှန် အရှည် ≤ 12 cm** (US မှာ တိုင်းတာ)။ 12 cm ကျော်ရင် splenomegaly။",
        "Plain film က splenomegaly ကို **ကြီးကြီးမားမား ဖြစ်မှ** ပြတယ် — **US က ပိုတိကျတယ်**။"])

s(44,"Spleen — US",
  core="Spleen ရဲ့ ပုံမှန် US ပုံ — **spleen · hilum · ကျောက်ကပ်** ကို တစ်ပုံထဲမှာ ပြထားတယ်။ Hilum ကနေ သွေးကြောတွေ ဝင်ထွက်တယ်။",
  points=["အညွှန်း ၃ ခု — **Spleen · Hilum · Kidney**","Spleen က ကျောက်ကပ်ရဲ့ အပေါ်ဘေးမှာ ကပ်နေ",
          "Source — K. L. Butler, M. Harisinghani: Acute Care Surgery: Imaging Essentials"],
  high=["**Spleen ရဲ့ echotexture က ပုံမှန်မှာ ညီညာပြီး၊ ကျောက်ကပ် cortex ထက် အနည်းငယ် ပိုဖြူတယ်။**",
        "Spleen ကို **ဘယ်ဘက် နံရိုး ၉–၁၁ ကြားက** ကြည့်ရတယ် — ဒါကြောင့် နံရိုးကျိုးရင် spleen ဒဏ်ရာကို သံသယရှိရမယ်။"])

s(45,"Polysplenia — CT",
  core="Spleen တစ်လုံးတည်း အစား **သေးသေးလေးတွေ အများကြီး** ဖြစ်နေတာ။ မွေးရာပါ ဖွဲ့စည်းပုံ ချွတ်ယွင်းချက်ပါ။",
  points=["**Contrast-enhanced axial CT**","**Multiple small discrete splenic tissues (arrows)**",
          "နေရာ — **left subphrenic space**၊ အစာအိမ်နဲ့ ကပ်လျက်"],
  high=["**Polysplenia က တစ်ခုတည်း လာခဲတယ်** — နှလုံးချွတ်ယွင်းချက်၊ အူလိမ်တာ (malrotation)၊ အင်္ဂါတွေ နေရာလွဲတာ (situs abnormality) တို့နဲ့ တွဲတတ်တယ်။",
        "**Accessory spleen (splenunculus) နဲ့ မမှားစေနဲ့** — accessory spleen က ပုံမှန် spleen တစ်လုံး **အပြင်** မှာ ထပ်ပါတဲ့ သေးသေးလေး၊ လူ ၁၀–၃၀% မှာ ရှိတယ်၊ ပုံမှန်ပါ။"])

s(46,"Splenic Artery Aneurysm in Extrahepatic Portal Vein Obstruction — CT Angio",
  core="Portal vein ပိတ်နေတော့ **သွေးက ဘေးလမ်းတွေကနေ ရှာဖွေစီးဆင်း** တယ် — splenic artery/vein တွေ ဖိအားတက်ပြီး **အကြောဖောင်း (aneurysm)** ဖြစ်လာတယ်။",
  points=["ခေါင်းစဉ် — **Splenic Artery Aneurysm in Extrahepatic Portal Vein Obstruction — CT Angio**",
          "CT angiogram မှာ သွေးကြောတွေ တောက်ဖြူပေါ်နေ",
          "မြှားညွှန်ထားတဲ့နေရာမှာ သွေးကြော **ဖောင်းကြီးနေတဲ့ အပိုင်း**",
          "အနားမှာ ကွေးကောက်နေတဲ့ collateral သွေးကြောများ"],
  high=["**Splenic artery က visceral artery aneurysm တွေထဲမှာ အဖြစ်အများဆုံး** (~60%)။",
        "အန္တရာယ်က **ပေါက်ကွဲတာ**။ **2 cm ကျော်ရင်** ဒါမှမဟုတ် **ကိုယ်ဝန်ဆောင်ဖြစ်ရင်** ကုသဖို့ စဉ်းစားတယ် — ကိုယ်ဝန်ဆောင်မှာ ပေါက်ကွဲနှုန်း အများဆုံး။"])

s(47,"Splenic Artery Calcification",
  core="Splenic artery က အသက်ကြီးလာရင် **ကွေးကောက်ပြီး ထုံးတက်လာတယ်** — ပုံမှာ **ကွေးနေတဲ့ အဖြူမျဉ်း** အဖြစ် ပေါ်တယ်။ များသောအားဖြင့် **အနာမဲ့** ပါ။",
  points=["ခေါင်းစဉ် — **Spleenic artery calcification** (slide မှာ ရေးထားတဲ့အတိုင်း)",
          "CT မှာ အနီရောင် စက်ဝိုင်းနဲ့ ဝိုင်းပြထားတဲ့ နေရာ",
          "အထဲမှာ **ကွေးကောက်နေတဲ့ အဖြူပိုင်းများ** — ထုံးတက်နေတဲ့ သွေးကြောနံရံ"],
  high=["🔴 **Plain film မှာ ဒါက pancreatic calcification လို့ အလွယ်တကူ ထင်စေတယ်** — နေရာချင်း နီးလို့ပါ။ ခွဲခြားချက်က **splenic artery ရဲ့ ထုံးက ကွေးကောက်တဲ့ ပြွန်ပုံစံ (tubular/serpiginous)** ဖြစ်ပြီး pancreatic calcification က **အစက်အပြောက် ပြန့်နေတာ (speckled)** ဖြစ်တယ် (slide 33 နဲ့ ယှဉ်ကြည့်)။"])

s(48,"MRI — Liver, Haemochromatosis",
  core="Slide 11 ရဲ့ အတူတူ — **သံဓာတ်ကြောင့် အသည်း အမည်းကြီး** ဖြစ်နေတာ။ ဘေးက spleen နဲ့ ယှဉ်ကြည့်တာ အမြဲ မမေ့ပါနဲ့။",
  points=["ခေါင်းစဉ် — **MRI, Liver, Hemochromatosis** (slide ရဲ့ စာလုံးပေါင်းအတိုင်း)",
          "MRI ပုံမှာ အသည်းက **signal နိမ့်ပြီး မည်းနေ**","ဘေးက spleen က အသည်းထက် ပိုဖြူနေတယ်"],
  high=["**Spleen က ပုံမှန်ဖြစ်နေလို့ haemochromatosis ဘက် ယိမ်းတယ်** — haemosiderosis ဆိုရင် spleen ပါ မည်းရမယ် (slide 11 ရဲ့ ခွဲခြားချက်)။"])

s(49,"MRI — Liver Abscess",
  core="အသည်းညာဘက် lobe ထဲမှာ **အဝိုင်းကြီး တစ်ခု၊ အလယ်က အရည်၊ ပတ်လည်မှာ အကာ** — abscess ရဲ့ ပုံစံပါ။ Slide 13, 14 က US/CT ပုံတွေနဲ့ တွဲဖတ်ပါ။",
  points=["ခေါင်းစဉ် — **MRI, Liver Abscess**","ညာဘက် အသည်း lobe ထဲမှာ လုံးဝိုင်း lesion ကြီး တစ်ခု",
          "အလယ်ပိုင်းက ပတ်ဝန်းကျင်နဲ့ မတူ၊ အနားသတ်က ရှင်းရှင်းလင်းလင်း",
          "🔴 **Slide ခေါင်းစဉ်က MRI လို့ ရေးထားပေမယ့် ပုံရဲ့ အသွင်က CT နဲ့ ပိုတူတယ်** — ပုံအမျိုးအစားထက် **abscess ရဲ့ ပုံစံ** ကိုပဲ မှတ်ပါ"],
  high=["Abscess ရဲ့ ပုံစံက **modality မရွေး တူတယ်** — **အလယ်မှာ အရည် · ပတ်လည်မှာ အကာ (rim) · ဘေးမှာ ရောင်ရမ်းမှု**။ US (slide 13)၊ CT (slide 14)၊ MRI (ဒီ slide) — သုံးမျိုးလုံးမှာ အတူတူပါပဲ။"])

C = {
  "title": "05 · Hepatobiliary Radiology",
  "subtitle": "49 slides · အသည်း · သည်းခြေ · ပန်ကရိယ · သရက်ရွက် · MCQ core ideas",
  "abbrev": {
    "CBD": "Common Bile Duct",
    "GB": "Gallbladder",
    "PTC": "Percutaneous Transhepatic Cholangiography",
    "HCC": "Hepatocellular Carcinoma",
    "SMA": "Superior Mesenteric Artery",
    "SMV": "Superior Mesenteric Vein",
    "AFP": "Alpha-Fetoprotein",
    "EUS": "Endoscopic Ultrasound",
    "HU": "Hounsfield Unit",
    # deck-scoped: in a hepatobiliary US, RLL is the right lobe of the LIVER,
    # not the right lower lobe of lung that ABBR would give. TASTE #77.
    "RLL": "Right Lobe of Liver",
  },
  "top": [
    "**Obstructive jaundice → US အရင်ရိုက်။ Duct ကြီးလား မကြီးလား ကို အရင်ဖြေ** (slide 1)",
    "**Triple phase = HCC · Delayed 5/10 မိနစ် = haemangioma** (slide 16, 17)",
    "**Haemangioma = အနားက စဖြူ → အလယ်ကို ဖြည့် (centripetal infilling)** (slide 16)",
    "**သံဓာတ် ခွဲခြားချက် — spleen ပါ မည်းရင် haemosiderosis၊ spleen ပုံမှန်ရင် haemochromatosis** (slide 11)",
    "**Fatty liver = အသည်း spleen ထက် မည်း · Haemochromatosis = အသည်း spleen ထက် ဖြူ** — unenhanced CT မှာ (slide 7, 10)",
    "**Double duct sign** — CBD နဲ့ pancreatic duct နှစ်ခုလုံး ကြီး = **pancreatic head carcinoma** (slide 28)",
    "**Gallstone ရဲ့ ~10–15% ပဲ X-ray မှာ ပေါ်တယ် · Kidney stone က ~90% ပေါ်တယ်** (slide 24)",
    "**ERCP = ရှာလည်းရ ကုလည်းရ · MRCP = ရှာရုံသာ** (slide 5, 29)",
    "**L1–L2 အတိုင်း ကန့်လန့် အဖြူအစက် = chronic pancreatitis** (slide 33)",
    "**Pseudocyst မှာ epithelium မရှိဘူး · နံရံဖွဲ့ဖို့ ၄–၆ ပတ်** (slide 39)",
    "**Acute pancreatitis ကို amylase/lipase နဲ့ ရှာတာ၊ CT က ၇၂ နာရီကျော်မှ နောက်ဆက်တွဲ ကြည့်ဖို့** (slide 37)",
  ],
  "foot": "05 Hepatobiliary · 49 slides · slide ပေါ်မှာ တကယ်ရှိတာကိုပဲ points မှာ ရေးထားတယ်။ 🌟 Exam box က ထပ်ဖြည့် အသိပညာ။",
  "slides": S,
}
json.dump(C, open(__file__.replace(".py", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("slides:", len(S), "| key:", sum(1 for v in S.values() if v.get("key")))
