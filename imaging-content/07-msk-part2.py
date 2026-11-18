# -*- coding: utf-8 -*-
# 07 MSK Part 2 — 62 slides.
# TASTE #80: EXPLAIN the slide, never retype its caption. TASTE #78: photo-only slides get one line.
import json
S = {}
def s(n, t, core=None, points=None, high=None, trap=None, key=False):
    S[str(n)] = {k: v for k, v in
                 dict(t=t, core=core, points=points or [], high=high or [], trap=trap or [], key=key).items() if v}

s(1,"ခေါင်းစဉ် slide", core="**University of Medicine (I) · Department of Radiology and Imaging · Musculoskeletal system**")

s(2,"Musculoskeletal System — ဘာတွေ ပါလဲ",
  core="စာရင်းထဲမှာ **အရိုးက တစ်ခုတည်းသာ X-ray မှာ ပေါ်တယ်**။ ကျန်တာ — ကြွက်သား · tendon · ligament · cartilage · synovium — အားလုံးက **soft tissue** ဖြစ်လို့ X-ray မှာ မမြင်ရဘူး။",
  points=["ဒါကြောင့် နောက် slide မှာ modality ၄ မျိုး လိုလာတာ — အရိုးအတွက် တစ်မျိုး၊ soft tissue အတွက် တစ်မျိုး"])

s(3,"MSK Imaging — Modality ၄ မျိုး", key=True,
  core="ဒီ ၄ ခုက **deck တစ်ခုလုံးရဲ့ အကြမ်းဖျင်း**။ တစ်ခုချင်းစီကို နောက်ပိုင်းမှာ ပြန်ရှင်းတယ် — **X-ray (slide 18) · US (slide 43) · CT (slide 50) · MRI (slide 56)**။",
  points=["Radiographs အောက်မှာ **DEXA** ပါတယ် — အရိုးသိပ်သည်းဆကို **ဂဏန်းနဲ့ တိုင်းတဲ့** တစ်ခုတည်းသော နည်း"])

s(4,"Special radiography", core="ခေါင်းစဉ်ကဒ် — နောက် slide တွေမှာ arthrogram တွေ ပြတော့မယ်။")

s(5,"Normal Shoulder Arthrogram",
  core="**Arthrogram = အဆစ်ခေါင်းထဲကို ဆေးရည် တိုက်ရိုက် ထိုးသွင်းပြီး ရိုက်တာ**။ ဆေးရည်က အဆစ်ခေါင်းရဲ့ **အတွင်းပုံသဏ္ဌာန်ကို ဖော်ပြပေး**တယ် — မဟုတ်ရင် cartilage နဲ့ capsule က X-ray မှာ မပေါ်ဘူး။",
  points=["fluoroscopy ၂ ပုံမှာ **အပ်** နဲ့ ဆေးရည် ဝင်နေတာ မြင်ရ၊ ဘေးက MRI ပုံမှာ ဆေးရည်က **အဖြူ** ဖြစ်နေ"])

s(6,"Normal Hip Arthrogram",
  core="ပခုံးနဲ့ အတူတူ — တင်ပါးဆုံထဲကို အပ်နဲ့ ဆေးရည်ထိုးထားတာ။ ပုံမှာ **အပ်ရဲ့ လမ်းကြောင်း** ရှင်းရှင်း မြင်ရတယ်။")

s(7,"Arthrogram ပုံ ၂ ပုံ", core="လက်ကောက်ဝတ်နဲ့ ဒူး arthrogram။ **စာတန်း မပါဘူး။**")

s(8,"64/128 slice CT", core="CT ခန်းရဲ့ ဓာတ်ပုံ။ **slice များလေ အလွှာ ပါးလေ၊ အသေးစိတ် ပိုရလေ**။")

s(9,"64/128 slice CT", core="CT ခန်းရဲ့ နောက်ထပ် ဓာတ်ပုံ။")

s(10,"1.5 Tesla MRI", core="MRI ခန်းရဲ့ ဓာတ်ပုံ။ **Tesla က သံလိုက်စက်ကွင်း အားကို ပြောတာ** — အားကြီးလေ ပုံကြည်လေ။")

s(11,"Angiography", core="Angiography ခန်းရဲ့ ဓာတ်ပုံ — သွေးကြောထဲ ဆေးရည်ထိုးပြီး ရိုက်တဲ့ ခန်း။")

s(12,"X-ray ဘယ်အရာကို ပြနိုင်ပြီး ဘယ်အရာကို မပြနိုင်လဲ", key=True,
  core="🔴 **X-ray က density (သိပ်သည်းဆ) ကွာမှ မြင်ရတယ်။** အရိုးနဲ့ အသားက density အရမ်းကွာလို့ ရှင်းရှင်းမြင်ရတယ်။ ဒါပေမယ့် **ကြွက်သား · သွေးကြော · cartilage က density အားလုံး နီးနီးပါးပါး တူနေလို့ X-ray မှာ ခွဲလို့ မရဘူး** — အဲဒါကို **MR** က ခွဲပေးတယ်။",
  points=["ကောင်းတာ — bone vs soft tissue · compact bone vs cancellous bone",
          "မကောင်းတာ — muscle vs vessels · muscle vs cartilage။ **ဒီနှစ်ခုမှာ MR က ကောင်းတယ်**",
          "ဒါကြောင့် slide က **\"MR play an important role in soft tissue\"** လို့ အဆုံးသတ်တာ"])

s(13,"ဒူးတစ်ခုကို X-ray · CT · MRI ၃ မျိုးနဲ့ ယှဉ်ကြည့်တာ", key=True,
  core="ပုံတစ်ခုတည်းကို ၃ မျိုးနဲ့ ရိုက်ပြထားတယ် — **တစ်ခုချင်းက ဘာထပ်ပေးလဲ ဆိုတာ ကြည့်ပါ**။",
  points=["**X-ray** — အရိုးအနားသတ်နဲ့ alignment ပဲ ရတယ်၊ အဆစ်ထဲက အရာကို မမြင်ရ",
          "**CT** — အရိုးကို အလွှာလိုက် ဖြတ်ပြတယ်၊ အရိုးအသေးစိတ် အကောင်းဆုံး",
          "**MRI** — ပုံပေါ်မှာ **Muscle · Tendon · Ligament · PCL** ကို နာမည်တပ်လို့ရနေတယ်။ ဒါက X-ray မှာ လုံးဝ မဖြစ်နိုင်တာ"])

s(14,"US မှာ အသားအလွှာတွေ ဘယ်လို ပေါ်လဲ", key=True,
  core="US က **အပေါ်ကနေ အောက်ကို အလွှာလိုက် အစဉ်လိုက် ပြတယ်** — အရေပြားကနေ စပြီး အရိုးအခွံမှာ ရပ်သွားတယ် (အသံလှိုင်းက အရိုးကို ဖောက်မဝင်နိုင်လို့)။",
  points=["အပေါ်ကနေ အောက်ကို — **Epidermis/Dermis → Subcutaneous tissue → Fat → Muscle → Fascia → Cortex of Bone**",
          "ဒါကြောင့် US က **အပေါ်ယံ (superficial) အရာတွေအတွက်ပဲ ကောင်းတာ** — နက်သွားရင် မမြင်ရတော့ဘူး"])

s(15,"လက်ချောင်း X-ray နဲ့ MRI", core="လက်ချောင်း X-ray ၂ ပုံနဲ့ MRI ၂ ပုံ။ **စာတန်း မပါဘူး။**")

s(16,"HR with Small FOV and Thin Slices — အသေးစိတ်ကို ဘာနဲ့ လဲရလဲ",
  core="**FOV (ကြည့်တဲ့ အကွက်) သေးလေ၊ slice ပါးလေ — ပုံ ပိုကြည်လေ**။ ဒါပေမယ့် **အချိန် ပိုကုန်တယ်** — slide မှာ sequence တစ်ခုချင်းရဲ့ အချိန်ကို တမင် ရေးပြထားတာ။",
  points=["**frFSE T2 — 3'25\"** · **SE T1 — 2'40\"** · **SE T1 FS Gd — 3'52\"**",
          "**512x256** matrix နဲ့ slice **2mm** ကနေ **0,3** အထိ ပါးချထားတာ"])

s(17,"MR ရဲ့ အားသာချက် — နဲ့ သူ့ရဲ့ အကန့်အသတ်", key=True,
  core="MR က **ရေဓာတ်ပါတဲ့ အရာအားလုံးကို ကောင်းကောင်းမြင်တယ်** — ဒါကြောင့် marrow · ကြွက်သား · cartilage · tendon · ligament · ရောင်ရမ်းမှု (edema) အားလုံး ပေါ်တယ်။ **ဒါပေမယ့် ထုံးဓာတ် (calcification) သေးသေးလေးကို မမြင်ဘူး** — အဲဒါက X-ray ရဲ့ အားသာချက်။",
  points=["🔴 **Not sensitive to small calcification** — ဒါက MR ရဲ့ အားနည်းချက် တစ်ခုတည်း",
          "ဒါကြောင့် slide က **\"Anyway, X-ray radiography is basic examination\"** နဲ့ ပိတ်တာ — MR ရှိလည်း X-ray ကို မကျော်ဘူး"])

s(18,"Plain Radiograph — ဘာကြောင့် အမြဲ ပထမဆုံးလဲ", key=True,
  core="Slide ရဲ့ အချက် ၅ ခုက အားလုံး **အကြောင်းရင်း တစ်ခုတည်းကို ထောက်နေတာ — ဘယ်မှာမဆို ရတယ်၊ မြန်တယ်၊ ဈေးပေါတယ်၊ လူနာ ဒုက္ခမရောက်ဘူး**။",
  points=["Widely available · Reproducible · Patient friendly · 'Inexpensive'",
          "ဒါကြောင့် **usually the indicated primary imaging modality** — ဘာဖြစ်ဖြစ် ဒါကို အရင်ရိုက်"])

s(19,"အရိုးဖလင် ဖတ်တဲ့ checklist — အမှတ်အသား ၇ ခု", key=True,
  core="🔴 **ဒါက အရိုး X-ray တစ်ပုံကို ဖတ်တဲ့ အစီအစဉ်ပါ။** ဖလင်တွေ့တိုင်း ဒီ ၇ ချက်ကို အစဉ်လိုက် မေးပါ — ပြီးရင် ဘာမှ မကျန်တော့ဘူး။",
  points=["**Density ပြောင်းလား** — 1 ကျသွားလား · 2 တက်သွားလား",
          "**Periosteum တုံ့ပြန်နေလား** — 3 periosteal reaction · 4 cortical thickening",
          "**အရိုးအတွင်းပိုင်း ပြောင်းလား** — 5 trabecular pattern",
          "**အရိုးကိုယ်တိုင် ပြောင်းလား** — 6 shape · 7 bone age",
          "နောက် slide တွေက ဒီ ၇ ချက်ထဲက တစ်ချက်ချင်းကို ဥပမာနဲ့ ပြတယ်"])

s(20,"Density ကျတာကို ဘယ်လို ခွဲလဲ", key=True,
  core="**မေးရမယ့် မေးခွန်း တစ်ခုတည်း — တစ်နေရာတည်းလား၊ တစ်ကိုယ်လုံးလား။**",
  points=["**Localize** — အပေါက် တစ်ခုတည်း (lytic area / bone destruction) → **အဲဒီနေရာမှာ တစ်ခုခု ရှိနေတယ်** (အကျိတ်၊ ပိုး)",
          "**Generalize** — အရိုးအားလုံး မှိန်နေ → **တစ်ကိုယ်လုံးဆိုင်ရာ ပြဿနာ** (metabolic/hormone)",
          "နောက် ၂ slide က ဒီနှစ်ခုစီရဲ့ ဥပမာ"])

s(21,"Localized Decreased Density ရဲ့ ဥပမာ — Giant Cell Tumor",
  core="လက်ကောက်ဝတ်မှာ **အပေါက် တစ်ခုတည်း** — ဘေးနားက အရိုးတွေက ပုံမှန်ပဲ။ ဒါက slide 20 ရဲ့ **localize** ကို ပုံနဲ့ ပြတာ။",
  points=["စာတန်း — **Giant cell tumor**"])

s(22,"Generalized Decreased Density ရဲ့ ဥပမာ — Osteoporosis",
  core="ကျောရိုးမှာ **အရိုးအားလုံး မှိန်နေတယ်** — တစ်ခုတည်း မဟုတ်ဘူး။ ဒါက slide 20 ရဲ့ **generalize**။",
  points=["စာတန်း — **osteoporosis/osteopenia**"])

s(23,"Density တက်တာကို ဘယ်လို ခွဲလဲ", key=True,
  core="Slide 20 ရဲ့ **တိုက်ရိုက် ပြောင်းပြန်** — မေးခွန်းက အတူတူပဲ၊ တစ်နေရာတည်းလား တစ်ကိုယ်လုံးလား။",
  points=["**Focal** — တစ်နေရာတည်း ဖြူထူနေ","**Generalized** — အရိုးအားလုံး ဖြူထူနေ"])

s(24,"Focal Sclerotic ရဲ့ ဥပမာ — Osteosarcoma",
  core="ဒူးမှာ **တစ်နေရာတည်း ဖြူထူနေတယ်** — အကျိတ်က အရိုးထုတ်နေလို့။ ဒါက **focal** ရဲ့ ဥပမာ။",
  points=["စာတန်း — **osteosarcoma**"])

s(25,"Generalized Increase ရဲ့ ဥပမာ — Osteopetrosis",
  core="ကလေးရဲ့ အရိုးအားလုံး **ဖြူထူပြီး marrow အလွတ်နေရာ ပျောက်နေတယ်**။ ဒါက **generalized** ရဲ့ ဥပမာ။",
  points=["စာတန်း — **Osteopetrosis**"])

s(26,"Periosteal Reaction — ဘာကြောင့် ဖြစ်လာလဲ", key=True,
  core="**Periosteum က အရိုးအပြင်ကို အုပ်ထားတဲ့ အမြှေး**။ အောက်မှာ တစ်ခုခု ဖြစ်နေရင် သူက **အရိုးသစ် ထုတ်ပြီး တုံ့ပြန်တယ်** — အဲဒီ အရိုးသစ်ကို X-ray မှာ မြင်ရတာပဲ။",
  points=["တုံ့ပြန်စေတဲ့ အကြောင်း ၃ ခု — **infection · trauma · tumors**",
          "🔴 **Periosteal reaction တွေ့ရင် အရိုးအပြင်ဘက်ကို တစ်ခုခု ရောက်နေပြီ** ဆိုတာ ပြောနေတာ"])

s(27,"Trabecular Pattern — အရိုးအတွင်းက တိုင်တွေ",
  core="အရိုးအတွင်းမှာ **အားပေးတဲ့ တိုင်ကလေးတွေ (trabeculae)** ရှိတယ်။ **အရိုးပါးလာရင် အားမလိုတဲ့ တိုင်တွေ အရင်ပျောက်သွားတယ်** — ဒါကြောင့် အလွတ်နေရာက ကြီးလာပြီး pattern က ပြောင်းသွားတာ။",
  points=["ပုံမှာ **Normal** နဲ့ **Osteopenic** ကို ဘေးချင်းယှဉ်ပြထား",
          "အညွှန်းများ — primary/secondary compressive group · femoral group · greater trochanteric group · **Ward's triangle**"])

s(28,"\"One view is No view\" — ဘာကြောင့်လဲ", key=True,
  core="🔴 **X-ray က ၃ ဖက်မြင်အရာကို ၂ ဖက်မြင် အပြားပေါ် ချပြတာ**။ ဒါကြောင့် **တစ်ဖက်ကနေ ကြည့်ရင် ပျောက်နေတဲ့ အရာက နောက်တစ်ဖက်ကနေ ကြည့်မှ ပေါ်လာတတ်တယ်**။ Slide 32–42 တစ်ခုလုံးက ဒီတစ်ခုကို ပုံနဲ့ သက်သေပြနေတာ။",
  points=["**Image area of question, not the vicinity** — နာတဲ့နေရာကို တည့်တည့်ရိုက်၊ ဘေးနားကို မရိုက်နဲ့",
          "**Supplemental views possible in most locations** — နေရာအများစုမှာ ထပ်ရိုက်လို့ရတဲ့ view ရှိတယ်"])

s(29,"The Rule of Two — 1 မှ 10 (ဖလင်နဲ့ လူ)", key=True,
  core="**\"နှစ်ခု\" ဆိုတဲ့ စကားလုံးက တစ်ခုတည်းကို မယုံနဲ့ လို့ ပြောနေတာ။** ပထမ ၁၀ ခုကို **၃ အုပ်စု** ခွဲပြီး မှတ်ပါ။",
  points=["**ဖလင်ကို ဘယ်လိုရိုက်မလဲ (1–3)** — Two views (တစ်ပုံ မလုံလောက်) · Two joints (ကျိုးတဲ့အရိုးရဲ့ **အပေါ်နဲ့အောက် အဆစ်နှစ်ခုလုံး**) · Two sides (ကျန်တဲ့ ဘက်နဲ့ ယှဉ်)",
          "**ဘာနဲ့ ယှဉ်မလဲ (4–6)** — Two abnormalities (**ဒုတိယ ပြဿနာကို ရှာ**) · Two occasions (အရင်ဖလင်နဲ့ ယှဉ်) · Two visits (အချိန်ခြားပြီး ပြန်ရိုက်)",
          "**ဘယ်သူနဲ့ စစ်မလဲ (7–10)** — Two opinions (နောက်တစ်ယောက် မေး / red dot system) · Two records (ဖလင်တွေ့တာ **နဲ့** clinical ကို ရေးမှတ်) · Two specialists (radiology report ယူ) · Two examinations (CT, MRI, US, NM ထပ်တောင်း)"])

s(30,"The Rule of Two — 11 မှ 15 (စကင်ဖတ်တဲ့အခါ)", key=True,
  core="ပထမ ၁၀ ခုက **emergency ဆရာဝန်အတွက်** များတယ်လို့ slide က ပြောပြီး၊ **ရေဒီယိုဆိုင်ရာ အချက်တွေကို ဒီမှာ ထပ်ဖြည့်**ထားတယ်။ အားလုံးက **နယ်နိမိတ်ကို ကျယ်ကျယ်ယူ** ဆိုတဲ့ သဘောတရား တစ်ခုတည်း။",
  points=["**11. Two axis** — CT မှာ sagittal နဲ့ coronal ပြန်ဖွဲ့ပြီး **နှစ်ခုလုံး ကြည့်**",
          "**12. Two organs** — brain MRI ဆိုရင် **spinal cord အပေါ်ပိုင်းပါ** ထည့်",
          "**13. Two regions** — CT chest ဆိုရင် **liver tip အထိ**၊ CT abdomen ဆိုရင် **pelvis တစ်ခုလုံး**",
          "**14. Two windows** — window နဲ့ mediastinal window၊ brain CT မှာ brain window နဲ့ **bone window**",
          "**15. Two contrasts** — trauma မှာ **IV + oral** ဒါမှမဟုတ် **IV + rectal** က တစ်မျိုးတည်းထက် ကောင်းတယ်"])

s(31,"The Rule of Two — 16 မှ 20 (တိုင်းတာတဲ့အခါ)", key=True,
  core="နောက်ဆုံး ၅ ခုက **အတိုင်းအတာနဲ့ ကြိုတင်ပြင်ဆင်မှု** အကြောင်း။",
  points=["**16. Two patients** — bone age ကြည့်ရင် **အသက်/ကျားမ တူတဲ့ ကလေး ၂ ယောက်** နဲ့ ယှဉ်",
          "**17. Two measurements** — **၂ ခါ တိုင်းပြီး ပျမ်းမျှ**",
          "**18. Two scans** — **plain နဲ့ contrast** နှစ်ခုလုံး",
          "**19. Two images** — negative (x-ray) နဲ့ positive (fluoroscopy)",
          "🔴 **20. Two levels** — IV contrast မထိုးခင် **creatinine နဲ့ GFR** စစ် (ကျောက်ကပ် ခံနိုင်မခံနိုင်)"])

s(32,"Obvious Fracture — တစ်ပုံနဲ့ တန်းမြင်ရတဲ့ ဥပမာ",
  core="ဒီတစ်ပုံက **ရှင်းရှင်းကြီး ကျိုးနေတယ်** — view တစ်ခုနဲ့ လုံလောက်တဲ့ အခြေအနေ။ နောက် slide တွေက **အဲဒီလို မလွယ်တဲ့** ဥပမာတွေ။",
  points=["စာတန်း — **Obvious fracture**"])

s(33,"2 Views — လက်ချောင်း၊ ပထမ view ချည်း",
  core="**ဒီပုံ တစ်ပုံတည်းကို အရင်ကြည့်ပါ — ပုံမှန်လို့ ထင်ရတယ်။** နောက် slide မှာ ဒုတိယ view ထပ်လာမယ်။")

s(34,"2 Views — လက်ချောင်း၊ ဒုတိယ view ထပ်ပေါင်းလိုက်တာ",
  core="🔴 **ဒုတိယ view ထည့်လိုက်တော့ မြှားညွှန်တဲ့နေရာမှာ ပြဿနာ ပေါ်လာတယ်** — ပထမပုံမှာ မမြင်ရတာ။ ဒါက \"One view is No view\" ရဲ့ သက်သေ။")

s(35,"2 Views — ပခုံး၊ ပထမ view ချည်း",
  core="ပခုံး တစ်ပုံတည်း — ဒီပုံနဲ့တင် ဆုံးဖြတ်လို့ ရမလား?")

s(36,"2 Views — ပခုံး၊ ဒုတိယ view ထပ်ပေါင်းလိုက်တာ",
  core="ဒုတိယ view ထည့်လိုက်တော့ ပခုံးကို **နောက်တစ်ဖက်ကနေ** မြင်ရတယ်။ နောက် slide မှာ အဖြေ ပါလာမယ်။")

s(37,"2 Views — Posterior Dislocation", key=True,
  core="🔴 **ဒါက ဒီ series တစ်ခုလုံးရဲ့ အဖြေပါ။** ပခုံး **posterior dislocation** က **ရှေ့ကနေ (AP) ရိုက်ရင် နီးနီးပါးပါး ပုံမှန်လို မြင်ရတယ်** — **ဘေးတိုက် view ရိုက်မှ** ပေါ်တယ်။",
  points=["စာတန်း — **Posterior Dislocation**"])

s(38,"Extra Views — တံတောင်ဆစ်၊ ပုံတစ်ပုံ",
  core="တံတောင်ဆစ် တစ်ပုံ — ဒီပုံမှာ ကျိုးတာ မမြင်ရသေးဘူး။")

s(39,"Extra Views — Radial Head Fx", key=True,
  core="**Radial head fracture က လွတ်သွားလွယ်ဆုံး fracture တစ်ခု** — ထပ်ရိုက်တဲ့ view မှာမှ ကျိုးကြောင်း ပေါ်လာတယ်။",
  points=["စာတန်း — **Radial Head Fx**"])

s(40,"Extra Views — လက်ကောက်ဝတ်၊ ပုံတစ်ပုံ",
  core="လက်ကောက်ဝတ် ပုံမှန် view တစ်ပုံ — scaphoid က ဒီ view မှာ တခြားအရိုးတွေနဲ့ **ထပ်နေတယ်**။")

s(41,"Extra Views — Scaphoid Fx", key=True,
  core="🔴 **Scaphoid က ပုံမှန် wrist view မှာ ထပ်နေလို့ ကျိုးတာ မပေါ်ဘူး** — ဒါကြောင့် **scaphoid view သီးသန့်** ရိုက်ရတာ။ ဒါက \"supplemental views\" (slide 28) ရဲ့ အကောင်းဆုံး ဥပမာ။",
  points=["စာတန်း — **Scaphoid Fx**"])

s(42,"လက်ချောင်း X-ray ၂ ပုံ", core="လက်ချောင်း X-ray ၂ ပုံ။ **စာတန်း မပါဘူး။**")

s(43,"Ultrasound — ဘာကြောင့် ရွေးလဲ", key=True,
  core="US ရဲ့ အားသာချက်က **အပေါ်ယံ soft tissue** ပါ — tendon နဲ့ ကြွက်သားကို အကောင်းဆုံးမြင်တယ်။ **ဒါပေမယ့် ရိုက်တဲ့သူ ကျွမ်းကျင်မှ ယုံလို့ရတယ်**။",
  points=["🔴 **Reproducible in trained hands** — 'trained hands' ဆိုတဲ့ စကားလုံးက အရေးကြီးတယ်၊ US က **operator ပေါ် မူတည်တယ်**",
          "Excellent for superficial soft tissue including **tendons and muscle** · Patient friendly · Small to moderate expense"])

s(44,"Ultrasound — လုပ်ပုံနဲ့ သူ့ရဲ့ ထူးခြားချက်",
  core="US ရဲ့ တစ်မူထူးတဲ့ အချက်က **တိုက်ရိုက်၊ လှုပ်ရှားနေစဉ် ကြည့်လို့ရတာ (dynamic)** — X-ray/CT/MRI က မှတ်တမ်းပုံသာ ရတယ်။",
  points=["Gel လိမ်းပြီး transducer နဲ့ ကြည့် · ပုံမှန်အားဖြင့် **static exam +/- vascularity**",
          "**Color Doppler** — သွေးစီးဆင်းမှု ရှိမရှိ ကြည့်လို့ရ",
          "**Potential for dynamic imaging** — tendon ကို လှုပ်ခိုင်းပြီး ကြည့်လို့ရ"])

s(45,"Ultrasound — ဘာတွေ ရှာလို့ရလဲ", key=True,
  core="စာရင်းကို **အနက်အလိုက် အစဉ်လိုက်** မှတ်ပါ — အရေပြားအောက်ကနေ အတွင်းကို ဆင်းသွားတယ်။",
  points=["**အရေပြားအောက်** — subcutaneous oedema · abscess · lipoma · fibroma",
          "**ကြွက်သားထဲ** — abscess · haematoma · leiomyoma",
          "**Tendon** — tenosynovitis · tendon tear & rupture",
          "**အရိုး/အဆစ်** — osteomyelitis ရှာရာမှာ ကူ · **joint effusion**"])

s(46,"Ultrasound — Ceph / Caud အညွှန်း",
  core="US ပုံမှာ **ခေါင်းဘက် (Cephalad) နဲ့ ခြေဘက် (Caudad)** ကို အမြဲ တံဆိပ်တပ်ရတယ် — မဟုတ်ရင် ဘယ်ဘက်က ဘာလဲ မသိတော့ဘူး။")

s(47,"Ultrasound — Achilles Tendon",
  core="Tendon က US မှာ **အမျှင်လိုက် အဖြူစင်း** အဖြစ် ပေါ်တယ်။ **အဲဒီအမျှင်ကြားမှာ အမည်းကွက် ဝင်လာရင် ပြဲနေပြီ**။",
  points=["စာတန်း — **Intrasubstance tear** (tendon အတွင်းပိုင်းမှာ ပြဲနေတာ)"])

s(48,"Ultrasound — Patellar Tendon",
  core="Tendon ရဲ့ **အထက်ပိုင်း (proximal) မှာ ထူလာပြီး ရောင်နေတာ**။ ခုန်များတဲ့ အားကစားသမားတွေမှာ ဖြစ်လို့ **Jumper's Knee** လို့ ခေါ်တာ။",
  points=["စာတန်း — **Proximal patellar tendonitis – Jumper's Knee**"])

s(49,"Ultrasound — Joint Effusion",
  core="**အဆစ်ထဲက အရည်က US မှာ အမည်း** ဖြစ်တယ် — ဒါကြောင့် အရည်စုနေတာကို လွယ်လွယ် မြင်ရတယ်။ ဘေးက ပုံက **probe ကို ဘယ်လိုထားရလဲ** ပြတာ။",
  points=["ခေါင်းစဉ် — **Joint Effusion: distal radioulnar joint**၊ အညွှန်း — Ulna · Radius · Transverse"])

s(50,"Computed Tomography — ဘာအတွက် ကောင်းလဲ", key=True,
  core="🔴 **CT ရဲ့ အဓိက အားသာချက်က အရိုး** ပါ — **excellent bone assessment**။ Soft tissue ကတော့ **occasionally useful** ပဲ (MR လောက် မကောင်းဘူး)။",
  points=["Widely available · Patient friendly · Moderate expense",
          "**Reproducible, although variety of techniques** — technique အမျိုးမျိုး ရှိတယ်",
          "**Interventional options** — CT ကြည့်ရင်း biopsy/drainage လုပ်လို့ရ"])

s(51,"Computed Tomography — လုပ်ပုံ",
  core="CT ရဲ့ ထူးခြားချက် — **တစ်ခါရိုက်ပြီးရင် အလွှာတွေကို ကွန်ပျူတာနဲ့ ပြန်ဖွဲ့လို့ရတယ်**။ လူနာကို ပြန်လှဲခိုင်းစရာ မလိုတော့ဘူး။",
  points=["**Usually supine axial exam** — ပက်လက်လှဲပြီး ရိုက်",
          "**Can develop reformatted images after exam** — ပြီးမှ တခြား view ပြန်ထုတ်လို့ရ",
          "**Imaging time in seconds** — စက္ကန့်ပိုင်းပဲ ကြာတယ်",
          "**Usually without IV or oral contrast** — အရိုးကြည့်ဖို့ဆို ဆေးရည် မလိုဘူး"])

s(52,"CT — Fractures (Scaphoid)",
  core="Slide 41 မှာ scaphoid ကို extra view နဲ့ ရှာခဲ့တယ်။ **X-ray နဲ့ မသေချာသေးရင် CT က ဖြတ်ပြီးပြတယ်** — အရိုးချင်း ထပ်နေတာ မရှိတော့ဘူး။",
  points=["စာတန်း — **Scaphoid fracture**"])

s(53,"CT — Dislocation (Lis Franc)",
  core="**Lis Franc က ခြေဖဝါးအလယ်က အဆစ်** — အရိုးလေးတွေ များပြီး ထပ်နေလို့ **X-ray မှာ ရွေ့နေတာ မသိသာဘူး**။ CT က အပေါ်စီးကနေ ဖြတ်ပြလို့ ရွေ့တာ ရှင်းသွားတယ်။",
  points=["စာတန်း — **Lis Franc Fx/Dislocation**"])

s(54,"CT — Bony Anomalies",
  core="ခြေထောက် CT ကို **နှစ်ဖက်တွဲ ဖြတ်ပြထားတယ်** — တစ်ဖက်နဲ့တစ်ဖက် ယှဉ်လို့ရအောင် (rule of two: two sides)။")

s(55,"CT — Bony Anomalies · Midsubtalar Coalition", key=True,
  core="**Coalition = ခွဲနေရမယ့် အရိုးနှစ်ခု တွဲကပ်နေတာ** (မွေးရာပါ)။ အဆစ်ကြားလမ်း ပျောက်ပြီး အရိုးချင်း ဆက်နေတာကို **CT မှာမှ ရှင်းရှင်း မြင်ရတယ်**။",
  points=["စာတန်း — **Midsubtalar coalition**"])

s(56,"Magnetic Resonance Imaging — အားသာချက်နဲ့ တန်ဖိုး", key=True,
  core="MRI က **soft tissue အတွက် အကောင်းဆုံး၊ အရိုးအတွက်လည်း ကောင်းတယ်** — ဒါပေမယ့် slide က **အားနည်းချက် ၂ ခုကို တမင် ထည့်ရေးထား**တယ်။",
  points=["**Excellent for soft tissue pathology** · **Good-excellent for bone pathology** · Reproducible",
          "🔴 **NOT patient friendly** — အချိန်ကြာ၊ ကျဉ်းကျဉ်းထဲ ငြိမ်ငြိမ်နေရ၊ ဆူညံ",
          "🔴 **Large expense** — ဈေးအကြီးဆုံး"])

s(57,"OPEN နဲ့ CLOSED MRI",
  core="**Closed က ပြွန်ကျဉ်းထဲ ဝင်ရတာ — ပုံပိုကြည်ပေမယ့် ကျဉ်းတာကြောင့် ကြောက်တဲ့လူနာ မခံနိုင်ဘူး။ Open က ဘေးပွင့်နေလို့ သက်တောင့်သက်သာ ရှိပေမယ့် သံလိုက်အား နည်းတယ်။** ဒါက slide 56 ရဲ့ \"NOT patient friendly\" ကို ဖြေရှင်းဖို့ ကြိုးစားထားတာ။")

s(58,"MSK Imaging — ရောဂါအုပ်စု ၆ မျိုး", key=True,
  core="**ဒါက MSK ရောဂါအားလုံးကို ခြုံငုံတဲ့ စာရင်းပါ။** ဖလင်တစ်ပုံ တွေ့ရင် **ဒီ ၆ ခုထဲက ဘယ်အုပ်စုလဲ** ဆိုတာ အရင်မေးရင် လမ်းကြောင်း ကျဉ်းသွားတယ်။",
  points=["**Congenital** (မွေးရာပါ) · **Trauma** (ဒဏ်ရာ) · **Metabolic** (ဓာတ်ဖြစ်ပျက်မှု)",
          "**Degenerative** (ယိုယွင်း) · **Infective/inflammatory** (ပိုး/ရောင်) · **Tumours** (အကျိတ်)"])

s(59,"Normal Anatomy — Long Bone", key=True,
  core="🔴 **ဒီနာမည်တွေက အကျိတ်ရောဂါ တစ်ခုလုံးရဲ့ အခြေခံပါ** — အကျိတ်တွေကို **ဘယ်အပိုင်းမှာ ဖြစ်လဲ** ဆိုတာနဲ့ ခွဲခြားတာ ဖြစ်လို့။",
  points=["အစွန်းကနေ အလယ်ကို — **Epiphysis** (အဆစ်ဘက်စွန်း) → **Metaphysis** (လည်တံ) → **Diaphysis** (ရိုးတံ)",
          "အပြင်ကနေ အတွင်းကို — **Periosteum** (အပြင်အမြှေး) → **Cortex** (မာတဲ့အခွံ) → **Spongy bone** → **Medullary cavity** (ခြင်ဆီအခေါင်း)",
          "အဆစ်မျက်နှာပြင်မှာ **Articular cartilage**"])

s(60,"Developmental Dysplasia of the Hip (DDH) — ဘယ်သူမှာ ဖြစ်လဲ", key=True,
  core="**တင်ပါးဆုံခေါင်းက acetabulum ထဲ ကောင်းကောင်း မဝင်တာ**။ Slide ရဲ့ စာရင်းက အားလုံး **အန္တရာယ်အချက် (risk factors)** ဖြစ်တယ် — ဒါတွေ ရှိရင် ရှာရမယ်။",
  points=["**80% females** — မိန်းကလေးမှာ များ",
          "**10X more frequent** — မိဘမှာ DDH ရှိခဲ့ရင်",
          "**More common in first-born child** နဲ့ **breech presentation** (တင်ပါးဖြင့် မွေးတာ)",
          "**More common in the left hip than right** · **bilateral in about 20% of cases**",
          "**Oligohydramnios** (သားအိမ်ရည် နည်းတာ) မှာ ပိုဖြစ်",
          "လူမျိုးအလိုက် — Native Americans နဲ့ Laplanders မှာ **ပိုများ**၊ Chinese နဲ့ black populations မှာ **ပိုနည်း**",
          "**Ligamentous laxity** နဲ့ ဆက်နွယ်နိုင်ပေမယ့် **တစ်ခုတည်းသော အကြောင်းရင်း မဟုတ်**"])

s(61,"DDH — မျဉ်း ၄ ခုနဲ့ ဘယ်လို စစ်လဲ", key=True,
  core="🔴 **ကလေးရဲ့ femoral head က အရိုးမဖြစ်သေးလို့ X-ray မှာ မပေါ်ဘူး။ ဒါကြောင့် မျဉ်းတွေ ဆွဲပြီး နေရာမှန်မမှန် တိုင်းရတာ။**",
  points=["**Hilgenreiner Line** — acetabulum နှစ်ဖက်ကို ဆက်တဲ့ **ကန့်လန့်မျဉ်း** (အခြေခံမျဉ်း)",
          "**Perkin Line** — acetabulum အစွန်းကနေ ချတဲ့ **ဒေါင်လိုက်မျဉ်း**။ ဒီနှစ်ခုက အကွက် ၄ ကွက် ဖြစ်စေတယ် — **femoral head က အောက်အတွင်းကွက်ထဲ ရှိရမယ်**",
          "**Acetabular Index** — acetabular အမိုးရဲ့ **စောင်းထောင့်**။ ထောင့်ကြီးလေ ခေါင်းက ပြုတ်လွယ်လေ",
          "🔴 **Shenton Line** — femoral neck အောက်နားနဲ့ obturator foramen အပေါ်နားက ဖွဲ့တဲ့ **ချောမွေ့တဲ့ မျဉ်းကွေး**။ **Normal မှာ intact · Dislocated မှာ broken (ပြတ်သွား)**"])

s(62,"Normal Paediatric Pelvis နဲ့ Bilateral DDH",
  core="Slide 61 ရဲ့ မျဉ်းတွေကို **လက်တွေ့ ဖလင် ၂ ပုံပေါ်မှာ တင်ပြထားတာ** — ဘယ်ဘက်က ပုံမှန်၊ ညာဘက်က နှစ်ဖက်လုံး ပြုတ်နေတာ။",
  points=["ညာဘက်ပုံမှာ **အဝါ · အနီ · အဖြူ မျဉ်းတွေ** နဲ့ femoral head နှစ်ဖက်ကို **စက်ဝိုင်း** နဲ့ ဝိုင်းပြထား",
          "စာတန်း — **Normal paediatric pelvis** နဲ့ **Bilateral DDH**"])

C = {
  "title": "07 · MSK Radiology — Part 2",
  "subtitle": "62 slides · modality တစ်ခုချင်းက ဘာပြပြီး ဘာမပြနိုင်လဲ · MCQ core ideas",
  "abbrev": {
    "MSK": "Musculoskeletal",
    "DEXA": "Dual-Energy X-ray Absorptiometry",
    "DDH": "Developmental Dysplasia of the Hip",
    "FOV": "Field of View",
    "NM": "Nuclear Medicine",
    "GFR": "Glomerular Filtration Rate",
    "Fx": "Fracture",
    "PCL": "Posterior Cruciate Ligament",
  },
  "top": [
    "**X-ray က density ကွာမှ မြင်ရတယ် — muscle/vessel/cartilage က တူနေလို့ MR ပဲ ခွဲနိုင်တယ်** (slide 12)",
    "**MR ရဲ့ အားနည်းချက် တစ်ခုတည်း — small calcification ကို မမြင်ဘူး** (slide 17)",
    "**\"One view is No view\" — slide 32–42 တစ်ခုလုံးက ဒီတစ်ခုကို သက်သေပြတာ** (slide 28)",
    "**Posterior shoulder dislocation က AP မှာ လွတ်သွားတယ် · Scaphoid က ပုံမှန် view မှာ ထပ်နေတယ်** (slide 37, 41)",
    "**အရိုးဖလင် checklist ၇ ခု** (slide 19) — density ကျ/တက် · periosteal · cortex · trabecular · shape · bone age",
    "**Density မေးခွန်း — တစ်နေရာတည်းလား တစ်ကိုယ်လုံးလား** (slide 20, 23)",
    "**Localize ကျ = giant cell tumor · Generalize ကျ = osteoporosis · Focal တက် = osteosarcoma · Generalize တက် = osteopetrosis** (slide 21–25)",
    "**Rule of two — တစ်ခုတည်းကို မယုံနဲ့။ 20 ခုလုံး** (slide 29–31)",
    "**US = အပေါ်ယံ soft tissue + dynamic · CT = အရိုး · MRI = soft tissue ဒါပေမယ့် NOT patient friendly** (slide 43, 50, 56)",
    "**Long bone — Epiphysis · Metaphysis · Diaphysis (အကျိတ်ကို နေရာနဲ့ ခွဲတာ)** (slide 59)",
    "**DDH — 80% females · မိဘရှိရင် 10X · left > right · bilateral 20%** (slide 60)",
    "**DDH မျဉ်း ၄ ခု — Hilgenreiner · Perkin · Acetabular Index · Shenton (intact vs broken)** (slide 61)",
  ],
  "foot": "07 MSK Part 2 · 62 slides · slide မှာ ရေးထားတာကို ပြန်မကူးဘဲ ရှင်းပြထားတယ်။ ပုံသက်သက် slide တွေကို တစ်ကြောင်းတည်းနဲ့ ဖြတ်ထားတယ်။",
  "slides": S,
}
json.dump(C, open(__file__.replace(".py", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("slides:", len(S), "| key:", sum(1 for v in S.values() if v.get("key")))
