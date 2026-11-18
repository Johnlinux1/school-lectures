# -*- coding: utf-8 -*-
# 06 MSK — 105 slides.
# TASTE #80: EXPLAIN the slide, never retype its caption. TASTE #78: photo-only slides get one line.
import json
S = {}
def s(n, t, core=None, points=None, high=None, trap=None, key=False):
    S[str(n)] = {k: v for k, v in
                 dict(t=t, core=core, points=points or [], high=high or [], trap=trap or [], key=key).items() if v}

s(1,"Musculoskeletal System — ဘာတွေ ပါလဲ",
  core="စာရင်းထဲမှာ **အရိုးတစ်ခုတည်းသာ X-ray မှာ ပေါ်တယ်**။ ကျန်တာ — ကြွက်သား · tendon · ligament · cartilage · synovium — အားလုံး soft tissue ဖြစ်လို့ X-ray မှာ မမြင်ရဘူး။ ဒါကြောင့် modality အခြားတွေ လိုလာတာ။")

s(2,"MSK Imaging — Modality ၄ မျိုး ဘယ်ဟာက ဘာအတွက်လဲ", key=True,
  core="🔴 **ဒီ ၄ ခုကို 'ဘာကို မြင်ချင်လဲ' ဆိုတဲ့ မေးခွန်းနဲ့ ရွေးတယ်။**",
  points=["**X-ray** — အရိုး။ ပထမဆုံး အမြဲရိုက်ရမယ့်ဟာ",
          "**DEXA** — Radiograph အောက်မှာ ပါပေမယ့် တခြားမျိုး — **အရိုးသိပ်သည်းဆကို ဂဏန်းနဲ့ တိုင်းတာ** (osteoporosis)",
          "**Ultrasound** — အပေါ်ယံ soft tissue · tendon · အရည်",
          "**CT** — အရိုးအသေးစိတ်၊ ရှုပ်ထွေးတဲ့ fracture ကို အလွှာလိုက် ဖြတ်ပြ",
          "**MRI** — marrow · cartilage · ligament · meniscus — **X-ray မှာ မမြင်ရတာအားလုံး**"])

s(3,"X-Ray Machine", core="X-ray စက်ရဲ့ ဓာတ်ပုံ။ စာသား မပါ။")
s(4,"Digital Radiography (DR)", core="DR ခန်းရဲ့ ဓာတ်ပုံ — film အစား detector သုံးတာ၊ ပုံက ကွန်ပျူတာပေါ် တန်းပေါ်တယ်။")
s(5,"Fluoroscopy", core="Fluoroscopy စက် — X-ray ကို **ရုပ်ရှင်လို တိုက်ရိုက်ကြည့်တာ**၊ အရိုးပြန်ညှိတာမှာ သုံးတယ်။")

s(6,"Pathological Fracture — ကျိုးတာထက် ဘာကြောင့်ကျိုးလဲက ပိုအရေးကြီးတယ်", key=True,
  core="🔴 **အရိုးက ကြိုပြီး အားနည်းနေလို့ သာမန်ထိခိုက်မှုနဲ့ ကျိုးသွားတာ။** ဒါကြောင့် fracture က ရောဂါ မဟုတ်ဘူး — **အောက်မှာ ပုန်းနေတဲ့ ရောဂါရဲ့ လက္ခဏာ** ဖြစ်တယ်။",
  points=["**Localized** — တစ်နေရာတည်း အားနည်းတာ၊ ဥပမာ **ကင်ဆာ ပျံ့လာတာ (secondary malignant deposit)**",
          "**Generalized** — အရိုးအားလုံး အားနည်းတာ၊ ဥပမာ **osteoporosis**",
          "ဘေးက X-ray မှာ femur အပေါ်ပိုင်း ကျိုးပြီး implant တပ်ထားတာ"],
  trap=["Slide မှာ **'2/'** လို့ ရေးထားပေမယ့် **'1/ Traumatic' slide က ဒီ deck ထဲ မပါဘူး** — ပထမအမျိုးအစားက ကျန်းမာတဲ့အရိုးကို အားပြင်းပြင်းနဲ့ ရိုက်ခတ်လို့ ကျိုးတာ ဖြစ်တယ်။"])

s(7,"ကျိုးကြောင်းရဲ့ ထောင့် — Transverse နဲ့ Oblique", key=True,
  core="**ကျိုးကြောင်းက အရိုးရဲ့ အလျားလိုက်ဝင်ရိုးနဲ့ ဘယ်လိုထောင့် ဖြစ်နေလဲ ဆိုတာနဲ့ နာမည်တပ်တယ်**၊ ပြီးတော့ အဲဒီထောင့်က **ဘယ်လိုအားနဲ့ ကျိုးသလဲ** ကို ပြောပြတယ်။",
  points=["**Transverse** — ထောင့်မှန် (⊥) ဖြတ်ကျိုးတာ → **တည့်တည့် ရိုက်ခတ်မှု**",
          "**Oblique** — စောင်းကျိုးတာ → **ထောင့်စောင်းက အားတစ်ခု**",
          "(`#` က fracture ရဲ့ အတိုကောက် — slide တွေမှာ ဒီလိုပဲ ရေးထားတယ်)"])

s(8,"Spiral နဲ့ Longitudinal — လိမ်တာနဲ့ ဖြောင့်ကွဲတာ",
  core="**Spiral က လိမ်တဲ့အား (rotational force) ကြောင့် ဖြစ်တာ** — ကျိုးကြောင်းက အရိုးကို လှေကားလိမ်လို ပတ်သွားတယ်။ **Longitudinal ကတော့ အရိုးအတိုင်း အနီးစပ်ဆုံး ဖြောင့်ဖြောင့် ကွဲသွားတာ**။",
  points=["Slide က spiral ကို **oblique ရဲ့ severe form** လို့ သတ်မှတ်တယ်",
          "Longitudinal ကိုလည်း **long oblique fracture** လို့ သတ်မှတ်လို့ရတယ်"])

s(9,"Comminuted နဲ့ Stellate — အပိုင်းဘယ်နှစ်ပိုင်း ကွဲလဲ",
  core="**Comminuted = ၂ ပိုင်းထက်ပို ကွဲတာ** — အား ပိုပြင်းမှ ဖြစ်တယ်၊ ဒါကြောင့် ကုရတာလည်း ပိုခက်တယ်။ **Stellate = တစ်မှတ်တည်းကနေ ကြယ်ပွင့်လို ဖြာထွက်တာ** — ဒါက **ပြားတဲ့အရိုးမှာပဲ** ဖြစ်တယ်။",
  points=["Stellate ဖြစ်တဲ့ နေရာ ၂ ခု — **skull ရဲ့ flat bones** နဲ့ **patella (ဒူးခေါင်း)**"])

s(10,"Impacted · Depression · Compound — ပုံ ၂ ပုံ",
  core="ခေါင်းစဉ်နဲ့ ပုံပဲ ရှိပြီး **ရှင်းလင်းချက် စာသား မပါဘူး**။ ပြထားတာ — femoral neck ပုံနဲ့ ဦးခေါင်းပေါ်က နာမည် ၂ ခု။",
  points=["**Depression fracture** — အရိုးက **အတွင်းကို ဖိဝင်သွားတာ** (ဦးခေါင်းခွံမှာ များ)",
          "**Compound fracture** — **အရေပြားပေါက်ပြီး အရိုး အပြင်ထွက်နေတာ**"])

s(11,"Avulsion Fracture — ကိုယ့်ကြွက်သားကိုယ် ဆွဲပြုတ်တာ", key=True,
  core="🔴 **ရိုက်ခတ်မှု မလိုဘူး။** အားကောင်းတဲ့ ကြွက်သားက ရုတ်တရက် ကျုံ့လိုက်တော့ **သူတွယ်ထားတဲ့ အရိုးအစလေး ပြုတ်ပါသွားတာ**။ ဒါကြောင့် ကြည့်ရမှာ **tendon တွယ်တဲ့နေရာ**။",
  points=["Slide ပေးတဲ့ ဥပမာ ၂ ခု — **supraspinatus** က **greater tuberosity** ကို ဆွဲပြုတ်တာ · **tibial tuberosity** ရဲ့ avulsion"])

s(12,"Fracture Types — အနှစ်ချုပ် ဇယား", key=True,
  core="🔴 **ဒီ slide က fracture အပိုင်း တစ်ခုလုံးရဲ့ အဖြေစာရွက်ပါ။** အမျိုးအစား ၉ မျိုးကို **၃ အုပ်စု** ခွဲပြီး မှတ်ပါ — အရေပြားပါလား · ကျိုးကြောင်းက ဘယ်လိုသွားလဲ · အရိုးက ဘယ်လိုရွေ့လဲ။",
  points=["**အရေပြားနဲ့ ဆိုင်တာ** — **Simple** (ရွေ့မှု မရှိ/နည်း) · **Compound** (အရေပြားပေါက်၊ အရိုးထွက်)",
          "**ကျိုးကြောင်းရဲ့ ပုံစံ** — **Transverse** (⊥) · **Oblique** (စောင်း) · **Spiral** (လိမ်) · **Comminuted** (ကြေမွ၊ **သက်ကြီးရွယ်အိုမှာ ပိုများ**)",
          "**အရိုးက ဘယ်လို ရွေ့သွားလဲ** — **Impacted** (တစ်ဖက်ထဲ တိုးဝင်) · **Depressed** (အတွင်းကို ဖိဝင်) · **Avulsion** (tendon က ဆွဲပြုတ်)",
          "**ကလေးမှာပဲ ဖြစ်တာ** — **Greenstick** (အရိုးက မကျစ်လျစ်သေးလို့ တစ်ဖက်ပဲ ကွဲ)"])

s(13,"ကလေးအရိုးက ပျော့တယ် — Greenstick · Plastic · Distraction", key=True,
  core="🔴 **ကလေးအရိုးက ပျော့လို့ လူကြီးလို ပြတ်မကျိုးဘဲ ကွေးသွား ဒါမှမဟုတ် တစ်ဖက်ပဲ ကွဲတယ်။** သစ်ကိုင်းစိမ်း ချိုးရင် တစ်ဖက်ကွဲပြီး တစ်ဖက်ဆက်နေသလိုပဲ — နာမည်က အဲဒီက လာတာ။",
  points=["**Greenstick** — **incomplete break**၊ **cortex တစ်ဖက် ကျန်နေ**",
          "**Plastic** — **cortex လုံးဝ မပျက်ဘဲ ကွေးသွားတာ** (bowing)",
          "**Distraction** — အပိုင်းတွေ **ဆွဲခွာခံရလို့ ကွာနေတာ** (ဒါက ကလေး/လူကြီး နှစ်မျိုးလုံး)"])

s(14,"ကျိုးပြီးနောက် မကောင်းတဲ့ ပုံစံ ၃ မျိုး", key=True,
  core="ကျက်ခြင်း မအောင်မြင်တာကို **နှေးလား · ရပ်သွားလား · မှားပြီးကပ်လား** ဆိုပြီး ၃ မျိုး ခွဲတယ်။",
  points=["**Delayed union** — ကျက်နေတယ်၊ ဒါပေမယ့် **ပုံမှန်ထက် နှေးတယ်**",
          "**Non-union** — **လုံးဝ ရပ်သွားတယ်** — union မဖြစ်တော့ဘူး",
          "**Malunion** — **ကျက်တယ်၊ ဒါပေမယ့် နေရာမှားပြီး ကျက်တယ်** (ကွေးနေ/လိမ်နေ)"])

s(15,"Fracture Healing — အဆင့် ၃ ဆင့်", key=True,
  core="🔴 **ဇာတ်လမ်းက — သွေးခဲ ဖွဲ့ → ပျော့တဲ့ callus → မာတဲ့ callus → ပိုနေတာကို ပြန်ဖြိုပြီး ပုံမှန်အရိုး ဖြစ်အောင် ပြန်ပုံဖော်။** ပုံထဲက **ပတ်အရေအတွက်ကို မှတ်ပါ**။",
  points=["**(I) Inflammatory** — **hematoma** ဖွဲ့ → **granulation tissue** (fibrin များလာ၊ သွေးလာများလာ) — **Week 1**",
          "**(II) Reparative** — **fibro-cartilaginous callus** (ပျော့) → **bony callus** (woven bone က ထုံးဓာတ်စွဲလာ) — **Weeks 2–3 → 4–16**",
          "**(III) Remodeling** — ပိုနေတဲ့ အရာကို **compact bone နဲ့ အစားထိုး** — **Weeks 17 & beyond**"])

s(16,"Dislocation · Subluxation · Reduction", key=True,
  core="🔴 **ခွဲခြားချက်က 'ဘယ်လောက် ထွက်သွားလဲ' တစ်ခုတည်း** — **အပြည့်ထွက် = dislocation · တစ်ဝက်ထွက် = subluxation**။ **Reduction က ပြန်နေရာတကျ ဖြစ်အောင် ညှိပေးတဲ့ လုပ်ဆောင်ချက်**။",
  points=["**Dislocation** — articular end က joint cavity ထဲက **လုံးဝ ထွက်သွားတာ**",
          "**Subluxation** — **မပြည့်စုံတဲ့ ရွေ့ထွက်မှု**",
          "**အကြောင်းရင်း ၄ မျိုး** — **Congenital** (မွေးရာပါ) · **Traumatic** (ဒဏ်ရာ) · **Pathological** (ရောဂါ) · **Paralytic** (ကြွက်သားသေ)",
          "ဘေးက ပုံ — **anterior dislocation of the shoulder**"])

s(17,"Dislocation & Subluxation — ဓာတ်မှန်ပေါ်မှာ ဘယ်လို ခွဲလဲ",
  core="ဓာတ်မှန်မှာ ကြည့်ရမှာက **အဆစ်နှစ်ဖက်ရဲ့ မျက်နှာပြင်တွေ ကိုက်ညီနေသလား** ဆိုတာ။ **လုံးဝ မကိုက်တော့ရင် dislocation · တစ်စိတ်တစ်ပိုင်း ကိုက်နေသေးရင် subluxation**။",
  points=["ဘယ်ဘက် — **PIPJ Subluxation** (လက်ချောင်းအဆစ်)","ညာဘက် — **Elbow joint Dislocation**"])

s(18,"Salter-Harris — ကျိုးကြောင်းက Growth Plate ရဲ့ ဘယ်ဘက်ကို ထွက်သွားလဲ", key=True,
  core="🔴 **ကလေးမှာ growth plate (physis) ဆိုတဲ့ အားအနည်းဆုံး အလွှာ ရှိတယ် — ကျိုးရင် အဲဒီကနေ ကျိုးတယ်။ နံပါတ် I→V က ကျိုးကြောင်း plate ကနေ ဘယ်ဘက်ကို ထပ်ထွက်သွားလဲ ဆိုတာ လိုက်တာ ဖြစ်တယ်။**",
  points=["**I** — plate **ကိုပဲ** ဖြတ်တယ် (တခြားဘယ်ကိုမှ မထွက်)",
          "**II** — plate + **အပေါ်ဘက် metaphysis** အစလေး ပါလာတယ်",
          "**III** — plate + **အောက်ဘက် epiphysis** ပါလာတယ်",
          "**IV** — **အပေါ်အောက် နှစ်ခုလုံး** ဖြတ်သွားတယ် (metaphysis ကနေ epiphysis အထိ)",
          "**V** — မဖြတ်ဘူး၊ plate ကို **ဖိချေ (crush)** လိုက်တာ",
          "မှတ်နည်း **SALTR** — **S**lipped · **A**bove · **L**ower · **T**hrough · **R**ammed (crushed)",
          "ပုံမှာ growth plate ကို **အပြာ**၊ ကျိုးကြောင်းကို **အနက်/အနီ** နဲ့ ပြထားတယ်"])

s(19,"MSK Infection — နေရာအလိုက် ခွဲတာ",
  core="**ပိုးက ဘယ်နေရာမှာ ရှိလဲ ဆိုတာနဲ့ နာမည် ကွဲသွားတယ်** — အသားထဲလား · အရိုးထဲလား · အဆစ်ထဲလား · ကျောရိုးမှာလား။",
  points=["**Soft Tissue Infection** — အသားထဲ",
          "**Osteomyelitis** — **အရိုးထဲ**။ Acute · Chronic · **Tuberculosis**",
          "**Septic Arthritis** — **အဆစ်ထဲ**",
          "**Infectious Spondylitis (Spondylodiscitis)** — **ကျောရိုးနဲ့ disc**"])

s(20,"Acute Osteomyelitis — X-ray က နောက်ကျတယ်", key=True,
  core="🔴 **ဒီ slide ရဲ့ အနှစ်သာရ — လူနာ ဒီနေ့ ဖျားပြီး နာနေပေမယ့် X-ray က ပုံမှန်ပဲ ဖြစ်နေမယ်။** အရိုးက **၃၀–၅၀% လောက် ပျက်မှ** X-ray မှာ စပေါ်တာ၊ အဲဒါ **၁–၂ ပတ်** ကြာတယ်။ ဒါကြောင့် **စောစော သိချင်ရင် bone scan ဒါမှမဟုတ် MRI** လိုတာ။",
  points=["**1–2 ပတ်ကြာမှ X-ray မှာ ပေါ်တယ်** · **2 ပတ်လောက်မှာ periosteal reaction** ပေါ်လာ (usually **solid type**)",
          "**Metadiaphysis မှာ အဖြစ်အများဆုံး** — အဲဒီနားက သွေးကြောတွေက **ကွေးပြီး စီးဆင်းမှု နှေးလို့** ပိုးက ငြိတတ်တယ်",
          "**Epiphysis ကို ကူးတာက လူကြီးနဲ့ ၁ နှစ်အောက်ကလေးမှာ** — အဲဒီအရွယ်တွေမှာ metaphysis နဲ့ epiphysis ကြား **သွေးကြော ဆက်နေသေးလို့**"],
  trap=["🔴 **X-ray ပုံမှန်ဖြစ်နေတာက osteomyelitis မဟုတ်ဘူးလို့ မဆိုလိုဘူး။** ဒါ MCQ ရဲ့ အကြိုက်ဆုံး ထောင်ချောက်။"])

s(21,"Acute Osteomyelitis — ပေါ်လာတဲ့အခါ ဘယ်လိုပုံလဲ", key=True,
  core="ပိုးက **မြန်မြန် စားတယ်** — ဒါကြောင့် အရိုးက **အနားသတ်မရှင်းဘဲ ပိုးစားသလို (moth-eaten)** ပျက်သွားတယ်။ ပတ်လည်မှာ အသားရောင်တယ်။",
  points=["**Soft tissue swelling** · **Moth-eaten destruction, poorly marginated** · **Metadiaphyseal** · **Solid periosteal reaction**",
          "🔴 **DDx: Ewing sarcoma** — slide က တမင် ရေးထားတာ။ **နှစ်ခုလုံး moth-eaten ပျက်စီးမှု၊ periosteal reaction၊ soft tissue mass ရှိလို့ ပုံချင်း တူတယ်**",
          "ခွဲတဲ့အချက် — **osteomyelitis မှာ ဖျားတယ်၊ သွေးဖြူဥတက်တယ်၊ periosteal reaction က solid**။ Ewing မှာ **interrupted**"])

s(22,"ခြေထောက် X-ray ၂ ဖက်", core="ခြေထောက် ၂ ဖက် X-ray။ **စာတန်း မပါဘူး။**")
s(23,"ခြေထောက် X-ray", core="ခြေထောက် X-ray ၂ ပုံ၊ ရက်စွဲတံဆိပ် ပါ။ **စာတန်း မပါဘူး။**")

s(24,"Chronic Osteomyelitis — ဝေါဟာရ ၄ လုံးရဲ့ ဆက်စပ်ပုံ", key=True,
  core="🔴 **ဇာတ်လမ်းတစ်ခုအနေနဲ့ မှတ်ပါ — ပိုးက အရိုးအပိုင်းတစ်ခုကို သွေးဖြတ်ပစ်လိုက်တယ် → အဲဒီအပိုင်း သေသွားတယ် (sequestrum) → ကိုယ်ခန္ဓာက ပတ်လည်မှာ အရိုးသစ်နဲ့ အိမ်ဆောက်ပေးတယ် (involucrum) → ပြည်တွေ ထွက်ဖို့ အပေါက်ဖောက်တယ် (cloaca)။**",
  points=["**Sequestrum** — **သေနေတဲ့ အရိုးအပိုင်း**။ သွေးမလာတော့လို့ **ပတ်ဝန်းကျင်ထက် ပိုဖြူနေတယ်**",
          "**Involucrum** — အဲဒီအသေကို **ဝိုင်းထားတဲ့ အရိုးသစ်ထူ**",
          "**Cloaca** — **ပြည်ထွက်တဲ့ အပေါက် (draining sinus)**",
          "**Brodie abscess** — အရိုးထဲက **အပြည်းအိတ် တစ်ခုတည်း**၊ ပတ်လည်မှာ sclerotic bone ဝိုင်းနေ။ **tibia မှာ အဖြစ်များဆုံး**",
          "X-ray မှာ ခြုံငုံပုံစံ — **ဖြူတာ (sclerosis) နဲ့ မည်းတာ (lysis) ရောနေ** + **cortex ထူလာ**"])

s(25,"Sequestrum · Involucrum · Cloaca — ဓာတ်မှန်ပေါ်မှာ",
  core="ရှေ့ slide ရဲ့ ဝေါဟာရ ၃ လုံးကို **မြှားအရောင်နဲ့ ခွဲပြထားတယ်** — exam မှာ ပုံပြပြီး နာမည်မေးတဲ့ ပုံစံ အတိအကျ။",
  points=["**အဝါမြှား = Sequestrum** · **အဖြူမြှား = Involucrum** · **အနီမြှား = Cloaca**"])

s(26,"Lodwick — အရိုးပျက်ပုံ ကြည့်ပြီး အနာမဲ့လား ကင်ဆာလား ခန့်မှန်းတာ", key=True,
  core="🔴 **ဒီ slide က deck တစ်ခုလုံးရဲ့ အရေးအကြီးဆုံး အတွေးပါ။ အဓိပ္ပာယ်က — အနားသတ် ရှင်းလေ အကျိတ်က နှေးလေ၊ နှေးလေ အနာမဲ့ဖြစ်နိုင်ခြေ များလေ။** ဘာကြောင့်လဲဆိုတော့ **နှေးရင် အရိုးက လိုက်မီပြီး နံရံ ဆောက်နိုင်လို့**။",
  points=["**Geographic** — အပေါက်ကြီး တစ်ခုတည်း၊ **ပုံဆွဲလို့ရလောက်အောင် အနားရှင်း** → **80% benign, 20% malignant**",
          "**Moth-eaten** — အပေါက်ကလေးများ ရောနေ၊ **အနားမရှင်း** → **80% malignant, 20% benign**",
          "**Permeative** — အသေးလေးတွေ ဖြာဝင်နေ၊ **အနားသတ် လုံးဝမရှိ** → **Almost always malignant**"])

s(27,"Geographic Bony Destruction",
  core="**အပေါက်ကြီး တစ်ခုတည်း၊ အနားသတ်ကို လက်ညှိုးထိုးပြလို့ရတယ်** — အရိုးက အချိန်ရလို့ ပတ်လည်မှာ နံရံ ဆောက်နိုင်ခဲ့တာ။",
  points=["စာတန်း — **80% benign, 20% malignant**"])

s(28,"Moth-Eaten Bony Destruction",
  core="**အပေါက်ကလေးတွေ အများကြီး ရောနေပြီး ဘယ်ကစပြီး ဘယ်မှာဆုံးလဲ မပြောနိုင်တော့ဘူး** — ပိုမြန်တဲ့ ဖြစ်စဉ်။",
  points=["စာတန်း — **80% malignant, 20% benign**။ **အနာမဲ့ 20% ထဲက အဓိကက osteomyelitis** (slide 21)"])

s(29,"Permeative Bony Destruction",
  core="**အပေါက်အသေးလေးတွေ အရိုးထဲ ဖြာဝင်နေပြီး အနားသတ် လုံးဝ မရှိတော့ဘူး** — အရိုးက လုံးဝ လိုက်မမီတော့လောက်အောင် မြန်တာ။",
  points=["စာတန်း — **Almost always malignant**"])

s(30,"Periosteal Reaction — Solid လား Interrupted လား", key=True,
  core="🔴 **သဘောတရားက slide 26 နဲ့ အတူတူပဲ — အချိန်။** **နှေးရင် periosteum က အရိုးသစ်ကို တစ်လွှာချင်း စုပြီး ခိုင်ခိုင် (solid) ဖွဲ့နိုင်တယ်။ မြန်ရင် အကျိတ်က သူ့ကို ဖောက်ထွက်လာလို့ အဖွဲ့က အပြတ်အတောက် (interrupted) ဖြစ်သွားတယ်။**",
  points=["**Solid type** — **Almost always benign**",
          "**Interrupted type** — **Sunray · Codman's triangle · Lamellation** — ၃ ခုလုံး ကင်ဆာဘက် ယိမ်းတယ်"])

s(31,"Sunray Periosteal Reaction",
  core="**အကျိတ်က periosteum ကို ဖောက်ထွက်ပြီး အရိုးကို မျဉ်းလိုက် ထုတ်နေတာ** — နေရောင်ခြည်လို အပြင်ကို ထောင်ထွက်နေတယ်။",
  points=["Slide 86 မှာ **osteosarcoma** ရဲ့ periosteal reaction စာရင်းမှာ ပထမ ပါတယ်၊ slide 91 မှာ **Ewing** မှာလည်း ပါတယ်"])

s(32,"Lamellated Periosteal Reaction",
  core="**အကျိတ်က အဆင့်လိုက် ကြီးလာပြီး periosteum က တစ်လွှာပြီးတစ်လွှာ တုံ့ပြန်နေလို့ ကြက်သွန်အခွံလို ထပ်နေတာ (onion-skin)**။",
  points=["Slide 91 မှာ Ewing sarcoma ရဲ့ အမှတ်အသားအဖြစ် **lamellation > 2 layers** လို့ တိကျစွာ ရေးထားတယ်"])

s(33,"Codman's Triangle",
  core="**အကျိတ်က periosteum ကို အလယ်ကနေ ဖောက်ထွက်သွားတော့ အနားနှစ်ဖက်မှာပဲ အရိုးသစ် ကျန်နေတယ်** — ဒါကြောင့် တြိဂံပုံစံ ဖြစ်သွားတာ။")

s(34,"Tumor Matrix — အကျိတ်က ဘာကို ထုတ်နေလဲ", key=True,
  core="🔴 **အကျိတ်ထဲမှာ ဖွဲ့စည်းနေတဲ့ အရာက X-ray ပေါ်မှာ ကိုယ်ပိုင်ပုံစံ ရှိတယ် — အဲဒီပုံစံကို ကြည့်ပြီး အကျိတ်က ဘယ်တစ်သျှူးက လာလဲ ခန့်မှန်းတာ။**",
  points=["**Osteoid matrix** (အရိုးထုတ်နေတာ) — **ivory လို ဒါမှမဟုတ် တိမ်လို (cloudlike) ထူထပ်တဲ့ အဖြူ**",
          "**Chondroid matrix** (အရိုးအကြေး ထုတ်နေတာ) — **stippling · punctate · flocculent · popcorn** ပုံစံ အစက်အပြောက်",
          "🔴 **'Popcorn' ဆိုတဲ့ စကားလုံး တွေ့ရင် cartilage ကို သတိရပါ**"])

s(35,"Border of the Lesion — အနားမှာ ဖြူစိုင် ရှိလား", key=True,
  core="🔴 **Slide 26 နဲ့ 30 ရဲ့ အတွေး အတူတူပဲ၊ အလွယ်ဆုံး ပုံစံနဲ့ ပြထားတာ — အရိုးက နံရံ ဆောက်နိုင်ခဲ့လား?**",
  points=["**Sclerotic border ရှိ** → အရိုးက လိုက်မီခဲ့တယ် → **slow growth · benign**",
          "**Sclerotic border မရှိ** → လိုက်မမီဘူး → **rapid growth · malignant**"])

s(36,"Ahlbäck — ဒူး OA ကို ဘယ်လို အဆင့်ခွဲလဲ", key=True,
  core="**Ahlbäck က အရာ ၂ ခုကိုပဲ တိုင်းတယ် — (၁) အဆစ်ကြားလမ်း ကျန်သေးလား (၂) အရိုးကိုယ်တိုင် ပွတ်ပြီး ဘယ်လောက် ကုန်သွားပြီလဲ (attrition)**။",
  points=["**grade 1** — အဆစ်ကြား ကျဉ်း (**3 mm ထက်နည်း**)","**grade 2** — အဆစ်ကြား **လုံးဝ ပျောက်**",
          "**grade 3** — အရိုး အနည်းငယ် ကုန် (**0–5 mm**)","**grade 4** — အလယ်အလတ် (**5–10 mm**)",
          "**grade 5** — ပြင်းထန် (**10 mm ကျော်**)",
          "🔴 **Slide 55 ရဲ့ Kellgren–Lawrence က osteophyte (အရိုးဖု) ကိုပါ တွက်တယ် — ဒါက ဒီနှစ်ခုရဲ့ ခွဲခြားချက်**"])

s(37,"ဒူး OA — အဆစ်ကြားလမ်းကို မြှားနဲ့ ညွှန်ထားတာ",
  core="OA ရဲ့ အခြေခံအမှတ်အသားက **အဆစ်ကြားလမ်း ကျဉ်းသွားတာ** — cartilage ပါးသွားလို့ အရိုးချင်း နီးလာတာ။ **စာတန်း မပါပေမယ့်** မြှားက အဲဒီနေရာကို ညွှန်ထားတယ်။",
  points=["(A) မြှားက **medial (အတွင်းဘက်)** အဆစ်ကြားကို ညွှန်ထား · (B) အနီးကပ် ချဲ့ပုံ"])

s(38,"ဘာကြောင့် ဒူးကို မတ်တပ်ရပ်ပြီး ရိုက်ရလဲ", key=True,
  core="🔴 **လှဲပြီးရိုက်ရင် ကိုယ်အလေးချိန် မတင်ဘူး — ပျက်နေတဲ့ cartilage က ပြန်ပွင့်သွားလို့ အဆစ်ကြားက ပုံမှန်လို မြင်ရတယ်။ မတ်တပ်ရပ်ပြီး ရိုက်မှ တကယ်ဘယ်လောက် ကျဉ်းနေလဲ ပေါ်လာတယ်။**",
  points=["ဘယ်ဘက်ပုံ — အဆစ်ကြား ဖွင့်နေ · ညာဘက်ပုံ — မြှားတွေက **ကျဉ်းနေတာ** ကို ညွှန်ပြထား"])

s(39,"Hip — အဆစ်ပြောင်းလဲမှုကို မြှားနဲ့ ညွှန်ထားတာ",
  core="ခေါင်းစဉ် **Hip** ပဲ ရှိပြီး **စာတန်း မပါဘူး**။ မြှားနဲ့ arrowhead တွေက အဆစ်အနားနဲ့ femoral head ဒေသကို ညွှန်ထားတယ်။",
  points=["အဖြူမြှား ၂ ခု · အနက် arrowhead ၃ ခု · အဖြူ arrowhead ၂ ခု နဲ့ အောက်မှာ မြှားတစ်ခု"])

s(40,"Hands and Wrists — အရိုးအနား စားနေတာကို ညွှန်ထားတာ",
  core="ခေါင်းစဉ်ပဲ ရှိပြီး **စာတန်း မပါဘူး**။ မြှားက **ulna ဘက်အစွန်းမှာ အရိုးအနား စားနေတဲ့နေရာ (erosion ပုံစံ)** ကို ညွှန်ထားတယ်။",
  points=["အဆစ်ရောဂါတွေမှာ **အရိုးကို စားတာ (erosion) နဲ့ အရိုးကို ဆောက်တာ (osteophyte)** နှစ်မျိုး ရှိတယ် — ဒီပုံက စားနေတဲ့ဘက်"])

s(41,"Charcot's Joint — အာရုံမရှိတော့လို့ ပျက်သွားတဲ့ အဆစ်", key=True,
  core="🔴 **ဇာတ်လမ်းက — အာရုံခံစားမှု ဆုံးရှုံး → နာတာ မသိတော့ → ဆက်သုံး → အရိုးကလေးတွေ ထပ်ခါထပ်ခါ ကျိုး → အဆစ်က လုံးဝ ပုံပျက်သွားတယ်။** နာမှ ရပ်တာ၊ မနာရင် မရပ်ဘူး။",
  points=["**Impaired sensation** → **Repeated trauma** → **Microfracture** → **Severe disorganization**",
          "Slide 43 မှာ **Diabetes** လို့ ပါတယ် — အာရုံကြောပျက်တဲ့ အကြောင်းရင်း"])

s(42,"ဒူး နှစ်ဖက် X-ray", core="ဒူးနှစ်ဖက် X-ray တစ်ပုံ။ **စာတန်း မပါဘူး။**")

s(43,"Charcot's Joint — X-ray မှာ ဘာတွေ့လဲ", key=True,
  core="အဆစ်က **ပျက်ပြီး အပိုင်းအစတွေ ကျဲနေတယ်**။ 🔴 **ဒါပေမယ့် ဒီ slide ရဲ့ အရေးအကြီးဆုံး စာလုံးက 'No osteoporosis' ပါ** — ပိုးဝင်တာနဲ့ rheumatoid မှာ အရိုးပွတယ်၊ **Charcot မှာ မပွဘူး**။ ဒါက ခွဲခြားပေးတဲ့ အချက်။",
  points=["**Destruction** (အဆစ်ပျက်) · **Debris** (အရိုးအပိုင်းအစ ကျဲ) · **Diabetes** (အကြောင်းရင်း)",
          "**Soft tissue edema and swelling**",
          "🔴 **No osteoporosis**"])

s(44,"Ultrasound — Knee Osteoarthritis",
  core="US က **X-ray မပြနိုင်တာကို ပြတယ်** — အဆစ်ထဲက အရည် နဲ့ cartilage ထုထည်။ ဒါပေမယ့် **အရိုးအတွင်းပိုင်းကို မမြင်ရဘူး**။",
  points=["အညွှန်း — **F (femur) · T (tibia) · M (meniscus) · P (patella)**"])

s(45,"TUMOURS — အရိုးအကျိတ် ဖတ်တဲ့ checklist ၇ ဆင့်", key=True,
  core="🔴 **ပုံတစ်ပုံတွေ့တိုင်း ဒီအစဉ်အတိုင်း မေးပါ — ၅ ခု ဖြေပြီးရင် အနာမဲ့လား ကင်ဆာလား သင် သိနေပြီ။** ကျန်တာက အသက်နဲ့ နေရာပဲ။",
  points=["1. **Pattern of bony destruction** — geographic / moth-eaten / permeative? (slide 26)",
          "2. **Periosteal reaction** — solid လား interrupted လား? (slide 30)",
          "3. **Tumor matrix** — osteoid လား chondroid လား? (slide 34)",
          "4. **Border** — sclerotic border ရှိလား? (slide 35)",
          "5. **Shape** — အရိုးကို ဖောင်းစေသလား (expansile)?",
          "6–7. **Common bone diseases** နဲ့ **common joint diseases**"],
  trap=["Slide အစီအစဉ် — ဒီ outline က **slide 45 မှာမှ ပေါ်ပေမယ့် သူပြောတဲ့ အကြောင်းအရာတွေက slide 26 ကတည်းက စပြီးသား**။ ဆရာက ရှေ့နောက် ပြန်လှန်ထားတာ။"])

s(46,"Joint Disease", core="ခေါင်းစဉ်ကဒ်။ နောက်မှာ အဆစ်ရောဂါ ၄ မျိုး လာမယ် — septic · rheumatoid · osteoarthritis · Charcot။")

s(47,"Septic Arthritis — အဆစ် ဘယ်နှစ်ခု ပါလဲ", key=True,
  core="🔴 **ပိုးက သွေးကနေ အဆစ်တစ်ခုထဲ ကျလာတာ ဖြစ်လို့ အဆစ် တစ်ခုတည်း၊ တစ်ဖက်တည်း ဖြစ်တယ်။** ဒါက rheumatoid (အများကြီး၊ နှစ်ဖက်) နဲ့ ခွဲတဲ့ အချက် တစ်ခုတည်း။",
  points=["**One joint · Unilateral involvement** — ဒီနှစ်ချက်က အဓိက",
          "**Narrowing joint space** — ပိုးက cartilage ကို ဖျက်လို့",
          "**Peri-articular bony destruction and soft tissue swelling**",
          "Clinical — **painful and swelling joint**"])

s(48,"Pelvis X-ray — အပေါက်များစွာ",
  core="**ခေါင်းစဉ်ရော စာတန်းရော မပါဘူး။** မြင်ရတာ — တင်ပါးရိုးနှစ်ဖက်နဲ့ sacrum မှာ **အမည်းကွက် (lytic) အများအပြား** ကျဲနေတယ်။",
  points=["ဒီ **'အပေါက်များစွာ' ပုံစံ** က နောက်ပိုင်းမှာ ပြန်ပါလာမယ် — slide 99 (multiple myeloma) နဲ့ slide 104 (lytic metastasis)"])

s(49,"Rheumatoid Arthritis — အဆစ်များစွာ၊ နှစ်ဖက် ချိုးညီ", key=True,
  core="🔴 **RA က ကိုယ်ခံအားစနစ်က synovium ကို တိုက်တာ ဖြစ်လို့ synovium ရှိတဲ့ အဆစ်အားလုံးမှာ တစ်ပြိုင်တည်း ဖြစ်တယ် — ဒါကြောင့် အဆစ်များစွာ၊ နှစ်ဖက် အချိုးညီ (symmetrical) ဖြစ်တာ။**",
  points=["**Multiple joints · Bilateral, symmetrical involvement**",
          "**Early stage** — အဆစ်ပတ်လည် **အသားရောင်** + အဆစ်ပတ်လည် **osteoporosis** + အဆစ်ကြား **ကျဉ်း**",
          "**Late stage** — **arthrosis နဲ့ deformities** (ပုံပျက်သွားတာ)",
          "🔴 **RA မှာ osteoporosis ရှိတယ် — OA မှာ မရှိဘူး။** ဒါက အခိုင်မာဆုံး ခွဲခြားချက်",
          "**RA က အဆစ်ကြားကို တစ်ပြေးညီ ကျဉ်းစေတယ် · OA က တစ်ဖက်တည်း ကျဉ်းစေတယ်**"])

s(50,"လက်နှစ်ဖက် X-ray",
  core="**စာတန်း မပါဘူး။** လက်နှစ်ဖက်ကို တစ်ပုံထဲမှာ ရိုက်ထားတာက အကြောင်းရှိတယ် — **RA ကို နှစ်ဖက် ယှဉ်ကြည့်မှ ချိုးညီမညီ သိလို့**။")

s(51,"လက် X-ray ၄ ပုံ — ပုံပျက်နေတဲ့ အဆင့်",
  core="**စာတန်း မပါဘူး။** မြင်ရတာ — အဆစ်တွေ ပျက်ပြီး **လက်ချောင်းတွေ တစ်ဖက်ကို ယိမ်းနေတယ်**။ ဒါက slide 49 ရဲ့ **late stage deformities** ကို ပုံနဲ့ ပြတာ။")

s(52,"Osteoarthritis — ယိုယွင်းတာ၊ ရောင်တာ မဟုတ်ဘူး", key=True,
  core="🔴 **OA က 'ပွန်းစားမှု' ရောဂါ — ကိုယ်ခံအားက တိုက်တာ မဟုတ်ဘူး (ဒါက RA)။** ဒါကြောင့် **ကိုယ်အလေးချိန် တင်ရတဲ့ အဆစ်တွေမှာ အဖြစ်များပြီး အန္တရာယ်အချက်တွေထဲမှာ အဝလွန်တာ ပါတာ**။",
  points=["ပျက်တဲ့ အစိတ်အပိုင်းများ — **bones · cartilage · menisci · ligaments · synovial tissue**",
          "အန္တရာယ်အချက် — **genetics · race and ethnicity · diet · obesity · age · gender**",
          "**Primary** = အကြောင်းရင်း **ရှာမတွေ့** · **Secondary** = အကြောင်းရင်း **သိရတယ်** (slide 53 က စာရင်း)"])

s(53,"Secondary OA — အကြောင်းရင်း ၅ အုပ်စု",
  core="**အဆစ်ကို ကြိုပြီး ပျက်စေတဲ့ အရာ တစ်ခုခု ရှိနေတာ** — ဒဏ်ရာလား၊ ဓာတ်စုလား၊ ဟော်မုန်းလား၊ ကျောက်တုံးလား၊ တခြားအဆစ်ရောဂါလား။",
  points=["**Trauma** — acute · chronic repetitive",
          "**Systemic metabolic** (ဓာတ်စုနေတာ) — **Hemochromatosis · Wilson's disease · Ochronosis**",
          "**Endocrine** (ဟော်မုန်း) — **Acromegaly · Hypothyroidism · Hyperparathyroidism · Diabetes mellitus**",
          "**Crystal deposition** (ကျောက်စေ့) — **CPPD · Gout**",
          "**Other** — **Rheumatoid arthritis · Paget's disease · Bone/joint dysplasias**"])

s(54,"Primary OA — ဘယ်သူ့မှာ၊ ဘယ်အဆစ်မှာ", key=True,
  core="**Primary OA မှာ ကိုက်တဲ့ အဆစ်တွေက ပုံသေ ရှိတယ်** — ဒါကြောင့် 'typical distribution' လို့ ခေါ်တာ။ အဲဒီစာရင်းနဲ့ မကိုက်ရင် secondary ဖြစ်နိုင်ချေ စဉ်းစားရမယ်။",
  points=["**more common in women than men** · **strong genetic predisposition**",
          "ကိုက်တဲ့ အဆစ်များ — **hands · thumb bases · hips · knees · foot ရဲ့ first metatarsophalangeal joint**"])

s(55,"Kellgren and Lawrence — OA ကို grade 0–4", key=True,
  core="**Ahlbäck (slide 36) က အဆစ်ကြားကိုပဲ တိုင်းပေမယ့် Kellgren–Lawrence က osteophyte (အရိုးဖု) ကို ဗဟိုထားတယ်** — grade တက်တာက **osteophyte ရှိမရှိ → သေချာလား → များလား → ကြီးလား** အတိုင်း တက်သွားတာ။",
  points=["**grade 0** — ဘာမှ မရှိ","**grade 1** — **doubtful** JSN နဲ့ **possible** osteophytic lipping",
          "**grade 2** — **definite osteophytes**၊ JSN ဖြစ်နိုင် (anteroposterior weight-bearing film မှာ)",
          "**grade 3** — **multiple osteophytes · definite JSN · sclerosis** · bony deformity ဖြစ်နိုင်",
          "**grade 4** — **large osteophytes · marked JSN · severe sclerosis · definite bony deformity**"])

s(56,"Sclerotic နဲ့ Non-sclerotic Border — ပုံနဲ့ ယှဉ်ပြတာ",
  core="Slide 35 ရဲ့ စည်းမျဉ်းကို **ဖလင် ၂ ပုံပေါ်မှာ တင်ပြထားတာ** — ဘယ်ဘက်မှာ အနားက ရှင်းနေပြီး ညာဘက်မှာ အနားက ပျောက်နေတယ်။")

s(57,"Expansile နဲ့ Non-expansile Lesion",
  core="**Expansile = အကျိတ်က အရိုးကို အပြင်ကို ဖောင်းတက်စေတာ** — အရိုးက ချက်ချင်း မပျက်ဘဲ လိုက်ဖောင်းပေးနိုင်တယ် ဆိုတာ **နှေးတယ်** ဆိုတာ ပြောနေတာ။ ဒါက slide 45 checklist ရဲ့ ၅ ချက်မြောက် (shape)။")

s(58,"ဥပမာ — benign",
  core="ဘေးက စာရင်း ၄ ခုက **slide 45 checklist ရဲ့ ပထမ ၄ ချက်** ပါ။ ဆရာက ပုံပြပြီး **တစ်ချက်ချင်း လိုက်ဖြေခိုင်းနေတာ** — အဖြေက **benign**။",
  points=["**Location · Bony dstruction · Periosteal reaction · Tumor matrix**"])

s(59,"ဥပမာ — MALIGNANT",
  core="စာရင်း အတူတူ၊ ပုံ ပြောင်းသွားတယ် — အဖြေက **MALIGNANT**။ ၄ ချက်ကို လိုက်ဖြေပြီး နှိုင်းယှဉ်ကြည့်ပါ။",
  points=["**Location · Bony dstruction · Periosteal reaction · Tumor matrix**"])

s(60,"ဥပမာ — MALIGNANT (နောက်တစ်ခု)",
  core="အဖြေက **MALIGNANT** — ဒီတစ်ခါ tubular bone မဟုတ်ဘဲ တင်ပါး/ပေါင်ရိုး ဒေသမှာ။")

s(61,"ဥပမာ — BENIGN",
  core="အဖြေက **BENIGN** — ၄ ချက် လိုက်ဖြေကြည့်ပါ၊ ဘာကြောင့် benign လဲ။")

s(62,"ဥပမာ — BENIGN ?",
  core="🔴 **ဒီတစ်ခုမှာ ဆရာက အဖြေကို မေးခွန်းနဲ့ ချန်ထားတယ် — 'BENIGN ?'** ရှေ့က ဥပမာတွေထက် ပိုခက်တာကို တမင် ရွေးထားတာ။")

s(63,"Benign Bone Lesions — စာရင်း", key=True,
  core="နောက် slide တွေမှာ တစ်ခုချင်းစီကို **အသက် နဲ့ နေရာ** နဲ့ ရှင်းပြတော့မယ် — **အဲဒီနှစ်ခုက အနာမဲ့အကျိတ်တွေကို ခွဲတဲ့ အဓိက နည်းလမ်း** ဖြစ်တယ်။",
  points=["**Simple bone cyst · Giant cell tumor · Chondroblastoma · Enchodroma · Osteochodroma · Osteoma · Osteoid osteoma · Fibrous dysplasia**"])

s(64,"Simple Bone Cyst — နေရာက အဖြေကို ပြောပြတယ်", key=True,
  core="🔴 **Slide ကိုယ်တိုင်က 'Location is a key' လို့ ရေးထားတယ်** — ဒါက တစ်ခုတည်းသော အရေးကြီးဆုံး အချက်။ **ကလေး/လူငယ်ရဲ့ လက်မောင်းရိုးအပေါ်ပိုင်း အလယ်တည့်တည့်မှာ အပေါက်တစ်ခု** တွေ့ရင် ဒါက ပထမဆုံး စဉ်းစားရမယ့်ဟာ။",
  points=["**Common in 1st and 2nd decades** — အသက် ၂၀ အောက်",
          "**Central proximal metaphyseal humerus — 50%** (အဖြစ်အများဆုံး)",
          "**Proximal femur — 20%**"])

s(65,"Simple Bone Cyst — X-ray မှာ ဘယ်လိုပုံလဲ", key=True,
  core="checklist နဲ့ တိုက်ကြည့်ပါ — **geographic (အနားရှင်း) + fine sclerotic border (နံရံပါးပါး ရှိ) + central (အလယ်တည့်တည့်)**။ ဒီ ၃ ချက်က **နှေးတယ်၊ အနာမဲ့တယ်** ဆိုတာ ပြောနေတယ်။",
  points=["**Expansile, geographic bony destruction** · **Central location** · **Fine sclerotic border**",
          "**Central** ဆိုတာ **eccentric (တစ်ဖက်စောင်း) မဟုတ်ဘူး** — GCT (slide 69) နဲ့ ခွဲတဲ့ အချက်"])

s(66,"Simple Bone Cyst — Periosteal Reaction ဘယ်တော့ ပေါ်လဲ",
  core="**Cyst ကိုယ်တိုင်က periosteal reaction မဖြစ်စေဘူး (နှေးလို့)။ ကျိုးသွားမှ ဖြစ်တာ** — ဒါကြောင့် slide က 'after pathologic fracture' လို့ တိကျစွာ ရေးထားတာ။",
  points=["**Periosteal reaction can be seen after pathologic fracture**"])

s(67,"Giant Cell Tumor — အသက်နဲ့ growth plate ပိတ်ပြီးမှ", key=True,
  core="🔴 **GCT က growth plate ပိတ်ပြီးမှ (epiphyseal fusion ပြီးမှ) ဖြစ်တယ်** — ဒါကြောင့် **အသက် 20–40**။ ပြီးတော့ **metaphysis ကနေ စပြီး အဆစ်ဘက်ကို တိုးသွားတယ်** — ဒါက အသက် ၂၀ အောက် cyst တွေနဲ့ ခွဲတဲ့ အချက်။",
  points=["**Most common in 20–40 years** · **Almost always after epiphyseal fusion**",
          "**Site of origin is metaphysis; usually extends to subarticular region** (အဆစ်အောက်နား အထိ)"])

s(68,"Giant Cell Tumor — X-ray မှာ ဘယ်လိုပုံလဲ", key=True,
  core="checklist နဲ့ တိုက်ပါ — **geographic ဖြစ်ပေမယ့် non-sclerotic margin**။ 🔴 **အနားရှင်းပေမယ့် နံရံ မဆောက်နိုင်တာက GCT က benign တွေထဲမှာ ပိုတက်ကြွတယ် ဆိုတာ ပြောနေတာ**။",
  points=["**Geographic bony destruction** · **Non Sclerotic margin** · **Soap bubble appearance** (ဆပ်ပြာပူဖောင်းလို အကန့်ကလေးများ)"])

s(69,"Giant Cell Tumor — 3E Sign", key=True,
  core="🔴 **E သုံးလုံးက GCT ရဲ့ တည်နေရာကို အပြည့်အစုံ ဖော်ပြတာ — အရိုးကို ဖောင်းစေတယ် · အလယ်မှာ မဟုတ်ဘဲ တစ်ဖက်စောင်း · အဆစ်ဘက် (epiphysis) ကို ကျော်ဝင်တယ်။**",
  points=["**E**xpansion of cortex · **E**ccentric location · **E**piphysis extension",
          "**Eccentric** က slide 65 ရဲ့ simple bone cyst ရဲ့ **central** နဲ့ တိုက်ရိုက် ဆန့်ကျင်ဘက်"])

s(70,"Chondroblastoma",
  core="checklist နဲ့ တိုက်ပါ — **geographic + sclerotic margin** ဆိုတာ **နှေးတယ်၊ အနာမဲ့**။ ပြီးတော့ **cartilage matrix ပါတယ်** ဆိုတာ **အရိုးအကြေးက လာတဲ့ အကျိတ်** ဆိုတာ ပြောနေတယ်။",
  points=["**Geographic bony destruction · Sclerotic margin · Cartilage matrix (50%)**"])

s(71,"Enchondroma", key=True,
  core="**'Chondro' ပါတဲ့ အကျိတ်အားလုံး cartilage က လာတယ်** — ဒါကြောင့် slide ရဲ့ နောက်ဆုံးအချက်က **chondroid matrix**။ ကျန်တဲ့အချက်တွေက အနာမဲ့ဘက် ညွှန်နေတယ် (geographic + sclerotic border)။",
  points=["**Geographic bony destruction · Expansile · Central metaphyseal location · Sclerotic border · Most have chondroid matrix**"])

s(72,"အရိုး X-ray ၂ ပုံ",
  core="**စာတန်း မပါဘူး။** မြင်ရတာ — အရိုးထဲမှာ **အဖြူ အစက်အပြောက်တွေ** ရှိနေတယ်။ ဒါက slide 34 ရဲ့ **chondroid matrix** ပုံစံနဲ့ တူတယ်။")

s(73,"Osteochondroma — အရိုးက အရိုးကနေ ပေါက်ထွက်နေတာ", key=True,
  core="🔴 **Osteochondroma ရဲ့ သတ်မှတ်ချက်က — အထဲက marrow, cortex, periosteum ၃ ခုလုံး မူရင်းအရိုးနဲ့ တစ်ဆက်တည်း ဖြစ်နေရမယ်။** ဒါက သူ့ကို တခြားအကျိတ်တွေနဲ့ ခွဲတဲ့ အချက်။ ထိပ်မှာ **cartilage ဦးထုပ် (cap)** ရှိတယ်။",
  points=["**Marrow, cortex နဲ့ periosteal က underlying bone ကနေ တစ်ဆက်တည်း extending ဖြစ်နေတယ်**",
          "**Cartilaginous cap ± chondroid matrix**",
          "🔴 **CT/MRI မှာ cap က 1 cm ကျော်နေရင် သံသယ ဖြစ်ရမယ်** — slide က 'suspected' လို့ ရေးထားတာ အဲဒါကို ဆိုလိုတာ"])

s(74,"Osteoma — အရိုးအပေါ်မှာ အရိုးထပ်တက်နေတာ",
  core="**Hamartoma ဆိုတာ — ပုံမှန်တစ်သျှူးပဲ ဖြစ်ပေမယ့် ပုံမှန်မဟုတ်တဲ့ ပမာဏနဲ့ ကြီးထွားနေတာ**။ ဒါကြောင့် အရိုးက အရိုးမျက်နှာပြင်ပေါ်မှာ ထပ်တက်လာတာ။",
  points=["**Harmatoma of the bone** · **abnormal bone proliferation on an osseous surface**",
          "အဖြစ်များတဲ့နေရာ — **PNS (နှာခေါင်းဘေးအခေါင်း) နဲ့ calvarium (ဦးခေါင်းခွံ)**"])

s(75,"Osteoma — X-ray မှာ ဘယ်လိုပုံလဲ",
  core="**အရိုးမာမာ ဖြစ်နေလို့ cortex လိုပဲ ဖြူထူတယ်**၊ **အပြင်ကို ထောင်ထွက်နေတယ်**၊ **အသားကို မထိဘူး** — ၃ ချက်စလုံးက **အနာမဲ့** ဆိုတာ ပြောနေတာ။",
  points=["**Dense calcification like cortex or compact bone** · **Projection from bone surface** · **No soft tissue involvement**"])

s(76,"Osteoid Osteoma — ညဘက်နာပြီး aspirin နဲ့ ပျောက်တာ", key=True,
  core="🔴 **ဒီ slide ရဲ့ အရေးအကြီးဆုံးက ရောဂါလက္ခဏာပါ — ညဘက် ပိုနာပြီး aspirin နဲ့ ပျောက်တယ်။ ဒီအချက် ၂ ခုတွဲလာရင် osteoid osteoma ပဲ။** အလယ်က အသေးလေး (nidus) က ရောဂါရဲ့ ဇာစ်မြစ်။",
  points=["**Aching pain and worse at night** · **Relieved by aspirin**",
          "**Small lytic lesion with nidus** · **Nidus is less than 2 cm**",
          "နေရာ — **neck femur · diaphysis femur · diaphysis tibia · posterior element of spine**"])

s(77,"Osteoid Osteoma — Nidus ကို ဘာနဲ့ ရှာလဲ", key=True,
  core="🔴 **ပြဿနာက — nidus က အလွန်သေး (90% က 1 cm အောက်) ပြီး ပတ်လည်မှာ အရိုးက ထူထူဖြူနေလို့ X-ray မှာ ပျောက်နေတတ်တယ်။ ဒါကြောင့် slide က 'CT localization is most helpful' လို့ ရေးထားတာ** — ကုသဖို့ nidus ရဲ့ နေရာ အတိအကျ လိုလို့။",
  points=["**90% of nidus less than 1 cm**",
          "**Nidus က lucent (မည်း) ဖြစ်နိုင် sclerotic (ဖြူ) ဖြစ်နိုင် — အထဲက osteoid ဘယ်လောက် ထုံးတက်လဲ ပေါ်မူတည်တယ်**",
          "**Prominent surrounding sclerotic reactive bone formation** — ပတ်လည်က အရိုးက ပြင်းပြင်းထန်ထန် တုံ့ပြန်နေတာ"])

s(78,"ခြေသလုံးရိုး X-ray ၂ ပုံ", core="Tibia/fibula X-ray ၂ ပုံ။ **စာတန်း မပါဘူး။**")
s(79,"တင်ပါး X-ray နဲ့ CT", core="Pelvis X-ray နဲ့ CT တွဲထား။ **စာတန်း မပါဘူး။** CT က nidus ရှာတဲ့ ပုံစံ ဖြစ်ဖွယ်ရှိတယ် (slide 77)။")
s(80,"osteoid osteoma — ပေါင်ရိုး X-ray နဲ့ CT",
  core="ပုံပေါ်မှာ **osteoid osteoma** လို့ ရေးထားတယ်။ CT ပုံမှာ **အလယ်က အစက်ကလေး (nidus)** နဲ့ ပတ်လည်က အရိုးထူနေတာကို မြင်ရတယ် — slide 77 ရဲ့ 'CT localization' ကို လက်တွေ့ပြတာ။")

s(81,"ရင်ဘတ် X-ray နဲ့ နံရိုး အနီးကပ်ပုံ", core="CXR တစ်ပုံနဲ့ နံရိုး ချဲ့ပုံ။ **စာတန်း မပါဘူး။**")
s(82,"လက်မောင်းရိုးအပေါ်ပိုင်း X-ray ၂ ပုံ", core="Proximal humerus X-ray ၂ ပုံ။ **စာတန်း မပါဘူး။**")

s(83,"Malignant Bone Lesions — Primary နဲ့ Secondary", key=True,
  core="🔴 **ခွဲခြားချက်က — အရိုးကနေ ကိုယ်တိုင်ဖြစ်တာလား (primary)၊ တခြားကနေ ပျံ့လာတာလား (secondary)။** လက်တွေ့မှာ **secondary (metastasis) က primary ထက် အများကြီး ပိုများတယ်**။",
  points=["**Primary** — **Osteosarcoma · Ewing's sarcoma · Chondrosarcoma · Multiple myeloma**",
          "**Secondary** — **Lytic type** (အရိုးစားတာ) · **Blastic type** (အရိုးထူတာ)"])

s(84,"Osteosarcoma — အသက်နဲ့ နေရာ", key=True,
  core="🔴 **ဒီ slide ရဲ့ နံပါတ်တွေက MCQ မှာ တိုက်ရိုက်မေးတယ်။** အဓိကက — **ဆယ်ကျော်သက်၊ ယောက်ျားလေး၊ ဒူးနား၊ metaphysis**။ ဘာလို့ ဒူးနားလဲ ဆိုတော့ **အဲဒီနားက အရိုးအမြန်ဆုံး ကြီးထွားတဲ့ နေရာ** ဖြစ်လို့။",
  points=["**Conventional OGS is the most common type** · **10–25 yrs, M:F = 4:1**",
          "**80% around knees** · **90% metaphyseal origin** · **75% extend to epiphysis**"])

s(85,"Osteosarcoma — Clinical",
  core="**နာတဲ့ အလုံး** — အကျိတ်က မြန်မြန်ကြီးလို့ periosteum ကို ဆန့်တင်းစေလို့ နာတာ။ ဘေးက ဓာတ်ပုံမှာ **ဒူးတစ်ဖက်တည်း သိသိသာသာ ဖောင်းနေတာ** မြင်ရတယ်။",
  points=["**Highly aggressive · Painful mass · Childhood and adolescents, male · 80% around knee**"])

s(86,"Osteosarcoma — X-ray မှာ ဘယ်လိုပုံလဲ", key=True,
  core="checklist နဲ့ တိုက်ပါ — **အနားသတ် မရှိ (no definite border)** = မြန်တယ် · **cortex ဖောက်ထွက်ပြီး soft tissue mass** = ကျော်ထွက်ပြီ · **osteoid matrix** = အရိုးထုတ်နေတယ် · **periosteal reaction က interrupted**။ **၄ ချက်လုံး ကင်ဆာဘက်ကို ညွှန်နေတယ်**။",
  points=["**No definite border · Cortical breakthrough with soft tissue mass · Osteoid matrix**",
          "**Periosteal reaction — 1. Sunburst or sunray · 2. Codman's triangle · 3. Lamellation (rare)**"])

s(87,"osteosarcoma — ပေါင်ရိုး X-ray ၂ ပုံ",
  core="ပုံပေါ်မှာ **osteosarcoma** လို့ ရေးထားတယ်။ ပေါင်ရိုးအောက်ပိုင်း (ဒူးနား) မှာ **အဖြူထူထပ်တဲ့ အလုံးကြီး** — slide 86 ရဲ့ osteoid matrix ကို လက်တွေ့ပြတာ။")

s(88,"ဒူး X-ray ၂ ပုံ", core="ဒူး X-ray ၂ ပုံ။ **စာတန်း မပါဘူး။**")
s(89,"ခြေချင်းဝတ် X-ray ၂ ပုံ", core="Ankle X-ray ၂ ပုံ။ **စာတန်း မပါဘူး။**")

s(90,"Ewing's Sarcoma — အသက်နဲ့ နေရာ (OGS နဲ့ ယှဉ်ပါ)", key=True,
  core="🔴 **Ewing ကို OGS နဲ့ ယှဉ်ပြီး မှတ်ပါ — Ewing က ပိုငယ်တဲ့ကလေး (1st decade)၊ အရိုးရဲ့ အလယ်တံ (diaphysis)။ OGS က ဆယ်ကျော်သက်၊ အရိုးရဲ့ လည်တံ (metaphysis)။**",
  points=["**Most common primary malignant bone tumor in the 1st decade of life**",
          "**Tubular bone in children** · **Flat and axial bone in adolescences and adult** (အသက်ကြီးလာရင် နေရာ ပြောင်းတယ်)",
          "**Central and diaphyseal or metadiaphyseal**"])

s(91,"Ewing Sarcoma — Clinical နဲ့ X-ray", key=True,
  core="**Ewing က အလွန်မြန်လို့ အရိုးက လုံးဝ လိုက်မမီဘူး** — ဒါကြောင့် **moth-eaten/permeative** ပျက်စီးမှုနဲ့ **interrupted periosteal reaction ၃ မျိုးလုံး** ဖြစ်တာ။",
  points=["**Painful mass · Childhood (1–10 yrs), M : F = 1:1 · Diaphysis of long bone**",
          "**Moth-eaten and permeative bony destructions with soft tissue mass**",
          "**Interrupted periosteal reaction — Lamellation > 2 layers · Sunray · Codman's triangle**"])

s(92,"Ewing's Sarcoma — Differential Diagnosis", key=True,
  core="🔴 **ဒီ ၃ ခုက ပုံချင်း တူလို့ ရောတတ်တာ — အားလုံးက permeative ပျက်စီးမှု ဖြစ်စေတယ်။ ဒါကြောင့် ပုံတစ်ခုတည်းနဲ့ မဆုံးဖြတ်ဘဲ biopsy လိုတာ။**",
  points=["1. **OGS** — အသက်ကြီးတယ်၊ metaphysis မှာ၊ osteoid matrix ရှိ",
          "2. **Osteomyelitis** — ဖျားတယ် (slide 21 မှာလည်း Ewing ကို DDx အဖြစ် ပြန်ရေးထား)",
          "3. **Lymphoma and leukemia**"])

s(93,"အရိုး X-ray ၃ ပုံ", core="အရိုးရိုးတံ X-ray ၃ ပုံ။ **စာတန်း မပါဘူး။**")

s(94,"Chondrosarcoma — အသက်ကြီးမှ၊ ပြားတဲ့အရိုးမှာ", key=True,
  core="🔴 **အသက်နဲ့ ခွဲပါ — OGS/Ewing က ကလေးနဲ့ လူငယ်၊ chondrosarcoma က 40 ကျော်။** ပြီးတော့ **ပြားတဲ့အရိုးတွေ (scapula, pelvis) မှာ အဖြစ်များတာက သူ့ကို ခွဲတဲ့ နောက်ထပ် အချက်**။",
  points=["**Peak age > 40 years** · **M:F = 1:1**",
          "**Most common: flat bones (scapula, pelvic bone)** · **Tubular bone (femur)**"])

s(95,"Chondrosarcoma — X-ray",
  core="checklist နဲ့ တိုက်ပါ — **cortex ပျက်နေတယ်** = ကင်ဆာ · **chondroid matrix** = cartilage က လာတယ်။ **နာမည်ထဲက 'chondro' ကို ပုံထဲမှာ ပြန်တွေ့ရတာ**။",
  points=["**Bony destruction · Destroyed cortex · Chondroid matrix**"])

s(96,"တင်ပါး X-ray", core="Pelvis X-ray။ **စာတန်း မပါဘူး။** (Slide 94 က chondrosarcoma ရဲ့ နေရာအဖြစ် pelvis ကို ပြောထားတယ်။)")
s(97,"ပခုံး/လက်မောင်းရိုး X-ray", core="ပခုံးနဲ့ humerus အပေါ်ပိုင်း X-ray။ **စာတန်း မပါဘူး။**")

s(98,"Multiple Myeloma — plasma cell က အရိုးထဲမှာ", key=True,
  core="🔴 **MM က အရိုးအကျိတ် မဟုတ်ဘူး — marrow ထဲက plasma cell ကင်ဆာ ဖြစ်တယ်။ ဒါကြောင့် marrow များတဲ့ အရိုးတွေ (ကျောရိုး၊ နံရိုး၊ တင်ပါး၊ ဦးခေါင်းခွံ) မှာပဲ ဖြစ်တာ။**",
  points=["**Proliferation of malignant plasma cells** · တစ်နေရာတည်းဆိုရင် **\"Plasmacytoma\"**",
          "**Peak age > 60 yrs (rare in patient < 40)**",
          "**Most common location: vertebra, ribs, pelvis, or skull**",
          "🔴 **Usually not involve mandible and pedicle** — **ဒါက lytic metastasis နဲ့ ခွဲတဲ့ အချက်ပါ** (slide မှာ DDx လို့ တိုက်ရိုက် ရေးထား)"])

s(99,"Multiple Myeloma — X-ray", key=True,
  core="🔴 **အရေးအကြီးဆုံးက 'No reactive sclerosis' ပါ — အပေါက်တွေက အနားမှာ ဖြူစိုင် လုံးဝ မရှိဘူး၊ ထုတ်ချထားသလို သန့်သန့်လေး (punched-out)။** ပြီးတော့ အပေါက်တွေအပြင် **အရိုးတစ်ခုလုံးလည်း ပါးနေတယ်**။",
  points=["**Multiple small discrete lytic bony destructions** · **No reactive sclerosis** · **Generalized osteopenia**"])

s(100,"ဦးခေါင်းခွံ X-ray",
  core="**စာတန်း မပါဘူး။** ဦးခေါင်းခွံမှာ **အမည်းကွက် သေးသေးလေးများ** မြင်ရတယ် — slide 98 က MM ရဲ့ နေရာစာရင်းမှာ skull ပါတယ်၊ slide 99 က ပုံစံကို ပြောထားတယ်။")

s(101,"ပခုံး X-ray ၂ ပုံ", core="ပခုံး/humerus X-ray ၂ ပုံ။ **စာတန်း မပါဘူး။**")
s(102,"ကျောရိုးနဲ့ တင်ပါး X-ray ၃ ပုံ", core="Lumbar spine နဲ့ pelvis X-ray ၃ ပုံ။ **စာတန်း မပါဘူး။**")

s(103,"Secondary — Bone Metastasis", key=True,
  core="🔴 **အရေးအကြီးဆုံး စကားလုံးက 'History of Malignancy' ပါ** — အသက် ၄၀ ကျော်ပြီး ကင်ဆာ history ရှိတဲ့လူမှာ အရိုးအပေါက် တွေ့ရင် **primary အကျိတ် မဟုတ်ဘဲ metastasis ကို အရင်စဉ်းစားရမယ်**။",
  points=["**Bone metastasis — Lytic type · Blastic type**",
          "**History of Malignancy** · **Peak age 40 years**"])

s(104,"Osteolytic Bony Metastasis — MM နဲ့ ဘယ်လို ခွဲလဲ", key=True,
  core="🔴 **ပုံက multiple myeloma နဲ့ တူတယ် — အပေါက်များစွာ၊ sclerotic border မရှိ။ ဒါကြောင့် slide က DDx: MM လို့ ရေးထားတာ။** ခွဲတဲ့အချက်က slide 98 မှာ ရှိတယ် — **MM က mandible နဲ့ pedicle ကို ပုံမှန်အားဖြင့် မထိဘူး**။",
  points=["**Most common site — Skull, spine and long bones**",
          "**Lytic bone lesion without sclerosis border involving multiple bones**","**DDx: MM**"])

s(105,"Blastic Type — ဘယ်ကင်ဆာက အရိုးကို ထူစေလဲ", key=True,
  core="🔴 **အရိုးကို စားတာ မဟုတ်ဘဲ ဖြူထူစေတဲ့ metastasis။ ပထမဆုံး စဉ်းစားရမှာ prostate ကင်ဆာ။**",
  points=["**Common in cancer of prostate gland**",
          "အခြား — **Breast · Thyroid · Kidney · lung**",
          "**Blastic bone lesion with extensive sclerosis · Involving multiple bones**"])

C = {
  "title": "06 · MSK Radiology",
  "subtitle": "105 slides · fracture · infection · tumour · joint · MCQ core ideas",
  "abbrev": {
    "MSK": "Musculoskeletal", "OGS": "Osteosarcoma", "MM": "Multiple Myeloma",
    "OA": "Osteoarthritis", "RA": "Rheumatoid Arthritis", "GCT": "Giant Cell Tumour",
    "JSN": "Joint Space Narrowing", "DEXA": "Dual-Energy X-ray Absorptiometry",
    "PNS": "Paranasal Sinuses", "DR": "Digital Radiography",
    "PIPJ": "Proximal Interphalangeal Joint",
    "CPPD": "Calcium Pyrophosphate Deposition disease",
  },
  "top": [
    "**Lodwick — အနားသတ် ရှင်းလေ နှေးလေ အနာမဲ့လေ။ Geographic 80% benign · Moth-eaten 80% malignant · Permeative = malignant** (slide 26)",
    "**Periosteal reaction — Solid = နှေး = benign · Interrupted (sunray · Codman's · lamellation) = မြန် = malignant** (slide 30)",
    "**Sclerotic border ရှိ = benign · မရှိ = malignant** (slide 35) — Lodwick နဲ့ အတွေး အတူတူ",
    "**အကျိတ် ဖတ်တဲ့ checklist ၅ ချက် + အသက် + နေရာ** (slide 45)",
    "**Salter-Harris — ကျိုးကြောင်း plate ရဲ့ ဘယ်ဘက်ကို ထွက်လဲ။ SALTR** (slide 18)",
    "**Acute osteomyelitis — X-ray က ၁–၂ ပတ် နောက်ကျတယ်၊ MRI နဲ့ စောစောရှာ။ DDx Ewing** (slide 20, 21)",
    "**Chronic — sequestrum (အရိုးသေ) · involucrum (အိမ်) · cloaca (တံခါး) · Brodie abscess (tibia)** (slide 24)",
    "**GCT — 20–40၊ growth plate ပိတ်ပြီးမှ၊ 3E: Expansion · Eccentric · Epiphysis** (slide 67–69)",
    "**Simple bone cyst — အသက် ၂၀ အောက်၊ central၊ humerus 50% · femur 20%** (slide 64, 65)",
    "**Osteoid osteoma — ညနာ + aspirin နဲ့ပျောက် · nidus < 1 cm · CT နဲ့ ရှာ** (slide 76, 77)",
    "**OGS 10–25 · M:F 4:1 · 80% ဒူးနား · metaphysis  ⟷  Ewing 1st decade · diaphysis** (slide 84, 90)",
    "**MM — >60 · vertebra/ribs/pelvis/skull · mandible နဲ့ pedicle ကို မထိ · no reactive sclerosis** (slide 98, 99)",
    "**Blastic metastasis = prostate အရင်စဉ်းစား** (slide 105)",
    "**RA — အဆစ်များ၊ နှစ်ဖက်ညီ၊ osteoporosis ရှိ  ⟷  Septic — အဆစ်တစ်ခု၊ တစ်ဖက်တည်း  ⟷  Charcot — osteoporosis မရှိ** (slide 47, 49, 43)",
    "**OA — Ahlbäck က အဆစ်ကြားကို တိုင်း · Kellgren–Lawrence က osteophyte ကို ဗဟိုထား** (slide 36, 55)",
  ],
  "foot": "06 MSK · 105 slides · slide မှာ ရေးထားတာကို ပြန်မကူးဘဲ ရှင်းပြထားတယ်။ ပုံသက်သက် slide တွေကို တစ်ကြောင်းတည်းနဲ့ ဖြတ်ထားတယ်။",
  "slides": S,
}
json.dump(C, open(__file__.replace(".py", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("slides:", len(S), "| key:", sum(1 for v in S.values() if v.get("key")))
