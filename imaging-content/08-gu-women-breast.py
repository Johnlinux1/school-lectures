# -*- coding: utf-8 -*-
# 08 GU / Women / Breast — 139 slides.
# TASTE #80: EXPLAIN the slide, never retype its caption. #78: photo-only slides get one line.
import json
S = {}
def s(n, t, core=None, points=None, high=None, trap=None, key=False):
    S[str(n)] = {k: v for k, v in
                 dict(t=t, core=core, points=points or [], high=high or [], trap=trap or [], key=key).items() if v}

# ---------- BREAST ----------
s(1,"ခေါင်းစဉ် slide",
  core="**URORADIOLOGY FOR MEDICAL STUDENTS** — Prof. Kyi Kyi Aye, Radiology Department, University of Medicine (1), New Yangon General Hospital။ ဘေးက ပုံက **contrast ထည့်ထားတဲ့ X-ray** ဖြစ်ပြီး pelvi-calyceal system နဲ့ ureter ကို ညွှန်ထားတယ်။")

s(2,"Imaging Techniques — မိန်းမကိုယ်တွင်း အင်္ဂါအတွက်", key=True,
  core="ဒီစာရင်းက **တစ်ခုပြီးတစ်ခု အဆင့်တက်သွားတာ** — ရိုးရိုး X-ray → အသံလှိုင်း → ဆေးရည်ထည့်ပြီး တိုက်ရိုက်ကြည့် → အလွှာလိုက်ဖြတ် → သံလိုက်။ နောက်ဆုံးက **ကုသတာပါ လုပ်လို့ရတဲ့ angiography**။",
  points=["**Plain films (pelvic X-ray)**",
          "**Ultrasound** — **TAS** (ဗိုက်ပေါ်ကနေ) · **TVS** (မိန်းမကိုယ်ထဲကနေ၊ ပိုနီးလို့ ပိုကြည်) · **3D/4D** · **SIS**",
          "**Fluoroscopy (HSG)** — သားအိမ်နဲ့ တံခွန်ပြွန်ထဲ ဆေးရည်ထည့်ပြီး တိုက်ရိုက်ကြည့်",
          "**Computed Tomography** · **Magnetic Resonance Imaging**",
          "**Angiography** — ရှာရုံမက **ကုလို့ရတယ်** — infertility နဲ့ **bleeding (PPH / TAE)** အတွက် interventional procedure"])

s(3,"Breast Imaging — နည်းလမ်း ၄ မျိုး", key=True,
  core="Slide က **mammography ရဲ့ ရည်ရွယ်ချက်ကို တိုက်ရိုက်ပြောတယ် — စောစော ဖမ်းဖို့**။ စောစောတွေ့ရင် ပျောက်နိုင်ချေ များပြီး၊ အဲဒါကြောင့် သေဆုံးနှုန်း ကျလာတာ။",
  points=["**x-ray mammography · digital mammography · ultrasound · magnetic resonance imaging**",
          "Slide စာသား — mammography ကို မှန်မှန်ကန်ကန် သုံးရင် **early နဲ့ highly curable stage** မှာ ဖမ်းလို့ရတယ်",
          "**Breast cancer mortality က ကျလာတယ်** — early diagnosis များလာတာနဲ့ ကုသမှု ပိုကောင်းလာတာကြောင့်"])

s(4,"ဘယ်သူ့ကို ဘယ်တော့ စစ်ရမလဲ — Asymptomatic နဲ့ Symptomatic", key=True,
  core="🔴 **အဓိက ပိုင်းခြားမှုက အသက် ၄၀ ပါ။** ၄၀ မတိုင်ခင်က **ကိုယ်တိုင်စမ်း + ဆရာဝန်စမ်း**၊ ၄၀ ရောက်မှ **mammogram** စတယ်။",
  points=["**အသက် 20 ကျော် — လစဉ် breast self-examination**",
          "**20–40 — ၃ နှစ်တစ်ခါ physical examination** ထပ်ဖြည့်",
          "**အသက် 40 — baseline mammogram တစ်ခု ရိုက်**",
          "**40 ကျော် — နှစ်စဉ် mammogram + physical examination**",
          "**Symptomatic** (အလုံးစမ်းမိ · မပျောက်တဲ့ မသက်မသာ · အရေပြားချိုင့် · နို့သီးက အရည်ထွက်) ဖြစ်ရင် — **အသက်မရွေး** mammography နဲ့ တခြား diagnostic study (ultrasound၊ တခါတရံ MRI) လုပ်ရမယ်"])

s(5,"Breast — Summary and Key Points", key=True,
  core="ဒီ slide က breast အပိုင်းရဲ့ **အနှစ်ချုပ်**။ အဓိကက — **သေဆုံးနှုန်းကို လျှော့နိုင်တာ screening ပဲ**၊ ပြီးတော့ **mammogram ရဲ့ အရည်အသွေးက လုပ်တဲ့သူပေါ် မူတည်တယ်**။",
  points=["Breast cancer က **အမျိုးသမီးတွေရဲ့ အဖြစ်အများဆုံး ကင်ဆာတွေထဲက တစ်ခု**",
          "သေဆုံးနှုန်းကို လျှော့နိုင်တာ — **self-examination · clinical examination · screening mammography**",
          "**Baseline mammogram — asymptomatic အားလုံးကို အသက် 40 မှာ**၊ 40 ကျော်ရင် **နှစ်စဉ်** (American Cancer Society နဲ့ ACR လမ်းညွှန်)",
          "**ကျွမ်းကျင်တဲ့ technologist က radiologist ကြီးကြပ်မှုအောက်မှာ လုပ်မှ** — ပုံအရည်အသွေး ကောင်းပြီး ရောင်ခြည် နည်းတယ်",
          "**Ultrasound / MRI က လူနာအုပ်စု တစ်စုအတွက်ပဲ** — အားလုံးအတွက် မဟုတ်ဘူး"])

s(6,"Mammography — စက်ပုံ",
  core="Mammogram စက်ရဲ့ ဓာတ်ပုံ — နို့ကို **ပြားအောင် ညှစ်ပြီး ရိုက်တာ**။ ပါးအောင်ညှစ်မှ တစ်သျှူးတွေ မထပ်တော့ဘဲ ရောင်ခြည်လည်း နည်းတယ်။")

s(7,"Normal Mammogram — View ၂ မျိုး", key=True,
  core="🔴 **နို့တစ်ဖက်ကို view ၂ ခုနဲ့ ရိုက်တယ်** — အပေါ်ကနေ (**CC**) နဲ့ ဘေးစောင်းကနေ (**MLO**)။ တစ်ခုတည်းနဲ့ ဆိုရင် တစ်သျှူးတွေ ထပ်နေလို့ အလုံးက ပုန်းသွားနိုင်တယ်။",
  points=["**CC — craniocaudal** (အပေါ်ကနေ ဖိရိုက်)",
          "**MLO — medial-lateral-oblique** (ဘေးစောင်း)။ ဒီ view မှာ **pectoralis muscle** ပါလာတယ် — ပါလာမှ နို့တစ်ခုလုံး ပါပြီလို့ သိရတာ",
          "R နဲ့ L တံဆိပ်နဲ့ နှစ်ဖက် ယှဉ်ပြထား — **ယှဉ်ကြည့်လို့ရအောင် တစ်ပုံထဲမှာ တင်တာ**"])

s(8,"Small Breast Cancer (5 mm)",
  core="🔴 **ဒီ slide ရဲ့ point က အရွယ်အစားပါ — 5 mm**။ လက်နဲ့ စမ်းလို့ မရသေးတဲ့ အရွယ်ကို mammogram က ဖမ်းနိုင်တယ် ဆိုတာ ပြတာ။ ဒါက slide 3 ရဲ့ 'early and highly curable' ကို ပုံနဲ့ သက်သေပြတာ။",
  points=["(A) mammogram မှာ မြှားညွှန်ထားတဲ့ အစက်ကလေး · (B) အနီးကပ် ချဲ့ပုံ"])

s(9,"Breast Cancer — ပုံ ၃ ပုံ",
  core="အလုံးကြီးလာတဲ့ အဆင့်အမျိုးမျိုးကို ပုံ ၃ ပုံနဲ့ ပြထားတယ် — အသေးလေးကနေ သိသိသာသာ အဖြူတုံးကြီးအထိ။",
  points=["ပုံသုံးပုံလုံးမှာ အလုံးကို **ဝိုင်းပြထား**၊ တစ်ခုချင်း အရွယ်အစားနဲ့ ထင်ရှားမှု မတူ"])

s(10,"Malignant Calcifications",
  core="**ကင်ဆာဖြစ်နေတဲ့ ပြွန်ထဲမှာ ဆဲလ်တွေ သေပြီး ထုံးတက်လာတယ်** — ဒါကြောင့် အလုံး မပေါ်ခင်ကတည်းက **ထုံးအစက်လေးတွေ (calcifications)** အရင်ပေါ်တာ။ mammogram က အဲဒါကို ဖမ်းတာ။",
  points=["ပုံ ၂ ပုံ — အဖြူအစက်အပြောက် အစုအဝေးများ"])

s(11,"Calcifications in Mammogram — Malignant", key=True,
  core="🔴 **ထုံးအစက်ရဲ့ ပုံစံက ဘယ်ကနေ လာလဲ ပြောပြတယ် — ပြွန်ထဲမှာ ဖြစ်တာဆိုရင် ပြွန်ရဲ့ ပုံစံအတိုင်း မျဉ်းလိုက် (linear) ဖြစ်နေမယ်**။ အဲဒါကြောင့် linear calcification က ကင်ဆာဘက် ညွှန်တာ။",
  points=["**Fine linear calcification** — အသေးစား မျဉ်းလိုက် (ဘယ်ဘက်ပုံ)",
          "**Coarse linear calcifications** — အကြမ်းစား မျဉ်းလိုက် (ညာဘက်ပုံ)"])

s(12,"Calcifications — Malignant (ထပ်ပြထားတာ)",
  core="Slide 11 နဲ့ **အတူတူ**။ ပြွန်ရဲ့ **အကိုင်းအခက်ပုံစံ (branching pattern)** အတိုင်း ထုံးတက်နေတာက ပြွန်ထဲမှာပဲ ကန့်သတ်နေသေးတဲ့ ကင်ဆာ (**DCIS**) ကို ညွှန်တယ် — **အလုံး မပေါ်ခင် ဖမ်းလို့ရတဲ့ အဆင့်**။")

s(13,"Benign Calcifications",
  core="🔴 **အနာမဲ့ ထုံးက ကြီးပြီး အနားရှင်းတယ်** — ကင်ဆာရဲ့ အသေးအမွှား၊ မျဉ်းလိုက်၊ အနားမရှင်းတာနဲ့ တိုက်ရိုက် ဆန့်ကျင်ဘက်။ ဒါကြောင့် ပုံနှစ်ခုကို ယှဉ်ပြထားတာ။")

s(14,"Ultrasound — စက်ပုံ", core="US စက်ရဲ့ ဓာတ်ပုံ။")

s(15,"Simple Cyst နဲ့ Fibroadenoma — US မှာ ဘယ်လို ခွဲလဲ", key=True,
  core="🔴 **နှစ်ခုလုံး အနားရှင်းတယ် (well-defined) — ဒါကြောင့် နှစ်ခုလုံး အနာမဲ့ဘက် ညွှန်တယ်။ ခွဲတဲ့အချက်က အထဲမှာ ဘာရှိလဲ —**",
  points=["**C = simple cyst** — အထဲက အရည်မို့ **လုံးဝ အမည်း (anechoic)**",
          "**FA = fibroadenoma** — အသားတုံးမို့ **အထဲမှာ အမှုန်တွေ ရှိ (hypoechoic ဒါပေမယ့် အမည်းသက်သက် မဟုတ်)**",
          "ဒါက US ရဲ့ အဓိက အလုပ် — **cystic လား solid လား** ဖြေပေးတာ (slide 17)"])

s(16,"Simple Cyst နဲ့ Fibroadenoma (ထပ်ပြထားတာ)",
  core="Slide 15 နဲ့ အတူတူ။ **အရည် = အမည်း · အသား = အမှုန်ပါ** ဆိုတာ ပြန်မှတ်ပါ။")

s(17,"Breast Sonography — US ရဲ့ အလုပ် ၃ ခု", key=True,
  core="🔴 **US ရဲ့ အဓိက အလုပ်က ရောဂါရှာတာ မဟုတ်ဘူး — mammogram မှာ တွေ့ထားတဲ့ အလုံးက အရည်လား အသားလား ဖြေပေးတာ**။ အရည်ဆိုရင် စိတ်ချရ၊ အသားဆိုရင် ဆက်စစ်ရမယ်။",
  points=["**Diagnostic နဲ့ interventional နှစ်မျိုးလုံး** အတွက် သုံးတယ်",
          "**First and foremost** — mammogram မှာ တွေ့တဲ့ **breast mass အားလုံးကို cystic လား solid လား ဆုံးဖြတ်ဖို့**",
          "**Biopsy လုပ်တဲ့အခါ လမ်းညွှန်ဖို့** (imaging guidance)"])

s(18,"Breast Cancer — Ultrasound",
  core="**ကင်ဆာအလုံးက အနားသတ် မရှင်းဘဲ ပတ်ဝန်းကျင်ကို ဆွဲငင်နေတယ်** — မြှားတွေက အလုံးရဲ့ အနားတွေကို အဖက်ဖက်ကနေ ညွှန်ပြထားတာ။ Simple cyst ရဲ့ ချောမွေ့တဲ့ အနားနဲ့ ယှဉ်ကြည့်ပါ (slide 15)။")

s(19,"BI-RADS — အဖြေကို နံပါတ်နဲ့ ပြောတဲ့ စနစ်", key=True,
  core="🔴 **BI-RADS က ဓာတ်မှန်ဖတ်တဲ့သူနဲ့ ကုသတဲ့သူ တစ်ဘာသာတည်း ပြောနိုင်အောင် နံပါတ်ပေးထားတာ။ နံပါတ်တစ်လုံးက ကင်ဆာဖြစ်နိုင်ချေ ဘယ်လောက်လဲ နဲ့ ဘာဆက်လုပ်ရမလဲ နှစ်ခုလုံးကို ပြောတယ်။**",
  points=["**0 — ပုံ မလုံလောက်၊ ထပ်ရိုက်ရမယ်** (assessment မပြီးသေး)",
          "**1 Negative** နဲ့ **2 Benign** — **routine screening ပဲ ဆက်**၊ ကင်ဆာ **essentially 0%**",
          "**3 Probably Benign** — **၆ လ အတွင်း ပြန်ကြည့်**၊ ကင်ဆာ **0% ကျော် ဒါပေမယ့် 2% အောက်**",
          "**4 Suspicious** — **tissue diagnosis (biopsy) လိုပြီ**။ **4a 2–10% · 4b 10–50% · 4c 50–95%**",
          "**5 Highly suggestive of malignancy** — **≥95%**၊ tissue diagnosis",
          "**6 Known biopsy-proven** — biopsy နဲ့ အတည်ပြုပြီးသား၊ သင့်တော်ရင် surgical excision"])

s(20,"Breast MRI — ဘယ်အခါ သုံးလဲ", key=True,
  core="🔴 **MRI က screening tool မဟုတ်ဘူး — ပြဿနာ ရှိပြီးမှ သုံးတဲ့ ကိရိယာ**။ စာရင်းအားလုံးက အခြေအနေ ၂ မျိုးထဲမှာ ကျတယ် — **အလုံး ဘယ်မှာလဲ ရှာဖို့** နဲ့ **ဘယ်လောက် ပျံ့နေပြီလဲ တိုင်းဖို့**။",
  points=["**Occult breast carcinoma ရှာဖို့** — **malignant axillary nodes** တွေ့ပြီး မူလအလုံး ဘယ်မှာလဲ မသိတဲ့အခါ",
          "**Extent of disease** — အခုမှ ရောဂါရှာတွေ့ထားတဲ့ လူနာမှာ ဘယ်လောက် ကျယ်နေပြီလဲ",
          "**Chest wall involvement** ရှိမရှိ — ဒါက **ခွဲလို့ရ/မရ (operability)** ကို ဆုံးဖြတ်တယ်",
          "**Preoperative chemotherapy ကို တုံ့ပြန်မှု** စောင့်ကြည့်ဖို့",
          "**Asymptomatic, high-risk women** — **gene-positive** · ကိုယ်တိုင် breast cancer ဖြစ်ဖူး · **first-degree relative အများကြီး** breast cancer ရှိ",
          "**Post operative scar vs recurrent tumour (CEMR)** — အမာရွတ်လား ပြန်ဖြစ်တာလား ခွဲဖို့"])

s(21,"Breast MRI — ပုံ (a) မှ (d)",
  core="နို့နှစ်ဖက်လုံးကို တစ်ပြိုင်တည်း **ပက်လက်မဟုတ်ဘဲ မှောက်ပြီး** ရိုက်ထားတယ်။ **Fat suppression** နည်းနဲ့ အဆီကို မှောင်ပစ်လိုက်တော့ ဆေးရည်စွဲတဲ့ အလုံးက ပိုပေါ်လာတယ်။",
  points=["ပုံ (a)–(d) — technique အလိုက် တစ်ပုံနဲ့တစ်ပုံ အလင်းအမှောင် ပြောင်းသွားတာ မြင်ရ"])

# ---------- OBSTETRICS & GYNAECOLOGY ----------
s(22,"Obstetric and Gynecologic Imaging — နည်းလမ်း ၄ မျိုး", key=True,
  core="🔴 **ကိုယ်ဝန်နဲ့ ပတ်သက်ရင် ရောင်ခြည်ကို ရှောင်ရတယ် — ဒါကြောင့် US က ပထမဆုံးဖြစ်ပြီး အဓိကလည်း ဖြစ်တာ**။ CT က ရောင်ခြည်ပါလို့ နောက်ဆုံးမှ။",
  points=["**Utrasound · CT · MRI · Hysterosalpingography**"])

s(23,"Normal Pregnancy — ဘယ်အချိန်မှာ ဘာကြည့်လဲ", key=True,
  core="🔴 **Scan တစ်ခုချင်းမှာ ဖြေရမယ့် မေးခွန်း မတူဘူး —** အစောပိုင်းက **သားအိမ်ထဲမှာလား**၊ အလယ်မှာ **ချွတ်ယွင်းချက် ရှိလား**၊ နောက်ပိုင်းမှာ **ဘယ်လိုမွေးမလဲ**။",
  points=["**အစောဆုံး scan** — gestational sac ကို သားအိမ်ထဲမှာ မြင်ရမလား။ **မမြင်ရရင် ectopic ကို စဉ်းစားရမယ်** (slide 29)",
          "**Detail / anomaly scan — 20–22 ပတ်**။ ဒီအချိန်မှာ ကလေးရဲ့ ဖွဲ့စည်းပုံ ချွတ်ယွင်းချက်တွေ ကြည့်တယ်",
          "**8–20 ပတ်** — **CRL · head circumference · abdominal circumference · femur** တိုင်းပြီး **EDD** တွက်တယ်",
          "**3rd trimester** — **mode of delivery** ဆုံးဖြတ်ဖို့ (breech ဖြစ်နေလား · placenta က ဘယ်မှာလဲ)",
          "**Nuchal thickness (16 ပတ်ခန့်)** — Down syndrome အန္တရာယ် ခန့်မှန်းဖို့"])

s(24,"Congenital Abnormalities — Omphalocele",
  core="**ဗိုက်ထဲက အူတွေ ချက်နားကနေ အပြင်ထွက်နေတာ၊ ဒါပေမယ့် အမြှေးတစ်ခုနဲ့ အုပ်ထားတယ်**။ ဘေးက မွေးပြီးလူနာဓာတ်ပုံမှာ အဲဒီ အိတ်ကို မြင်ရတယ်။",
  points=["US ပုံမှာ ဗိုက်ရဲ့ အပြင်ဘက်မှာ အလုံးတစ်ခု၊ **Abd.** လို့ အညွှန်းတပ်ထား"])

s(25,"Gastroschisis",
  core="🔴 **Omphalocele နဲ့ ခွဲရမှာက အမြှေးပါ — gastroschisis မှာ အမြှေး မရှိဘူး၊ အူတွေ အရည်ထဲ တိုက်ရိုက် ပေါ်နေတယ်**။ ဒါကြောင့် ဒီပုံမှာ အူချောင်းတွေ လွတ်လွတ်လပ်လပ် မျောနေတာ မြင်ရတာ။",
  points=["ဘယ်ဘက် — **colour Doppler US**၊ ညာဘက် — မွေးပြီး လက်တွေ့ဓာတ်ပုံ"])

s(26,"3D/4D Ultrasound",
  core="**မျက်နှာနဲ့ အပြင်ပိုင်း ပုံသဏ္ဌာန်ကို ကြည့်ဖို့** သုံးတယ် — ဥပမာ **cleft lip / palate**။ ရိုးရိုး 2D မှာ မျက်နှာအနေအထား ခန့်မှန်းရခက်တယ်။")

s(27,"Fetal MRI — Diaphragmatic Hernia, Hydronephrosis",
  core="**US နဲ့ မရှင်းလင်းတဲ့အခါ fetal MRI နဲ့ ဆက်ကြည့်တယ်** — soft tissue ကို ပိုမြင်ရလို့။ ဒီပုံမှာ ချွတ်ယွင်းချက် ၂ မျိုးကို တစ်ပြိုင်တည်း ညွှန်ပြထားတယ်။",
  points=["ဘယ်ဘက်ပုံ — **B (bladder) · L · K K (ကျောက်ကပ်နှစ်ဖက်) · S**၊ arrowhead နဲ့ မြှားနဲ့ ညွှန်ထား",
          "ညာဘက်ပုံ — **hydrocephalus** နဲ့ **hydronephrosis** ကို နာမည်တပ်ထား"])

s(28,"Abnormal Pregnancy — Incomplete Abortion",
  core="**သားအိမ်ထဲမှာ ကျန်နေတဲ့ အရာ ရှိသေးတယ်** ဆိုတာကို ပြတာ — ဒါကြောင့် 'incomplete'။ US က **အကုန်ထွက်ပြီးပြီလား ကျန်သေးလား** ဖြေပေးတဲ့ စစ်ဆေးမှု ဖြစ်တယ်။",
  points=["ပုံ (A) နဲ့ (B) နှစ်ခုလုံးမှာ သားအိမ်အခေါင်းထဲက **ကျန်နေတဲ့ အရာကို ဝိုင်းပြထား**"])

s(29,"Ectopic Pregnancy (TVS)", key=True,
  core="🔴 **ဒီ slide ရဲ့ အသက်က စာတန်း ၂ ကြောင်းပါ — gestational sac က သားအိမ်ရဲ့ အပြင်ဘက်မှာ ရှိနေတယ်**။ ကိုယ်ဝန်ရှိပြီး sac ကို သားအိမ်ထဲ မတွေ့ရင် ectopic ကို ရှာရမယ်။",
  points=["ပုံမှာ **uterus** ကို မြှားနဲ့ ညွှန်ထားပြီး **gestational sac outside the uterus** ကို သီးသန့် ညွှန်ထား",
          "**A-B-P** — **A**menorrhoea (ရာသီပျက်) · **B**leeding · **P**ain။ ဒီ ၃ ခု တွဲလာရင် ectopic ကို စဉ်းစား",
          "ပေါက်ကွဲသွားရင် **hemoperitoneum** (ဗိုက်ထဲ သွေးစု) ဖြစ်ပြီး လူနာက **မူးမေ့၊ သွေးပေါင်ကျ**"])

s(30,"Placenta Abnormalities", key=True,
  core="Placenta ရဲ့ ပြဿနာ ၂ မျိုးကို ပြထားတယ် — **နေရာမှားတာ** နဲ့ **အလွန်နက်ရှိုင်းစွာ စွဲကပ်နေတာ**။ နှစ်မျိုးလုံး **သွေးထွက်လွန်ခြင်း (PPH)** ကို ဖြစ်စေတယ်။",
  points=["**Placenta praevia** — placenta က **cervix ကို ဖုံးနေတယ်** → မွေးလမ်းကြောင်း ပိတ်နေလို့ သာမန်မွေးလို့ မရ",
          "**Placenta accreta စသည်** — placenta က **endometrium ကျော်ပြီး myometrium ထဲ ဝင်စွဲနေ** → မွေးပြီး မကွာဘဲ **PPH** ဖြစ်",
          "ဘယ်ဘက်ပုံမှာ **snow-storm appearance** နဲ့ **hydatidiform cyst** ကို ဝိုင်းပြထား — molar pregnancy ရဲ့ ပုံစံ",
          "ညာဘက်ပုံ — **P (placenta) · B (bladder) · U** အညွှန်းများ"])

s(31,"Gynaecology — Normal Uterus",
  core="ပုံကြမ်းနဲ့ US ပုံ ဘေးချင်းယှဉ်ထား — **anatomy ကို အရင်မှတ်၊ ပြီးမှ ရောဂါကို ခွဲ**။ ဒီ slide က **endometrium ရဲ့ အထူ** ကို မြှားနဲ့ သီးသန့် ညွှန်ထားတယ်။",
  points=["🔴 **ရာသီပြတ်ပြီးနောက် endometrium ထူနေတာက ပုံမှန် မဟုတ်ဘူး** — ကင်ဆာ သံသယနဲ့ **biopsy** လိုတယ်"])

s(32,"Myoma Uterus (Calcified Fibroid)",
  core="**Fibroid က ကြာလာရင် ထုံးတက်တယ် — ထုံးတက်တော့ plain X-ray မှာတောင် မြင်ရတယ်**။ ဒါကြောင့် ဒီ slide မှာ (A) X-ray နဲ့ (B) US ကို ယှဉ်ပြထားတာ။",
  points=["(A) pelvic X-ray — ဝိုင်းပြထားတဲ့ **အဖြူတုံး** · (B) US — အလုံးကို မြှား ၂ ခုနဲ့ ညွှန်ထား"])

s(33,"Transvaginal Ultrasound (TVS) — ဘာတွေ ကြည့်လို့ရလဲ", key=True,
  core="🔴 **TVS က probe ကို အင်္ဂါနဲ့ အနီးဆုံး ထားလိုက်တာ — ဒါကြောင့် ဗိုက်ပေါ်ကနေ (TAS) မမြင်ရတဲ့ အသေးလေးတွေ ပေါ်လာတယ်**။ Slide ရဲ့ ခေါင်းစဉ်က သူ ကြည့်လို့ရတဲ့ အရာ ၄ ခုကို စာရင်းပြထားတာ။",
  points=["**fibroids · polyp · endometrium · cervix**",
          "ပုံ (c) မှာ **endometrial polyp** ကို ဝိုင်းပြပြီး colour Doppler နဲ့ **ဝင်လာတဲ့ သွေးကြော** ကို ပြထား"])

s(34,"Ovarian Pathology — TVS", key=True,
  core="သားဥအိမ်ရဲ့ ရောဂါ အမျိုးမျိုးကို ပုံ ၄ ကွက်နဲ့ ယှဉ်ပြထားတယ် — **အထဲမှာ ဘာရှိလဲ ဆိုတာနဲ့ ခွဲတာ**။",
  points=["**Chocolate cyst (endometriotic cyst)** — အထဲမှာ **သွေးဟောင်းမို့ အမှုန်တွေ တစ်ပြေးညီ ပါနေ**",
          "**PCOS** — သားဥအိမ်ရဲ့ **အနားပတ်လည်မှာ အိမ်ကလေးတွေ စီနေတာ** (ဝိုင်းပြထား)",
          "အခြားပုံများမှာ အရည်အိတ်ရိုးရိုးနဲ့ colour Doppler ပြထား"])

s(35,"Endometrioma နဲ့ Ovarian Cyst",
  core="🔴 **ခွဲတဲ့အချက်က အထဲက အရည်ပါ — endometrioma မှာ သွေးဟောင်းမို့ အမှုန်တွေ ပါပြီး၊ ရိုးရိုး cyst မှာ အရည်ကြည်မို့ လုံးဝ အမည်း**။",
  points=["ဘယ်ဘက် — **M** လို့ အညွှန်းတပ်ထားတဲ့ endometrioma၊ မြှား ၂ ခုနဲ့ အနားကို ညွှန်ထား",
          "ညာဘက် — **B** ဘေးက ovarian cyst၊ **အနားပါးပါး ချောမွေ့** (မြှားနဲ့ ညွှန်ထား)"])

s(36,"Dermoid Cyst",
  core="🔴 **Dermoid ထဲမှာ အဆီ · ဆံပင် · သွား ပါတယ် — ဒါကြောင့် US မှာ ရောထွေးပြီး CT မှာ အဆီရဲ့ အမည်းရောင် တွေ့ရတာ**။ ဒီလို ရောထွေးတဲ့ အသွင်က သူ့ရဲ့ လက္ခဏာပါ။",
  points=["US ပုံ ၂ ပုံ — **Fat** လို့ အညွှန်းတပ်ထား၊ မြှားနဲ့ ညွှန်ထား",
          "အောက်က **CT** ပုံ — အလုံးကြီးကို မြှား ၂ ခုနဲ့ နှစ်ဖက်ကနေ ညွှန်ထား"])

s(37,"SIS — Saline Hysterosonogram", key=True,
  core="🔴 **သားအိမ်နံရံနှစ်ခုက ကပ်နေတော့ အထဲက polyp လေးတွေ မမြင်ရဘူး။ ဆားရည်ထည့်ပြီး ဖောင်းလိုက်တော့ နံရံခွာသွားပြီး အထဲက အရာ ပေါ်လာတယ်** — ဒါက SIS ရဲ့ သဘောတရားတစ်ခုလုံး။",
  points=["Slide အဓိပ္ပာယ် — သားအိမ်ထဲ **saline ထိုးသွင်းပြီးမှ ultrasound** ရိုက်တာ",
          "ရှာတာ — **polyps · fibroids** နဲ့ အခြား endometrial cavity ရဲ့ ချွတ်ယွင်းချက်များ",
          "**HSG က X-ray နဲ့ လုပ်တာ · SIS က ultrasound နဲ့ လုပ်တာ** — ဒါ ခွဲခြားချက်"])

s(38,"MRI (Fibroids)",
  core="**MRI က fibroid ဘယ်မှာ ရှိလဲ၊ ဘယ်လောက် နက်လဲ ကို အတိအကျ ပြတယ်** — ဒါကြောင့် **ခွဲစိတ်ဖို့ ကြိုပြင်တဲ့အခါ (အထူးသဖြင့် laparoscopic surgery)** မှာ အသုံးဝင်တာ။")

s(39,"MRI — Locoregional Staging of Ca Cervix", key=True,
  core="🔴 **MRI က ဖြေပေးတဲ့ မေးခွန်းက တစ်ခုတည်း — အကျိတ်က cervix အပြင်ကို ကျော်ထွက်သွားပြီလား။ မကျော်သေးရင် ခွဲလို့ရ (operable)၊ ကျော်သွားပြီဆိုရင် ခွဲလို့မရတော့ဘဲ ရောင်ခြည်ကုထုံး ဘက် သွားရတယ်။**",
  points=["Axial နဲ့ sagittal ပုံ ၂ ပုံ — **T** လို့ အညွှန်းတပ်ထားတာက tumour",
          "**Cervical stroma ရဲ့ အနားသတ် မပြတ်သေးရင် (intact) → operable · ပြတ်နေရင် (not intact) → inoperable**",
          "Ca cervix ရဲ့ လက္ခဏာက **non-specific** ဖြစ်လို့ **late stage ကျမှ ရောက်လာတတ်တယ်**"])

s(40,"Endometrial Cancer (MRI)",
  core="**ရာသီပြတ်ပြီးနောက် endometrium ထူလာတာက ဒီရောဂါရဲ့ အစပါ** (slide 31 နဲ့ တွဲဖတ်)။ MRI က **သားအိမ်နံရံ (myometrium) ထဲ ဘယ်လောက် နက်ဝင်သွားပြီလဲ** တိုင်းပေးတယ် — အဲဒါက stage ကို ဆုံးဖြတ်တယ်။",
  points=["ပုံ ၃ ပုံ — sagittal နဲ့ axial၊ **mass** ကို မြှားနဲ့ ညွှန်ထား၊ **B (bladder)** အညွှန်း"])

s(41,"CT — Mucinous Cystadenoma", key=True,
  core="**နာမည်ကိုက ပုံစံကို ပြောပြထားတယ် — 'mucinous' = အတွင်းမှာ ဂျယ်လီလို အရည်၊ 'cyst' = အရည်အိတ်၊ 'adenoma' = အနာမဲ့**။",
  points=["Slide စာသား ၄ ချက် — **gelatin-like contents** · **large** · **cystic, thin-walled** · **usually multilocular** (အခန်းကလေးများနဲ့)",
          "ဘေးမှာ ခွဲစိတ်ပြီး လက်တွေ့ နမူနာဓာတ်ပုံနဲ့ CT ပုံ တွဲပြထား"])

s(42,"Staging of Gynaecological Tumors",
  core="CT တစ်ပုံ — **ဒီနေရာမှာ CT ရဲ့ အလုပ်က အနီးအနားကို ကြည့်တာ မဟုတ်ဘဲ ဝေးဝေးကို ပျံ့သွားပြီလား (distant metastasis) ကြည့်တာ** (slide 50 မှာ တိုက်ရိုက် ရေးထားတယ်)။")

s(43,"MOT (USG, CT)",
  core="🔴 **အရေးကြီးတဲ့ အချက်က 'cyst + solid' ရောနေတာပါ** — အရည်သက်သက် မဟုတ်ဘဲ အသားပိုင်း ပါလာရင် **ကင်ဆာဖြစ်နိုင်ချေ တက်လာတယ်**။",
  points=["ဘယ်ဘက် **USG** — ညာဘက် သားဥအိမ် လို့ တံဆိပ်ပါ၊ မြှား ၂ ခုနဲ့ **\\*** အမှတ်အသား",
          "ညာဘက် **CT** — အလုံးကြီးက ဗိုက်ထဲ ကျယ်ကျယ်ပြန့်ပြန့် နေရာယူထား"])

s(44,"Dysgerminoma",
  core="CT ပုံနဲ့ ခွဲစိတ်ခန်းဓာတ်ပုံ ဘေးချင်းယှဉ် — **ဓာတ်မှန်မှာ မြင်ရတဲ့ အလုံးက လက်တွေ့မှာ ဘယ်လောက် ကြီးလဲ ဆိုတာ ပြတာ**။")

s(45,"Hysterosalpingogram (HSG) — Normal နဲ့ Abnormal", key=True,
  core="🔴 **HSG က X-ray နဲ့ လုပ်တယ် (slide 37 ရဲ့ SIS က ultrasound)။ သားအိမ်ကနေ ဆေးရည်ထည့်ပြီး တံခွန်ပြွန်ကနေ ဗိုက်ထဲ စီးထွက်လာလား ကြည့်တာ — ဒါက မျိုးမအောင်တဲ့ လူနာမှာ ပြွန်ပိတ်နေလား ဖြေပေးတဲ့ စစ်ဆေးမှု။**",
  points=["**Normal** — ဆေးရည်က ပြွန်ကနေ လွတ်လွတ်လပ်လပ် ထွက်လာ (spill)",
          "**Abnormal** — ထွက်မလာဘူး ဒါမှမဟုတ် ပုံသဏ္ဌာန် ပြောင်းနေ"])

s(46,"HSG — Filling Defect နဲ့ Septum",
  core="HSG ပုံ ၂ ပုံ — **ဖြူနေတဲ့ သားအိမ်အခေါင်းထဲမှာ အမည်းကွက် ရှိရင် တစ်ခုခု နေရာယူထားတာ**။ ညာဘက်ပုံမှာ **septum** (အလယ်ကန့်) ကို ညွှန်ပြထားတယ်။",
  points=["**HSG က bicornuate နဲ့ septate ကို ခွဲရာမှာ ပိုကောင်းတယ်** လို့ မှတ်ချက်ရေးထား"])

s(47,"Uterine Abnormalities — မွေးရာပါ ပုံစံများ", key=True,
  core="**သားအိမ်က မူလက ပြွန်နှစ်ခုကနေ ပေါင်းစပ်ဖြစ်လာတာ — ပေါင်းစပ်မှု မပြည့်စုံရင် ပုံစံ အမျိုးမျိုး ဖြစ်သွားတယ်**။ ဒါကြောင့် **ကိုယ်ဝန်ပျက်ကျတာ ထပ်ခါထပ်ခါ ဖြစ်ရင် ဒါကို ရှာရတယ်**။",
  points=["**Uterus didelphys** — သားအိမ် **နှစ်ခု အပြည့်အဝ** ခွဲနေတာ",
          "**Bicornuate** — အပေါ်ပိုင်း **ဦးချို ၂ ချောင်းလို** ခွဲနေတာ",
          "HSG ပုံမှာ အခေါင်း ၂ ခုကို မြှားနဲ့ ညွှန်ပြထား"])

s(48,"O&G — Summary and Key Points", key=True,
  core="ဒီ slide က obstetric နဲ့ gynaecologic အပိုင်း တစ်ခုလုံးရဲ့ **အနှစ်ချုပ်**။ **အဓိကက sonography ပဲ** ဆိုတာ ထပ်ပြောထားတယ်။",
  points=["**Female reproductive tract ကို အဓိကအားဖြင့် sonography နဲ့ စစ်တယ်**",
          "**Obstetric** — normal pregnancy · **placenta previa · abruptio placentae · ectopic pregnancy · H-mole · fetal anomalies**",
          "**Gynecologic** — congenital anomalies · physiologic problems (**ovarian cystic disease · endometriosis**) · **pelvic inflammatory disease** · tumours"])

s(49,"ဘယ် Modality က ဘယ်အလုပ်လုပ်လဲ — O&G", key=True,
  core="🔴 **ဒီ slide ၃ ကြောင်းက အလုပ်ခွဲဝေမှု တစ်ခုလုံးပါ —**",
  points=["**Multimodality သုံးပေမယ့် sonography က primary tool ဖြစ်နေဆဲ**",
          "**MRI = loco-regional staging** — အနီးအနားကို ဘယ်လောက် ကျော်သွားပြီလဲ၊ **operability** ကို ဆုံးဖြတ်ဖို့",
          "**CT = overall staging** — **distant metastasis** ရှိမရှိ ကြည့်ဖို့",
          "မှတ်နည်း — **MRI က အနီး၊ CT က အဝေး**"])

s(50,"Gynaecological Emergencies — Acute Abdomen ရဲ့ Differential",
  core="🔴 **ဗိုက်နာလာတဲ့ အမျိုးသမီးမှာ gynae ပြဿနာလို့ မထင်လိုက်နဲ့ — ဒီစာရင်းထဲက တစ်ခုခုလည်း ဖြစ်နိုင်တယ်**။ ဒါကြောင့် ဆရာက gynae emergency အပိုင်းမှာ ဒီစာရင်းကို ထည့်ထားတာ။",
  points=["**Appendicitis · Inflammatory bowel disease · Omental torsion · Urolithiasis · Intussusception · Mesenteric adenitis · Infected urachus · Meckels diverticulum**",
          "**Urolithiasis နဲ့ ureteric colic** — နောက် အပိုင်းတစ်ခုလုံး (slide 51 ကနေ) က ဒါကို ပြောတော့မယ်"])

# ---------- URORADIOLOGY ----------
s(51,"Renal Colic and Trauma — ပိတ်နိုင်တဲ့ နေရာတွေ", key=True,
  core="🔴 **Colic နာတာက ပြွန်တစ်ခု ပိတ်နေလို့ ဖြစ်တာ — ပိတ်တဲ့နေရာက ဆီးလမ်းကြောင်းရဲ့ ဘယ်နေရာမဆို ဖြစ်နိုင်တယ်။ ဒီပုံက အပေါ်ကနေ အောက်အထိ ပိတ်နိုင်တဲ့ နေရာတိုင်းကို စာရင်းချထားတာ။**",
  points=["**Pelvi-ureteric junction obstruction** (အပေါ်ဆုံး)",
          "**Calculus · tumour · blood clot · sloughed papilla** — ureter ထဲမှာ ပိတ်စေတဲ့ အရာများ",
          "**Stricture · tumour · tuberculosis**",
          "**Extrinsic invasion** — cervical · rectal · sigmoid carcinoma က အပြင်ကနေ ဖိတာ",
          "**Bladder tumour**",
          "**Prostatic enlargement · urethral valves · urethral stricture** (အောက်ဆုံး)",
          "လက္ခဏာ — **dysuria · urgency · loin pain / colic**။ **နာတာက ပေါင်ခြံဘက် ကူးသွားတတ်တယ်**"])

s(52,"Renal Colic and Trauma (ထပ်ပြထားတာ)",
  core="Slide 51 နဲ့ အတူတူ။ တစ်ခုထပ်ဖြည့် — ပိတ်နေတာ ကြာရင် **hydronephrosis** ဖြစ်လာတယ်၊ အဲဒါက US မှာ အရင်ဆုံး မြင်ရမယ့် အရာ။")

s(53,"Imaging Techniques — ဆီးလမ်းကြောင်းအတွက် ၇ မျိုး", key=True,
  core="ဒီစာရင်းက **ဒီ deck ရဲ့ ကျန်တဲ့အပိုင်း တစ်ခုလုံးရဲ့ အညွှန်း** — တစ်ခုချင်းစီကို နောက်မှာ ဥပမာနဲ့ ပြသွားမယ်။",
  points=["**Plain films (KUB)** (slide 54) · **Ultrasound** (slide 63) · **Computed Tomography** (slide 92)",
          "**Fluoroscopy** — **IVU · MCUG · Ascending · Descending** (slide 75)",
          "**Angiography** (slide 121) · **Magnetic Resonance Imaging** (slide 130) · **Nuclear medicine (renogram)** (slide 137)",
          "**Abdominal X-ray နဲ့ KUB ဘာကွာလဲ** — KUB က **diaphragm ကနေ pubis အထိ** ယူတယ် (ဆီးလမ်းကြောင်းတစ်ခုလုံး ပါအောင်)"])

s(54,"Plain Films (KUB) — ဘာကောင်းပြီး ဘာမကောင်းလဲ", key=True,
  core="🔴 **KUB ရဲ့ အားသာချက်က ကျောက်နဲ့ stent ကို မြင်ရတာ — အားနည်းချက်က အသားတုံးကို မမြင်ရတာ**။ ပြီးတော့ **bowel preparation မလုပ်ရင် အူထဲက အညစ်အကြေးက ကျောက်လို ပေါ်နေတတ်တယ်**။",
  points=["**Usual first line imaging** · **Inexpensive, readily available**",
          "**Good for stone & stent detection**",
          "🔴 **Poor sensitivity for soft tissue masses** — အလုံးရှာဖို့ မသုံးနဲ့",
          "**Ionising radiation** · **Bowel preparation is essential**"])

s(55,"KUB X-ray — Normal နဲ့ J-Stent & Stone", key=True,
  core="**ပုံမှန်ဖလင်ကို အရင်မှတ်ထားမှ မပုံမှန်တာကို ခွဲလို့ရမယ်** — ဒါကြောင့် ဘေးချင်းယှဉ်ပြထားတာ။ ညာဘက်မှာ **အကွေးကလေးနဲ့ ပြွန် (J-stent)** နဲ့ **ကျောက်** ကို မြင်ရတယ်။",
  points=["Slide ရဲ့ ရည်ရွယ်ချက် ၂ ခု — **ကျောက်ရှာဖို့** နဲ့ **stent ရှိမရှိ စစ်ဖို့**",
          "အရိုးနဲ့ ကျောက်က **ဖြူ**၊ လေက **မည်း**"])

s(56,"KUB X-ray (ထပ်ပြထားတာ)",
  core="Slide 55 နဲ့ အတူတူ။ **J-stent ထည့်ထားတာက ပိတ်နေတဲ့ ureter ကို ဖွင့်ပေးထားတာ** — ဆီးက stent ထဲကနေ စီးဆင်းလို့ hydronephrosis သက်သာသွားတယ်။")

s(57,"Stag-horn Stone",
  core="🔴 **နာမည်ကိုက ပုံစံပါ — သမင်ချိုလို အကိုင်းအခက်နဲ့ ကျောက်။ ဘာလို့လဲဆိုတော့ ကျောက်က pelvi-calyceal system ရဲ့ ပုံသဏ္ဌာန်အတိုင်း ကြီးထွားသွားလို့**။ ဒါကြောင့် ဘေးမှာ သမင်ပုံ ထည့်ပြထားတာ။")

s(58,"Ureteric Stone — KUB နဲ့ CT", key=True,
  core="**Ureter ကို ၃ ပိုင်း ခွဲပြီး ရှာတယ်** — အဲဒီအတိုင်း လိုက်ရှာရင် ကျောက်ကို လွတ်သွားခဲတယ်။ ဘေးက CT က KUB မှာ မသေချာတာကို အတည်ပြုပေးတယ်။",
  points=["**Proximal ureter · Middle ureter · Distal ureter** — ဒီ ၃ ပိုင်းကို မျဉ်းနဲ့ ခွဲပြထား",
          "KUB ရိုက်ရင် **diaphragm ကနေ pubis အထိ** ပါရမယ်"])

s(59,"Nephrocalcinosis (Renal Parenchymal Calcifications)", key=True,
  core="🔴 **ခွဲရမှာက ထုံးက ဘယ်မှာ ရှိလဲ — ကျောက် (calculus) က အခေါင်းထဲမှာ၊ nephrocalcinosis က ကျောက်ကပ်အသားထဲမှာ**။ ဒါကြောင့် ဒီပုံမှာ ထုံးက ကျောက်ကပ်ပုံသဏ္ဌာန်အတိုင်း ပြန့်နေတာ။",
  points=["ပုံ ၂ ပုံ — **renal parenchyma** ကို မြှားနဲ့ ညွှန်ထားပြီး **cortex** ဒေသကို သီးသန့် ညွှန်ထား"])

s(60,"Bladder / Vesicle Stone",
  core="ဆီးအိမ်ထဲမှာ ကျောက်။ 🔴 **Pelvis X-ray မှာ အဖြူတွေ့တိုင်း ကျောက် မဟုတ်ဘူး — ဒီနေရာမှာ တခြားဘာတွေ ဖြစ်နိုင်လဲ ဆိုတာ သတိရပါ။**",
  points=["Slide ရဲ့ မှတ်ချက်အရ ခွဲစဉ်းစားရမယ့် အရာများ — **pelvic cavity ထဲက calcification (ဥပမာ uterine fibroid)** နဲ့ **prostatic calcification** (slide 61)",
          "ကျောက်က **pubic bone အပေါ်နားမှာ၊ မြေဆွဲအားအတိုင်း အောက်ဆုံးမှာ** ရှိတတ်တယ်"])

s(61,"Prostatic Calcification",
  core="Pelvis X-ray မှာ **symphysis pubis ရဲ့ အပေါ်နားက အဖြူစုကလေးများ** — slide 60 ရဲ့ bladder stone နဲ့ မမှားစေဖို့ ဘေးချင်း ထားပြထားတာ။",
  points=["ပုံအောက်စာတန်း — **X-ray pelvis showing prostatic calcifications**"])

s(62,"Imaging Techniques (ထပ်ပြထားတာ)",
  core="Slide 53 ရဲ့ စာရင်း အတူတူ။ ဆရာက အပိုင်းတစ်ခု ပြီးတိုင်း ဒီစာရင်းကို ပြန်ပြပြီး **ဘယ်နေရာရောက်နေပြီလဲ** ပြန်ပြောတာ။")

s(63,"Ultrasound — စက်နဲ့ Transducer မျိုးစုံ",
  core="🔴 **Probe တစ်ခုချင်းက အသံလှိုင်းနှုန်း မတူဘူး — နှုန်းမြင့်လေ ပုံကြည်လေ ဒါပေမယ့် အနက်ပိုင်းကို မရောက်လေ**။ ဒါကြောင့် နက်တဲ့ကျောက်ကပ်ကို တစ်မျိုး၊ အပေါ်ယံကို တစ်မျိုး သုံးရတာ။",
  points=["**Convex array** (နက်တဲ့ဗိုက်) · **Linear array** (အပေါ်ယံ) · **Intra-cavity / TRUS** (အထဲကနေ) · **Phased array** (cardiac) · **4D volume probe**"])

s(64,"Ultrasound — အားသာချက်နဲ့ အားနည်းချက်", key=True,
  core="🔴 **US ရဲ့ အကြီးဆုံး အားသာချက် — ရောင်ခြည်မရှိ။ အကြီးဆုံး အားနည်းချက် — လုပ်တဲ့သူပေါ် မူတည်တာ နဲ့ ဝနေရင်/အူထဲလေများရင် မမြင်ရတာ။**",
  points=["**Non-ionising · non-invasive · well tolerated · inexpensive · dynamic** (ရွေ့နေတာကို တိုက်ရိုက်ကြည့်လို့ရ)",
          "🔴 **Operator dependent** · **obesity · bowel gas · wound** ရှိရင် ကန့်သတ်ချက် ဖြစ်",
          "**Excellent for hydronephrosis** — ဒါက US ရဲ့ အကောင်းဆုံး အလုပ်",
          "ရှာလို့ရတာ — **hydronephrosis · stone · cyst · abscess · tumor**",
          "**Vascular assessment** — stenosis/occlusion (**RAS**, transplant)",
          "**US-guided biopsy & FNA · drainage · PCNT** — ကုသမှုမှာပါ လမ်းညွှန်ပေးတယ်"])

s(65,"Renal Stone နဲ့ VUJ Stone — US",
  core="**US မှာ ကျောက်က ဖြူပြီး နောက်မှာ အရိပ်ချတယ်**။ ဒီ slide က ကျောက်ရဲ့ နေရာ ၂ ခုကို ယှဉ်ပြထားတယ် — ကျောက်ကပ်ထဲမှာ နဲ့ ureter က ဆီးအိမ်ထဲ ဝင်တဲ့နေရာ (VUJ) မှာ။",
  points=["ဘယ်ဘက် — **Renal Stone** လို့ တံဆိပ်ပါ၊ ဘေးမှာ **mild hydronephrosis** ပါ မှတ်ချက်ရေးထား",
          "ညာဘက် — ညာဘက် အလျားလိုက် (longitudinal) view မှာ VUJ ကျောက်"])

s(66,"Normal Kidney နဲ့ Hydronephrosis — US", key=True,
  core="🔴 **ပုံမှန် ကျောက်ကပ်ကို အလွှာ ၃ ခုနဲ့ မှတ်ပါ — အပြင်က အမြှေး · အလယ်က အသား · အတွင်းက အဆီနဲ့ သွေးကြောစု။ Hydronephrosis ဖြစ်ရင် အဲဒီ အလယ်အခေါင်းက အရည်နဲ့ ဖောင်းလာတယ်။**",
  points=["**Renal capsule — echogenic line** (အဖြူမျဉ်း)",
          "**Renal parenchyma — outer cortex နဲ့ inner medulla pyramid**",
          "**Central sinus complex — high echogenicity** (vessels, fat, fibrous tissue ကြောင့် အဖြူဆုံး)",
          "ညာဘက်မှာ **hydronephrosis** — အဆင့်ခွဲပုံ — **mild (1 cm အောက်) · moderate (renal cortex စ ပါးလာ) · severe**"])

s(67,"Renal Cyst — Simple · Complex · Septation · Polycystic", key=True,
  core="🔴 **Cyst ကို 'ရိုးရိုးလား မရိုးရိုးလား' ဆိုတဲ့ မေးခွန်းနဲ့ ခွဲတယ် — အထဲမှာ ကန့်၊ အမှုန်၊ အသားပိုင်း ပါလာလေလေ စိုးရိမ်စရာ ပိုလေလေ။**",
  points=["**Simple cyst** — အနားပါး၊ အထဲ လုံးဝ အမည်း (ဘယ်ဘက်ပုံ)",
          "**Septated cyst** — အထဲမှာ **ကန့်လန့်ကာ (septa)** ပါလာ",
          "**Polycystic** — အရည်အိတ် အများကြီး ပြည့်နေ",
          "အသက်ကြီးလာရင် simple cyst တွေ့ရတာ **သာမန်ပါ**"])

s(68,"Renal Mass နဲ့ Renal Trauma — US", key=True,
  core="ပုံနှစ်ပုံက မေးခွန်းနှစ်မျိုး — **ဘယ်ဘက်က အလုံး ရှိလား၊ ညာဘက်က သွေးယိုနေလား**။",
  points=["**Renal mass** — **soft tissue mass** နဲ့ အထဲမှာ **calcification** ကို ဝိုင်းပြထား (**RCC** ကို စဉ်းစားစေတဲ့ ပုံစံ)",
          "**Renal trauma** — **laceration** (အက်ကြောင်း) နဲ့ **subcapsular haematoma** (အမြှေးအောက်မှာ သွေးစု) ကို မြှားနဲ့ ညွှန်ထား"])

s(69,"Bladder / Vesicle Stone — US",
  core="**ဆီးအိမ်ပြည့်နေမှ US နဲ့ ကောင်းကောင်းမြင်ရတယ်** — ဆီးက အမည်း၊ ကျောက်က အဖြူ၊ နောက်မှာ အရိပ်။ Slide 60 က X-ray နဲ့ ဒီ US ကို ယှဉ်ဖတ်ပါ။")

s(70,"Bladder Mass နဲ့ Diverticulum — US", key=True,
  core="🔴 **နှစ်ခုလုံး ဆီးအိမ်နံရံမှာ ဖြစ်ပေမယ့် ဆန့်ကျင်ဘက်ပါ — mass က အထဲကို ပို့နေတယ်၊ diverticulum က အပြင်ကို ထွက်နေတယ် (အပေါက်ကလေးတစ်ခုနဲ့ ဆက်နေတယ်)။**",
  points=["ဘယ်ဘက် — **bladder mass**၊ မြှားနဲ့ ညွှန်ထား",
          "ညာဘက် — **Bladder** နဲ့ **Diverticulum** ကို နာမည်တပ်ပြီး **the small opening** (ဆက်နေတဲ့ အပေါက်) ကို သီးသန့် ညွှန်ပြထား"])

s(71,"TAS နဲ့ TRUS — Prostate Enlargement", key=True,
  core="🔴 **TRUS က probe ကို စအိုကနေ ထည့်လိုက်တာ — prostate နဲ့ နံရံတစ်ခုပဲ ခြားတော့ အနီးဆုံးက ကြည့်ရတယ်။ ဒါကြောင့် TAS (ဗိုက်ပေါ်ကနေ) ထက် အများကြီး ပိုကြည်တာ။**",
  points=["ဘယ်ဘက် **TAS** — **Urinary bladder** နဲ့ **Prostate** ကို နာမည်တပ်ထား၊ အရွယ်အစား **4.32 cm × 4.33 cm** တိုင်းထား",
          "ညာဘက် **TRUS** — prostate ကို အနီးကပ် အသေးစိတ် မြင်ရ"])

s(72,"Imaging Techniques (ထပ်ပြထားတာ)",
  core="Slide 53 ရဲ့ စာရင်း ပြန်ပေါ်လာတာ — နောက် အပိုင်းက **Fluoroscopy** အကြောင်း ဖြစ်တယ်။")

s(73,"Fluoroscopy (IVU) — ခန်းထဲမှာ ဘာတွေ ရှိလဲ",
  core="🔴 **Fluoroscopy က တိုက်ရိုက်ဖွင့်ထားတဲ့ X-ray ဖြစ်လို့ ဆရာဝန်ရော လူနာရော ရောင်ခြည်ခံရတယ်။ ဒါကြောင့် ဓာတ်ပုံထဲမှာ ခဲအင်္ကျီ (apron) ဝတ်ထားတာ။**",
  points=["**C-arm** — အကွေးပုံ X-ray tube၊ လူနာပတ်လည် လှည့်လို့ရ",
          "**Apron (ခဲနဲ့လုပ်ထား)** နဲ့ **dosimeter** (ခံရတဲ့ ရောင်ခြည် တိုင်းတဲ့ တံဆိပ်) — ရင်ဘတ်မှာ တပ်ထား",
          "**ဆီးစီးဆင်းမှုကို ရွေ့လျားစွာ ကြည့်ချင်ရင် fluoroscopy က ပိုကောင်းတယ်**"])

s(74,"Fluoroscopy — ဘာကို လုပ်လို့ရလဲ", key=True,
  core="**'Real time' ဆိုတာ ဓာတ်ပုံ မဟုတ်ဘဲ ရုပ်ရှင် — ဒါကြောင့် စီးဆင်းမှု၊ ဆီးသွားမှု၊ ပြန်စီးမှု တွေကို မြင်ရတာ**။ ပြီးတော့ **အပေါက်ရှိတိုင်း ဆေးရည် ထည့်လို့ရတယ်**။",
  points=["**IVU · ascending နဲ့ descending · micturating cysto-urethrogram** — classic ဥပမာများ",
          "**Contrast ကို ဘယ်အပေါက်ကမဆို ထည့်လို့ရ** — **cystogram · fistulogram · PCNT-tube · nephrostogram**"])

s(75,"IVU / IVP (Normal) — အချိန်ဇယား", key=True,
  core="🔴 **IVU က ဆေးရည်ကို သွေးထဲထိုးပြီး ကျောက်ကပ်က စွန့်ထုတ်တာကို အချိန်အလိုက် လိုက်ရိုက်တာ — ဒါကြောင့် အချိန်တစ်ခုချင်းက ဆီးလမ်းကြောင်းရဲ့ တစ်ပိုင်းစီကို ပြတယ်။**",
  points=["**ထိုးမထိုးခင် — control film (KUB)**",
          "**1 မိနစ် — nephrogram** (ကျောက်ကပ်အသား ဖြူလာ၊ ကျောက်ကပ်လုပ်ငန်း ကောင်းမကောင်း ပြ)",
          "**5 မိနစ် — pelvi-calyceal system**",
          "**ureter ကြည့်ဖို့ — prone ဒါမှမဟုတ် lateral view**",
          "**30 မိနစ် — bladder ပြည့်လာ**၊ ပြီးရင် **post-micturition film** (ဆီးသွားပြီးနောက် ကျန်မကျန်)"])

s(76,"Hydronephrosis / Hydroureter — IVU", key=True,
  core="**နာမည်နှစ်ခုက ဖောင်းနေတဲ့ နေရာနဲ့ လိုက်တာ — pelvicalyceal system ဖောင်းရင် hydronephrosis၊ ureter ဖောင်းရင် hydroureter**။ **နှစ်ခုလုံး ဖောင်းနေရင် ပိတ်တာက အောက်ပိုင်းမှာ ရှိတယ်**။",
  points=["ဘယ်ဘက်ပုံမှာ **hydroureter**၊ ညာဘက်မှာ **moderate** နဲ့ **mild** hydronephrosis ကို ယှဉ်ပြထား",
          "ပိတ်စေတဲ့ ကျောက်ကို မြှားနဲ့ ညွှန်ထား"])

s(77,"Hydronephrosis / Hydroureter (ထပ်ပြထားတာ)",
  core="Slide 76 နဲ့ အတူတူ။ **ဖောင်းနေတဲ့ အပေါ်ပိုင်းကနေ လိုက်ဆင်းသွားရင် ပိတ်နေတဲ့နေရာကို တွေ့တယ်** ဆိုတဲ့ အတွေးကို ပြန်မှတ်ပါ။")

s(78,"Congenital Anomalies — Horse Shoe / Cross Fused Kidney", key=True,
  core="🔴 **ကျောက်ကပ်နှစ်ခု တွဲကပ်နေတာ။ ပြဿနာက တွဲနေတာ မဟုတ်ဘဲ — ureter က ကွေးသွားလို့ ဆီးထွက်မကောင်းဘဲ ပိတ်တာ၊ ပြီးတော့ ကျောက်တည်လွယ်တာ။**",
  points=["**Horse shoe kidney** — အောက်ပိုင်း (lower pole) ချင်း တွဲကပ်နေတာ",
          "**Cross fused kidney** — တစ်ဖက်က ကျောက်ကပ်က တစ်ဖက်ကို ကူးပြီး တွဲနေတာ",
          "ဒီလို ချွတ်ယွင်းချက်တွေက **pelvis နားမှာ အများဆုံး** ဖြစ်တယ်"])

s(79,"Duplex Kidney နဲ့ Bladder Diverticulum", key=True,
  core="ပုံနှစ်ပုံက ချွတ်ယွင်းချက် ၂ မျိုး — **အပေါ်က ပြွန်ပိုနေတာ**၊ **အောက်က ဆီးအိမ်နံရံ ဖောင်းထွက်နေတာ**။",
  points=["**Duplex kidney** — ureter **၂ ချောင်း**၊ complete ဒါမှမဟုတ် partial ဖြစ်နိုင်",
          "**Cobra head (ureterocele)** — ureter ရဲ့ အဆုံးက ဆီးအိမ်ထဲ ဖောင်းဝင်နေတာ၊ မြွေခေါင်းပုံ",
          "**Bladder diverticulum** — **urethra ပိတ်နေလို့ ဆီးအိမ်က အားစိုက်ရင်း နံရံက အားနည်းရာကနေ ဖောင်းထွက်လာတာ**။ ထဲမှာ ဆီးကျန်နေတော့ **ကျောက်တည်တာ၊ ကင်ဆာဖြစ်တာ** ဖြစ်နိုင်တယ်"])

s(80,"Filling Defect in Bladder (Bladder Mass)",
  core="🔴 **ဆေးရည်နဲ့ ဖြူနေတဲ့ ဆီးအိမ်ထဲမှာ အမည်းကွက် = တစ်ခုခုက နေရာယူထားတယ်**။ Slide 60 ရဲ့ ကျောက်နဲ့ မတူတာက — **ဒါက soft tissue ဖြစ်လို့ plain film မှာ မပေါ်ဘူး**။")

s(81,"Filling Defect in Bladder (ထပ်ပြထားတာ)",
  core="Slide 80 နဲ့ အတူတူ၊ ဒီတစ်ခါ **အူထဲက အရာ** နဲ့ **bladder ထဲက အလုံး** ကို သီးခြား ညွှန်ပြထားတယ် — နှစ်ခု မမှားစေဖို့။")

s(82,"Nephrostogram",
  core="**ကျောက်ကပ်ထဲ တိုက်ရိုက်ထည့်ထားတဲ့ ပြွန် (nephrostomy tube) ကနေ ဆေးရည်ထည့်ပြီး ရိုက်တာ** — အပေါ်ကနေ ဆင်းကြည့်တဲ့ နည်း။ ပိတ်နေတာ ဘယ်နားလဲ ပြတယ်။")

s(83,"Antegrade Pyelogram",
  core="🔴 **'Antegrade' = ဆီးစီးတဲ့ လမ်းကြောင်းအတိုင်း အပေါ်ကနေ အောက်ကို**။ ကျောက်ကပ်ကို အပ်ဖောက်ပြီး ဆေးရည်ထည့်လိုက်တာ — **IVU မှာ ကျောက်ကပ်က ဆေးရည် မထုတ်နိုင်လောက်အောင် ဆိုးနေရင် ဒီနည်းကို သုံးတယ်**။")

s(84,"Ascending Urethrogram — ယောက်ျား urethra ရဲ့ အပိုင်း ၄ ပိုင်း", key=True,
  core="🔴 **'Ascending' = အောက်ကနေ အပေါ်ကို ဆန့်ကျင်ဘက် တွန်းထည့်တာ**။ ဒီ slide က **anatomy ကို နာမည်တပ်ထားလို့ exam မှာ ပုံပြပြီး မေးတတ်တဲ့ ပုံစံ** ဖြစ်တယ်။",
  points=["**1. Prostatic · 2. Membranous · 3. Bulbous · 4. Penile**",
          "ပုံကြမ်းမှာ **internal sphincter (bladder neck)** နဲ့ **external sphincter (urogenital diaphragm)** ကိုပါ ပြထား",
          "ဓာတ်မှန်ပုံမှာ **B (bladder) · p · m · b** အညွှန်းများ"])

s(85,"Ascending Urethrogram (ထပ်ပြထားတာ)",
  core="Slide 84 နဲ့ အတူတူ။ ထပ်ဖြည့်ထားတာ — **navicular fossa** (penile urethra ရဲ့ အဆုံးပိုင်း ဖောင်းနေတဲ့ နေရာ)။")

s(86,"Urethral Stricture — Short Segment / Long Segment", key=True,
  core="🔴 **Urethra က ကျဉ်းသွားတာ။ ဘယ်လောက် ရှည်ရှည် ကျဉ်းနေလဲ ဆိုတာက ကုသမှုကို ပြောင်းစေတယ် — ဒါကြောင့် short နဲ့ long ခွဲထားတာ။**",
  points=["ပုံနှစ်ပုံမှာ **Stricture** နဲ့ **Normal Urethra** ကို ဘေးချင်းယှဉ် နာမည်တပ်ပြထား",
          "အကြောင်းရင်း — **trauma** နဲ့ **infection**",
          "**Beaded appearance** (အဆက်ဆက် ကျဉ်းလိုက်ကျယ်လိုက်) — STD နဲ့ iatrogenic ကြောင့် ဖြစ်တဲ့ ပုံစံ"])

s(87,"Micturating Cysto-Urethrogram (MCUG)", key=True,
  core="🔴 **ဆီးအိမ်ထဲ ဆေးရည်ဖြည့်ပြီး လူနာကို ဆီးသွားခိုင်းရင်း ရိုက်တာ — ဆီးသွားနေချိန်မှာမှ ပေါ်လာတဲ့ ပြဿနာတွေကို ဖမ်းဖို့**။ ဒါကြောင့် 'micturating' ဖြစ်တာ။",
  points=["**ကလေးတွေမှာ အများဆုံး လုပ်တယ် — အထူးသဖြင့် posterior urethral valve**",
          "ဖမ်းလို့ရတဲ့ အရာ — **vesico-ureteric reflux** (ဆီး ပြန်တက်တာ) နဲ့ **urethra ပိတ်နေတာ**"])

s(88,"Grades of VUR — Grade IV နဲ့ V",
  core="**VUR = ဆီးက ဆီးအိမ်ကနေ ureter ဆီ ပြန်တက်သွားတာ**။ Grade တက်လေ ပြန်တက်တာ ပိုများပြီး ureter နဲ့ ကျောက်ကပ်က ပိုဖောင်းလေ။",
  points=["**Grade IV** နဲ့ **Grade V** ကို ဘေးချင်းယှဉ်ပြထား — V မှာ **ureter က ကွေးကောက်ပြီး calyces တွေ ပြားနေ**"])

s(89,"Cystogram (Bladder Injury)",
  core="**ဆီးအိမ်ထဲ ဆေးရည်ဖြည့်ပြီး ပေါက်နေလား ကြည့်တာ** — ပေါက်နေရင် ဆေးရည်က ဆီးအိမ်အပြင်ကို ယိုထွက်သွားတာ မြင်ရမယ်။")

s(90,"Computed Tomography — စက်ပုံ",
  core="CT ခန်းရဲ့ ပုံနဲ့ ပုံကြမ်း — **multislice CT**။ အလွှာများများ တစ်ပြိုင်တည်း ရိုက်နိုင်လေ မြန်လေ၊ အသေးစိတ် ပိုရလေ။")

s(91,"CT — Advantages နဲ့ Disadvantages", key=True,
  core="🔴 **အားနည်းချက်စာရင်းထဲက အရေးအကြီးဆုံးက နောက်ဆုံးတစ်ခု — ကျောက်ကပ် ဆိုးနေရင် contrast မထိုးရဘူး**။ ဆီးလမ်းကြောင်း လူနာမှာ ဒါက မကြာခဏ ကြုံရတယ်။",
  points=["**Advantages** — **non-invasive · available · quick · excellent anatomic detail · multiplanar** (ဘယ်ထောင့်ကမဆို ပြန်ဖွဲ့လို့ရ)",
          "**Disadvantages** — **ionising radiation · cost · uncooperative patient · contrast reaction · metal implants or prostheses**",
          "🔴 **Impaired renal function — contrast အတွက် contraindication**"])

s(92,"CT — ဘယ်အခါ သုံးလဲ", key=True,
  core="🔴 **CT က ပထမဆုံး မဟုတ်ဘူး — plain film ဒါမှမဟုတ် US မှာ တစ်ခုခု တွေ့ပြီးမှ 'ဒါက ဘာလဲ' ဆက်ဖြေဖို့ သုံးတာ**။",
  points=["**Not first line**",
          "**Plain radiograph / ultrasound မှာ တွေ့ထားတဲ့ abnormality ကို ထပ်ခွဲခြားဖို့**",
          "**Good for stone detection** — **renal colic မှာ ureteric stone ရှာဖို့ မကြာခဏ သုံးတယ်**",
          "**Plain radiograph ထက် ရောင်ခြည် ပိုများတယ်** — **radiation hazard ကို သတိထား**"])

s(93,"Pelvic Kidney နဲ့ Horse-Shoe Kidney — CT",
  core="Slide 78 ရဲ့ ချွတ်ယွင်းချက်တွေကို **CT မှာ ပြန်ကြည့်တာ — ဖြတ်ပိုင်းပုံမှာ နေရာလွဲနေတာ ပိုရှင်းတယ်**။",
  points=["**Pelvic kidney** — ကျောက်ကပ်က **နေရာလွဲပြီး pelvis ထဲမှာ**၊ ကျောက်ကပ်အစားထိုးထားတာနဲ့ မမှားစေနဲ့"])

s(94,"Duplex Kidney နဲ့ Cross-Fused — CT",
  core="Slide 79 ရဲ့ duplex ကို **CT urography** နဲ့ ပြန်ပြထားတာ — ureter နှစ်ချောင်းကို အပြည့်အဝ လိုက်မြင်ရတယ်။")

s(95,"VUJ Stone နဲ့ Distal Ureteric Stones — CT (KUB)", key=True,
  core="🔴 **Renal colic မှာ CT ကို ဆေးရည် မထိုးဘဲ ရိုက်တယ် (CT KUB) — ဘာလို့လဲဆိုတော့ ဆေးရည်ထည့်လိုက်ရင် ureter ထဲက ဆေးရည်က ကျောက်ကို ဖုံးသွားလို့ မမြင်ရတော့ဘူး။**",
  points=["ပုံမှာ **stone** ကို ဝိုင်းပြထားပြီး ဘေးမှာ **hydronephrosis** နဲ့ **infection (pyelonephritis)** ကို မှတ်ချက်ရေးထား",
          "CT မှာ ကျောက်ရဲ့ **density (HU)** ကို တိုင်းလို့ရတယ် — ကုသမှု ရွေးဖို့ အသုံးဝင်တယ်"])

s(96,"Right VUJ Stone နဲ့ Ureteric Stone (Left) — CT",
  core="ကျောက် ၂ လုံးကို **axial CT မှာ နှစ်ဖက်ယှဉ်ပြထားတယ်** — VUJ (ဆီးအိမ်ဝင်ပေါက်) နဲ့ ureter အလယ်ပိုင်း။")

s(97,"Right VUJ Stone နဲ့ Ureteric Stone (ထပ်ပြထားတာ)",
  core="Slide 96 နဲ့ အတူတူ။")

s(98,"Renal Cortical Cysts နဲ့ Hydronephrosis — CT",
  core="🔴 **ခွဲရမှာက အရည်က ဘယ်မှာ ရှိလဲ — cyst က ကျောက်ကပ်အသားထဲမှာ သီးသန့်အိတ်၊ hydronephrosis က ကျောက်ကပ်အခေါင်း (collecting system) ထဲမှာ ဖောင်းနေတာ**။ နှစ်ခုလုံး အမည်းဖြစ်ပေမယ့် နေရာ မတူဘူး။")

s(99,"Infection (Pyelonephritis) နဲ့ Renal Abscess", key=True,
  core="**ရောင်ရမ်းမှုက အပြည်းအိတ် ဖြစ်သွားတာ**။ CT မှာ **ဆေးရည်စွဲမှု ညီညာမနေဘဲ အလယ်မှာ အရည် ကျန်နေပြီး နံရံက ထူပြီး မညီညာ** — အဲဒါက abscess ရဲ့ ပုံစံ။",
  points=["ပုံအောက်စာတန်း — ညာဘက်ကျောက်ကပ်မှာ **poorly enhancing mass with thick irregular walls**၊ ပြင်းထန်တဲ့ **urinary tract infection** ရှိတဲ့ လူနာမှာ၊ **အလယ်က အရည်စုမှာ ပြည်ပါတယ်**",
          "**pus** လို့ ရေးထားတဲ့ နေရာကို မြှားနဲ့ ညွှန်ထား"])

s(100,"CT — Renal Cyst နဲ့ HU", key=True,
  core="🔴 **CT ရဲ့ ကိန်းဂဏန်း — HU (Hounsfield Unit) က အရည်လား အသားလား ဖြေပေးတယ်။ ရေက 0 နားမှာ၊ အသားက ပိုမြင့်တယ်။ ဒီပုံမှာ 42.5 HU လို့ တိုင်းပြထားတာက ရိုးရိုးအရည်ထက် မြင့်နေလို့ ရိုးရိုး cyst မဟုတ်ဘူး ဆိုတာ ပြောနေတာ။**",
  points=["ပုံမှာ **42.5 HU** လို့ တိုင်းပြထား",
          "Slide 133 မှာ **14 HU · 31 HU** နဲ့ ပြန်ယှဉ်ပြထားတယ် — အတူတူ ကြည့်ပါ"])

s(101,"Polycystic Kidneys",
  core="**ကျောက်ကပ်နှစ်ဖက်လုံး အရည်အိတ်တွေနဲ့ ပြည့်နေပြီး အသားပိုင်း မကျန်တော့ဘူး** — ဒါကြောင့် တဖြည်းဖြည်း **ကျောက်ကပ်ပျက်ပြီး ကျောက်ကပ်အစားထိုးကုသမှု အထိ** သွားတာ။",
  points=["ဘယ်ဘက် CT နဲ့ ညာဘက် လက်တွေ့နမူနာ ဓာတ်ပုံ ယှဉ်ပြထား"])

s(102,"Normal CT Urography — Phase ၄ ခု", key=True,
  core="🔴 **ဆေးရည်က သွေးကြောကနေ → ကျောက်ကပ်အသား → ဆီးလမ်းကြောင်း အထိ ရွေ့သွားတယ်။ ဘယ်အချိန်မှာ ရိုက်လဲ ဆိုတာနဲ့ ဘယ်အပိုင်းကို မြင်ရလဲ ပြောင်းတယ် — ဒါကြောင့် phase ခွဲရိုက်တာ။**",
  points=["**Pre Contrast** — ဆေးရည် မထိုးခင်",
          "**Arterial — ~20 စက္ကန့်** ဆေးရည်ထိုးပြီးနောက်",
          "**Venous — 70–90 စက္ကန့်**",
          "**Delayed — 1 မိနစ်ကျော်**။ **Ureter ကို ကောင်းကောင်းမြင်ဖို့ 5–10 မိနစ်** စောင့်ရတယ်",
          "ရည်ရွယ်ချက်တစ်ခုက **အကျိတ် ရှိမရှိ ရှာဖို့**"])

s(103,"CTU — Coronal နဲ့ Sagittal Images",
  core="🔴 **Axial (ဖြတ်ပိုင်း) မှာ ureter က အစက်လေးတွေအဖြစ်ပဲ ပေါ်တယ်။ ကွန်ပျူတာနဲ့ ureter လမ်းကြောင်းအတိုင်း ကွေးပြီး ပြန်ဖွဲ့လိုက်တော့ (curved reformat) ပြွန်တစ်ခုလုံးကို တစ်ပုံထဲမှာ မြင်ရတယ်။**",
  points=["ပုံ ၂ ပုံ — **CURVED CORONAL RIGHT URETER** နဲ့ **CURVED SAGITTAL RIGHT URETER**"])

s(104,"TB (Bladder) Contracted / Pine Tree — TB (Kidney) Autonephrectomy", key=True,
  core="🔴 **TB က အမာရွတ်ဖြစ်စေတယ် — အမာရွတ်က ကျုံ့စေတယ်။ ဒါကြောင့် ဆီးအိမ်က သေးသွားပြီး (contracted) ureter က တင်းနေလို့ 'pine tree' ပုံစံ ဖြစ်တာ။ ကျောက်ကပ်ကျ လုံးဝ ပျက်ပြီး ထုံးတက်သွားတာကို 'autonephrectomy' — ကိုယ့်ဘာသာ ကျောက်ကပ် ပျက်သွားတာလို့ ခေါ်တယ်။**",
  points=["ဘယ်ဘက် — CT urography မှာ ဆီးအိမ် သေးပြီး ureter တင်းနေတဲ့ ပုံစံ",
          "ညာဘက် — ကျောက်ကပ်တစ်ဖက် ပျက်ပြီး ထုံးတက်နေတာ"])

s(105,"Benign Tumor (Angiomyolipoma)", key=True,
  core="🔴 **နာမည်ထဲမှာ 'lipo' ပါတယ် — အဆီ ပါတယ် ဆိုတာ။ CT မှာ အဆီက အနုတ်လက္ခဏာ density (မည်းတယ်) ဖြစ်လို့ အဆီတွေ့ရင် AML လို့ သေချာသွားတယ်။ ဒါက RCC နဲ့ ခွဲပေးတဲ့ အချက်။**",
  points=["**AML** ကို ဝိုင်းပြထား၊ ပုံ ၃ ပုံ (coronal နဲ့ axial) နဲ့ ပြထား",
          "**အမျိုးသမီးမှာ ပိုများတယ်**၊ အကြီးကြီးဖြစ်ရင် **သွေးထွက်နိုင်တယ်** — ဒါက အန္တရာယ်",
          "**US နဲ့ CT နှစ်ခုလုံးနဲ့ ကြည့်လို့ရ**"])

s(106,"Malignant Tumor (Renal Cell Carcinoma)",
  core="**RCC က ဆေးရည်ကို ပြင်းပြင်းထန်ထန် စွဲပြီး မညီညာစွာ စွဲတယ်** (အသစ်ပေါက်တဲ့ သွေးကြောတွေ မမှန်လို့)။ Slide 105 ရဲ့ AML နဲ့ ယှဉ်ပါ — **AML မှာ အဆီရှိ၊ RCC မှာ အဆီမရှိ**။")

s(107,"TCC",
  core="**TCC က ဆီးလမ်းကြောင်းရဲ့ အတွင်းအမြှေး (urothelium) ကနေ ဖြစ်တာ** — ဒါကြောင့် ကျောက်ကပ်အခေါင်းကနေ ဆီးအိမ်အထိ ဘယ်နေရာမဆို ဖြစ်နိုင်တယ်။",
  points=["CT ပုံနဲ့ ခွဲစိတ်နမူနာ ဓာတ်ပုံ ယှဉ်ပြထား"])

s(108,"Transitional Carcinoma (TCC) — Renal Pelvis နဲ့ Bladder Cancer", key=True,
  core="🔴 **ဒီ slide က TCC ရဲ့ အရေးကြီးဆုံး သဘောကို ပြတာ — တစ်နေရာတည်း မဟုတ်ဘဲ ဆီးလမ်းကြောင်းတစ်ခုလုံးမှာ ဖြစ်နိုင်တယ်။ ဒါကြောင့် renal pelvis နဲ့ bladder နှစ်ခုကို တစ်ပုံထဲမှာ ယှဉ်ပြထားတာ။**",
  points=["ဘယ်ဘက် — **renal pelvis** မှာ filling defect · ညာဘက် — **bladder** ထဲမှာ mass",
          "**RCC က ကျောက်ကပ်အသားထဲက · TCC က အခေါင်းအမြှေးက** — ဒါ ခွဲခြားချက်"])

s(109,"Lymphoma",
  core="**Lymphoma က ကျောက်ကပ်ကို နှစ်ဖက်လုံး၊ အလုံးများစွာနဲ့ ကျူးကျော်တတ်တယ်** — ဒါက တစ်ဖက်တည်း တစ်လုံးတည်း ဖြစ်တဲ့ RCC နဲ့ မတူဘူး။",
  points=["ပုံ ၂ ပုံ — ကျောက်ကပ်ထဲက အလုံးများကို မြှားနဲ့ ညွှန်ထား"])

s(110,"Renal Injury",
  core="**ဒဏ်ရာကို အဆင့်ခွဲတယ် (grade)** — အက်ကြောင်း ဘယ်လောက် နက်လဲ · သွေးစု ရှိလား · ဆီး ယိုထွက်နေလား ဆိုတာနဲ့။ ဒီ slide မှာ ပုံစီးရီးနဲ့ အဆင့်တစ်ခုချင်း ပြထားတယ်။",
  points=["**Laceration** (အက်ကြောင်း) ကို မြှားနဲ့ ညွှန်ထား၊ **Grade IV** လို့ မှတ်ချက်ရေးထား"])

s(111,"Bladder Diverticulum — NECT နဲ့ CECT",
  core="🔴 **တူညီတဲ့ လူနာကို ဆေးရည် မထိုးဘဲ (NECT) နဲ့ ထိုးပြီး (CECT) ယှဉ်ပြထားတာ — ဆေးရည်ထိုးပြီးမှ diverticulum ထဲကို ဆီးရောက်လာလို့ ဆီးအိမ်နဲ့ ဆက်နေတာ ရှင်းသွားတယ်။**")

s(112,"CT Angiogram (CTA) — MPR",
  core="**MPR = ရိုက်ထားတဲ့ axial အလွှာတွေကို ကွန်ပျူတာနဲ့ ဘယ်ထောင့်ကမဆို ပြန်ဖွဲ့တာ** — ဒါကြောင့် သွေးကြောကို တစ်ချောင်းလုံး တစ်ပုံထဲမှာ မြင်ရတယ်။",
  points=["ပုံ (a) နဲ့ (b) — aorta နဲ့ renal artery များကို ပြထား"])

s(113,"Renal Injury (ထပ်ပြထားတာ)", core="Slide 110 နဲ့ အတူတူ။")

s(114,"CTA (3D)",
  core="🔴 **3D ပြန်ဖွဲ့တာရဲ့ လက်တွေ့အသုံးဝင်ဆုံး နေရာက ကျောက်ကပ်လှူမယ့်သူ (donor) ကို စစ်တာ — renal artery ဘယ်နှစ်ချောင်း ရှိလဲ ကြိုသိထားမှ ခွဲစိတ်ဖို့ စီစဉ်လို့ရတယ်။**",
  points=["ပုံမှာ renal artery **အကိုင်းအခက်များ** ကို arrowhead တွေနဲ့ ညွှန်ထား"])

s(115,"Bladder Diverticulum (ထပ်ပြထားတာ)", core="Slide 111 နဲ့ အတူတူ။")
s(116,"CT Angiogram — MPR (ထပ်ပြထားတာ)", core="Slide 112 နဲ့ အတူတူ။")

s(117,"PET-CT (Metastases)",
  core="🔴 **PET က ပုံသဏ္ဌာန်ကို မကြည့်ဘူး — ဆဲလ်တွေ ဘယ်နေရာမှာ သကြားကို အစားများနေလဲ ကြည့်တာ။ ကင်ဆာဆဲလ်က အစားများလို့ အမည်းစက် အဖြစ် ပေါ်လာတယ် — ဒါကြောင့် ကိုယ်တစ်ခုလုံးမှာ ဘယ်နေရာတွေ ပျံ့သွားပြီလဲ တစ်ချက်တည်းနဲ့ မြင်ရတာ။**")

s(118,"Imaging Techniques — Angiography ကို အရောင်ခြယ်ထားတာ",
  core="Slide 53 ရဲ့ စာရင်း ပြန်ပေါ်လာပြီး ဒီတစ်ခါ **Angiography ကို အနီရောင်နဲ့ မီးမောင်းထိုးထား** — နောက်အပိုင်းက ဒါ ဖြစ်တယ်။")

s(119,"Angiography — DSA ဆိုတာ ဘာလဲ", key=True,
  core="🔴 **DSA ရဲ့ အတွေးက ရိုးရှင်းတယ် — ဆေးရည်မထိုးခင် ပုံကို ထိုးပြီး ပုံကနေ နှုတ်လိုက်တာ။ အရိုးနဲ့ အသားက နှစ်ပုံလုံးမှာ တူနေလို့ ပျောက်သွားပြီး သွေးကြောပဲ ကျန်တယ်။**",
  points=["**Digital Subtraction Angiography** — background image ကို contrast ပါတဲ့ပုံကနေ နှုတ်တာ",
          "**Common femoral artery ကနေ ဝင်ရင် ဘယ်သွေးလွှတ်ကြောကိုမဆို ရောက်နိုင်တယ်** — ဒါကြောင့် femoral က standard access",
          "**CT angiography က အခု အစားထိုးနည်း ဖြစ်လာပြီ**"])

s(120,"Interventional Procedures — ရှာရုံမက ကုတာ", key=True,
  core="🔴 **Radiology က ရောဂါရှာတာ တင် မဟုတ်တော့ဘူး — ပုံကို လမ်းညွှန်အဖြစ် သုံးပြီး ခွဲစိတ်စရာမလိုဘဲ ကုသတယ်။ ဒါက interventional radiology ရဲ့ အနှစ်သာရ။**",
  points=["**Nephrostomy** — ပိတ်နေတဲ့ ကျောက်ကပ်ကို အပေါက်ဖောက်ပြီး ဆီးထုတ်",
          "**CT guide procedures** — biopsies, drainages · **US guided biopsies**",
          "**Angiography — angioplasty/stenting, coiling** (ကျဉ်းတာ ဖွင့်၊ ပေါက်တာ ပိတ်)",
          "**Embolization of tumour** — အကျိတ်ကို သွေးဖြတ်ပစ်တာ"])

s(121,"Angiography Suit", core="Angiography ခန်းရဲ့ ဓာတ်ပုံ။")

s(122,"Conventional Angiography",
  core="**ရိုးရိုး angiogram မှာ အရိုးနဲ့ အသားက မှုန်ဝါးပြီး ပါနေတယ်** — Slide 125 ရဲ့ DSA နဲ့ ယှဉ်ကြည့်ရင် ဘာကြောင့် နှုတ်တဲ့နည်း (subtraction) လိုလဲ ရှင်းသွားမယ်။")

s(123,"DSA — Digital Subtraction Angiography",
  core="🔴 **ဒီပုံက slide 119 ရဲ့ ရလဒ်ပါ — နောက်ခံ အရိုးအားလုံး ပျောက်သွားပြီး renal artery နဲ့ သူ့အကိုင်းအခက်တွေ တစ်ခုတည်း ကျန်နေတယ်။ ဒါကြောင့် ကျဉ်းနေတာ ဘယ်နားလဲ ရှင်းရှင်း မြင်ရတာ။**")

s(124,"Renal Angiography",
  core="ကျောက်ကပ်ရဲ့ သွေးကြောပုံစံ ၂ ပုံ — **ပုံမှန် အကိုင်းအခက်** နဲ့ **အကျိတ်ကြောင့် ပြောင်းလဲသွားတဲ့ သွေးကြောပုံစံ (tumour circulation)**။")

s(125,"Renal Artery Stenosis (RAS)", key=True,
  core="🔴 **သွေးကြောကျဉ်း → ကျောက်ကပ်က သွေးနည်းတယ်လို့ ထင် → ဟော်မုန်းထုတ် → သွေးတိုးတယ်။ ဒါက ကုလို့ရတဲ့ သွေးတိုးရောဂါ ဖြစ်လို့ ရှာဖွေဖို့ တန်တာ။**",
  points=["**Renal artery ကျဉ်းတာက သွေးတိုးအားလုံးရဲ့ 1–5%**",
          "အကြောင်းရင်း — **Atheromatous RAS** (အသက်ကြီး) · **Fibromuscular dysplasia (FMD)** (အသက်ငယ်) · **Takayasu's disease**",
          "ရှာတဲ့နည်း — **CTA · MRA · conventional angiography**"])

s(126,"CTA နဲ့ MRA — RAS ကို ဘယ်လို ရှာလဲ", key=True,
  core="🔴 **နှစ်ခုလုံး ဆေးရည်ကို သွေးထဲထိုးပြီး (IV) ရိုက်တာ — အပ်မထိုးဘဲ (minimally invasive) ရတယ်။ Conventional angiography ကတော့ သွေးကြောထဲ ပြွန်သွင်းရလို့ ပိုပြင်းထန်တယ်။**",
  points=["ဘယ်ဘက် **CTA** နဲ့ ညာဘက် **MRA** — နှစ်ခုလုံးမှာ ကျဉ်းနေတဲ့နေရာကို မြှားနဲ့ ညွှန်ထား"])

s(127,"RAS — Angio နဲ့ DSA",
  core="အတူတူသော RAS ကို **ရိုးရိုး angiogram နဲ့ DSA နှစ်မျိုးနဲ့ ယှဉ်ပြထားတာ** — DSA မှာ သွေးကြောက ဘယ်လောက် ပိုရှင်းလဲ ကြည့်ပါ။")

s(128,"MRI — အားသာချက်", key=True,
  core="🔴 **MRI ရဲ့ အကြီးဆုံး အားသာချက် — ရောင်ခြည် လုံးဝ မရှိဘူး**။ ပြီးတော့ **MR urography နဲ့ MRA** လို အထူးနည်းတွေက ဆေးရည်မထိုးဘဲ ဆီးလမ်းကြောင်းနဲ့ သွေးကြောကို ပြနိုင်တယ်။",
  points=["**No radiation · Great anatomic detail**",
          "**Specialized techniques** တွေကြောင့် သုံးရတဲ့ နေရာ ကျယ်လာတယ် — **MR urography · MRA**"])

s(129,"MRI — အားနည်းချက်နဲ့ Contraindications", key=True,
  core="🔴 **MRI က သံလိုက်ကြီးတစ်ခု — ဒါကြောင့် ခန္ဓာကိုယ်ထဲမှာ သတ္တုရှိရင် မရဘူး။ Contraindication စာရင်းက အားလုံး အဲဒီအကြောင်းရင်း တစ်ခုတည်းကနေ လာတာ။**",
  points=["**Expensive, reduced availability** · **Claustrophobia — sedation စဉ်းစား**",
          "🔴 **ကျောက်ကပ်ဆိုးပြီး CT contrast မထိုးရတဲ့ လူနာမှာ အစားထိုးနည်း အဖြစ် သုံးလို့ရတယ်**",
          "**Contraindications — cardiac pacemakers · aneurysm clips · cochlear implant · intra-arterial stents (၆ ပတ်အတွင်း ထည့်ထားတာ) · marked obesity**",
          "**ကိုယ်ဝန် — 1st trimester မှာ ရှောင်တယ်** (သီအိုရီအရသာ အန္တရာယ်)၊ **2nd နဲ့ 3rd trimester မှာ ရတယ်**"])

s(130,"MRI — Normal Kidneys နဲ့ Para-aortic Lymphadenopathy",
  core="**ပုံမှန်ကို အရင်ပြပြီး မပုံမှန်ကို ဘေးမှာ ချပြထားတယ်** — ညာဘက်မှာ aorta ပတ်လည်က lymph node တွေ ကြီးလာနေတာ (staging မှာ အရေးကြီးတဲ့ နေရာ)။")

s(131,"Simple Cyst — HU နဲ့ MRI ယှဉ်ကြည့်တာ", key=True,
  core="🔴 **ဒီ slide က slide 100 ရဲ့ အဖြေပါ — ရိုးရိုး cyst က 14 HU နဲ့ 31 HU လို ရေနဲ့ နီးတဲ့ တန်ဖိုးမှာ ရှိတယ်။ တန်ဖိုး မြင့်လာလေ ရိုးရိုး cyst မဟုတ်နိုင်ချေ များလေ။ MRI မှာလည်း အရည်က ဖြူဖြူ ရှင်းရှင်း ပေါ်တယ်။**",
  points=["ပုံ ၃ ပုံ — **14 HU · 31 HU · MRI**၊ ဘယ်ဘက်ပုံမှာ cyst ကို အဝါမြှားနဲ့ ညွှန်ထား"])

s(132,"Prostate Cancer — MRI", key=True,
  core="🔴 **Slide 49 ရဲ့ စည်းမျဉ်းက ဒီမှာလည်း အလုပ်လုပ်တယ် — pelvis ထဲက အင်္ဂါတွေ (prostate, rectum, uterus) ရဲ့ loco-regional staging အတွက် MRI က CT ထက် ကောင်းတယ်**။ ဒါကြောင့် ဒီပုံနှစ်ပုံလုံး MRI ဖြစ်တာ။",
  points=["ပုံ ၂ ပုံမှာ **T** လို့ အညွှန်းတပ်ထားတာက tumour"])

s(133,"MRA",
  core="**MRA က ဆေးရည် သိပ်မလိုဘဲ သွေးကြောကို ပြတယ်** — ဒါကြောင့် ကျောက်ကပ်ဆိုးတဲ့ လူနာမှာ CTA အစား သုံးလို့ရတယ် (slide 129 နဲ့ တွဲဖတ်ပါ)။")

s(134,"Imaging Techniques — Nuclear Medicine ကို အရောင်ခြယ်ထားတာ",
  core="Slide 53 ရဲ့ စာရင်း နောက်ဆုံးအကြိမ် ပြန်ပေါ်လာပြီး **Nuclear medicine (renogram)** ကို မီးမောင်းထိုးထားတယ် — နောက်ဆုံး အပိုင်း။")

s(135,"Renogram", key=True,
  core="🔴 **ဒီအထိ နည်းလမ်းအားလုံးက 'ပုံသဏ္ဌာန်' ကို ကြည့်ခဲ့တာ။ Renogram က တစ်မူထူးတယ် — ကျောက်ကပ် တစ်ဖက်ချင်းစီ ဘယ်လောက် အလုပ်လုပ်နေလဲ ကို ဂရပ်နဲ့ တိုင်းပြတယ်။ ပုံက ပုံမှန်ဖြစ်ပေမယ့် လုပ်ငန်း ဆိုးနေတာ ဖြစ်နိုင်တယ်။**",
  points=["ပုံမှာ gamma camera နဲ့ လူနာ၊ ဘေးမှာ **renogram curve** နဲ့ ဂဏန်းဇယား"])

s(136,"Request Form — ဖောင်မှာ ဘာရေးရမလဲ", key=True,
  core="🔴 **Radiologist က လူနာကို မတွေ့ရဘူး — သင်ရေးတဲ့ ဖောင်ပဲ ရှိတယ်။ ရေးတာ မပြည့်စုံရင် view မှားရိုက်၊ အဖြေ မှားထွက်တယ်။ ဒါကြောင့် ဒီ slide ကို ထည့်ထားတာ။**",
  points=["**အဓိက လက္ခဏာတွေနဲ့ ဘယ်လောက်ကြာပြီလဲ** — ဥပမာ ဒဏ်ရာရပြီးနောက် **အနာအကျင်ဆုံး နေရာ** — ဒါက **special view လိုမလို ဆုံးဖြတ်တယ်**",
          "**အရင်လုပ်ခဲ့တဲ့ စစ်ဆေးမှု ရလဒ်များ** (radiological နဲ့ non-radiological)၊ ပြင်ပက ဖလင်ရှိရင် ပါ",
          "**သက်ဆိုင်ရာ history** — အရင်ခွဲစိတ်မှု · **renal impairment** · ကူးစက်ရောဂါ · immune status · ခွဲစိတ်မယ့် အချိန်",
          "**မှန်ကန်တဲ့ examination method ကို တောင်းဆိုပါ**"])

s(137,"Patient Preparation — မရိုက်ခင် ပြင်ဆင်ရမယ့် အရာ", key=True,
  core="🔴 **ဒီစာရင်းထဲက တစ်ချက်ချင်းက အန္တရာယ် တစ်ခုချင်းစီကို ကာကွယ်တာ — ရောင်ခြည်၊ ဆေးရည်ဓာတ်မတည့်တာ၊ ကျောက်ကပ်ပျက်တာ။**",
  points=["**ကိုယ်ဝန်ရှိနိုင်ခြေ** — ရောင်ခြည် အန္တရာယ်ကြောင့်",
          "**ရေများများသောက် / hydration** — functional imaging အတွက်",
          "**ဆီးအိမ်ပြည့်အောင်** (အထူးသဖြင့် indwelling catheter ရှိတဲ့ လူနာ)",
          "**KUB အတွက် bowel preparation**",
          "🔴 **Creatinine / GFR — contrast ထိုးမယ်ဆိုရင် မဖြစ်မနေ စစ်ရမယ်**",
          "🔴 **CECT မတိုင်ခင် metformin ကို 48 နာရီ ရပ်ရမယ်**",
          "**Emergency box အသင့်ရှိရမယ်** — **anaphylaxis** ဖြစ်လာရင် ချက်ချင်း ကုဖို့ (hydrocortisone စသည်)",
          "**Informed consent** နဲ့ **ဓာတ်မတည့်မှု history** မေးထားရမယ်"])

s(138,"Patient Preparation (ထပ်ပြထားတာ)",
  core="Slide 137 နဲ့ အတူတူ။ **Creatinine/GFR · metformin 48 နာရီ · emergency box** ၃ ချက်ကို ပြန်မှတ်ပါ။")

s(139,"နိဂုံး slide", core="Deck ရဲ့ နောက်ဆုံး slide။")

# ---- NUMBERING FIX -------------------------------------------------------
# On the first read I missed two slides that are repeat photographs: a THIRD copy of
# "Simple cysts / Fibroadenoma" (file 18) and a second copy of the ULTRASOUND machine
# photo (file 65). Everything after them was written one — then two — numbers early,
# so the text landed on the wrong picture. Remap instead of renumbering 120 blocks by hand.
import re as _re
def _newnum(o):
    if o <= 17: return o
    if o <= 61: return o + 1
    if o == 62: return 64          # "Imaging Techniques (dup)" is file 64
    if o == 63: return 63          # the transducer photo is file 63
    if o <= 137: return o + 2
    return None                    # my old 138/139 were duplicates of 137 — drop them
_REMAP = {o: _newnum(o) for o in range(1, 140)}

def _fixrefs(x):
    if isinstance(x, str):
        return _re.sub(r'(?i)(slide )(\d+)',
                       lambda m: m.group(1) + str(_REMAP.get(int(m.group(2))) or m.group(2)), x)
    if isinstance(x, list):
        return [_fixrefs(i) for i in x]
    return x

_S2 = {}
for _k, _v in S.items():
    _n = _REMAP.get(int(_k))
    if _n is None:
        continue
    _S2[str(_n)] = {kk: (_fixrefs(vv) if kk in ("t", "core", "points", "high", "trap") else vv)
                    for kk, vv in _v.items()}
S = _S2

S["18"] = dict(t="Simple Cyst နဲ့ Fibroadenoma (တတိယအကြိမ်)",
               core="Slide 15, 16 နဲ့ **အတူတူ** — ဆရာက သုံးကြိမ်မြောက် ပြထားတာ။ **အရည် = လုံးဝအမည်း · အသား = အထဲမှာ အမှုန်ပါ**။")
S["65"] = dict(t="Ultrasound — စက်ပုံ (ထပ်ပြထားတာ)",
               core="Slide 63 နဲ့ အတူတူ — transducer အမျိုးမျိုးရဲ့ ဓာတ်ပုံ။")
# ---- END NUMBERING FIX ---------------------------------------------------

C = {
  "title": "08 · GU · Women · Breast",
  "subtitle": "139 slides · Breast · Obstetric & Gynae · Uroradiology · MCQ core ideas",
  "abbrev": {
    "TAS": "Trans-Abdominal Sonography", "TVS": "Transvaginal Ultrasound",
    "SIS": "Saline Infusion Sonohysterography", "HSG": "Hysterosalpingogram",
    "KUB": "Kidneys-Ureters-Bladder", "IVP": "Intravenous Pyelogram",
    "MCUG": "Micturating Cysto-Urethrogram", "VUR": "Vesico-Ureteric Reflux",
    "VUJ": "Vesico-Ureteric Junction", "RCC": "Renal Cell Carcinoma",
    "TCC": "Transitional Cell Carcinoma", "AML": "Angiomyolipoma",
    "RAS": "Renal Artery Stenosis", "CTA": "CT Angiography",
    "MRA": "Magnetic Resonance Angiography", "CTU": "CT Urography",
    "MPR": "Multi-Planar Reformatted", "PCNT": "Percutaneous Nephrostomy",
    "MLO": "Medio-Lateral Oblique", "DCIS": "Ductal Carcinoma In Situ",
    "FNA": "Fine Needle Aspiration", "HU": "Hounsfield Unit",
    "CECT": "Contrast-Enhanced CT", "NECT": "Non-Enhanced CT",
    "FMD": "Fibromuscular Dysplasia", "PPH": "Postpartum Haemorrhage",
    "TAE": "Trans-Arterial Embolisation", "CRL": "Crown-Rump Length",
    "EDD": "Expected Date of Delivery",
  },
  "top": [
    "**Breast screening — အသက် 40 မှာ baseline mammogram၊ 40 ကျော်ရင် နှစ်စဉ်** (slide 4, 5)",
    "**Mammogram view ၂ ခု — CC နဲ့ MLO (MLO မှာ pectoralis ပါမှ ပြည့်စုံ)** (slide 7)",
    "**Malignant calcification = fine/coarse linear (ပြွန်အတိုင်း) · Benign = ကြီးပြီး အနားရှင်း** (slide 11, 13)",
    "**BI-RADS — 1/2 = routine · 3 = ၆ လ ပြန်ကြည့် (<2%) · 4 = biopsy · 5 = ≥95%** (slide 19)",
    "**US ရဲ့ အလုပ် — mammogram မှာ တွေ့တဲ့ အလုံးက cystic လား solid လား** (slide 17)",
    "**Ectopic — A(menorrhoea) + B(leeding) + P(ain)၊ sac က သားအိမ်အပြင်မှာ** (slide 29)",
    "**MRI = loco-regional staging (operability) · CT = distant metastasis** (slide 49, 132)",
    "**HSG က X-ray နဲ့ · SIS က ultrasound နဲ့** (slide 37, 45)",
    "**KUB — ကျောက်နဲ့ stent ကောင်း · soft tissue mass ညံ့ · bowel prep မဖြစ်မနေ** (slide 54)",
    "**US — ရောင်ခြည်မရှိ · hydronephrosis အတွက် အကောင်းဆုံး · operator dependent** (slide 64)",
    "**IVU အချိန် — 1 မိနစ် nephrogram · 5 မိနစ် pelvicalyceal · 30 မိနစ် bladder · post-micturition** (slide 75)",
    "**CT — not first line · renal colic မှာ ကျောက်ရှာဖို့ ဆေးရည်မထိုးဘဲ ရိုက် (CT KUB)** (slide 92, 95)",
    "**AML မှာ အဆီရှိ → benign · RCC မှာ အဆီမရှိ** (slide 105, 106)",
    "**RCC = ကျောက်ကပ်အသားက · TCC = အခေါင်းအမြှေးက (renal pelvis ကနေ bladder အထိ)** (slide 108)",
    "**RAS — သွေးတိုးရဲ့ 1–5% · atheroma · FMD · Takayasu · CTA/MRA နဲ့ ရှာ** (slide 125)",
    "**MRI contraindication — pacemaker · aneurysm clip · cochlear implant · 6 ပတ်အတွင်း stent** (slide 129)",
    "**Contrast မထိုးခင် — creatinine/GFR စစ် · metformin 48 နာရီ ရပ် · emergency box** (slide 137)",
  ],
  "foot": "08 GU · Women · Breast · 139 slides · slide မှာ ရေးထားတာကို ပြန်မကူးဘဲ ရှင်းပြထားတယ်။ ပုံသက်သက် slide တွေကို တစ်ကြောင်းတည်းနဲ့ ဖြတ်ထားတယ်။",
  "slides": S,
}
C["top"] = _fixrefs(C["top"])
C["foot"] = _fixrefs(C["foot"])
json.dump(C, open(__file__.replace(".py", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("slides:", len(S), "| key:", sum(1 for v in S.values() if v.get("key")))
