# -*- coding: utf-8 -*-
import json
S = {}
def s(n, t, core=None, points=None, high=None, trap=None, key=False):
    S[str(n)] = {k: v for k, v in
                 dict(t=t, core=core, points=points or [], high=high or [], trap=trap or [], key=key).items() if v}

s(1,"X-ray ၏ Indications",
  core="CXR ဘယ်အခါ ရိုက်ရလဲ ဆိုတာ စာရင်းလိုက် မေးတတ်တယ်။",
  points=["Chest infections & inflammatory diseases","Chest trauma","Chest neoplasm","Cardiac disease",
          "Foreign body in airway","Congenital abnormalities — tracheoesophageal fistula, congenital pulmonary hypoplasia"],
  high=["\"All of the following are indications EXCEPT\" ပုံစံနဲ့ မေးတတ်တယ်။"])

s(2,"Ultrasound ၏ Indications",
  core="US က အရည် (fluid) နဲ့ အနားသတ် (peripheral) အရာတွေအတွက် အကောင်းဆုံး။ လေ ရှိတဲ့နေရာ မဖြတ်နိုင်ဘူး။",
  points=["Pleural effusion / loculated pleural effusion","Peripheral lung masses & chest wall masses",
          "US-guided aspiration of pleural effusion","US-guided biopsy of peripheral lung / chest wall mass",
          "Echocardiography (နှလုံး)","Doppler — DVT, aneurysm, vascular stenosis"],
  high=["Pleural effusion ကို aspirate လုပ်ဖို့ guide ပေးတာ US ပါ — CT မဟုတ်ဘူး။"])

s(3,"CT scan ၏ Indications",
  core="X-ray ရဲ့ indication အကုန်အပြင် CT မှာ **CT angiography** နဲ့ ဆိုင်တာ ၂ ခု ပိုပါတယ်။",
  points=["X-ray indication အားလုံး ပါဝင်","Pulmonary embolism — CT angiography နဲ့",
          "Vascular diseases (aneurysm, vascular stenosis) — CT angiography နဲ့"],
  high=["Pulmonary embolism သံသယရှိရင် → CT Pulmonary Angiography။ ဒါ အမေးများဆုံး။"])

s(4,"Modality အလိုက် 'White' နဲ့ 'Black' ဝေါဟာရများ", key=True,
  core="စက်တစ်မျိုးစီမှာ အဖြူ/အမည်း ကို ခေါ်တဲ့ နာမည် မတူဘူး။ MCQ မှာ ဒီဝေါဟာရတွေ တွဲမေးတတ်တယ်။",
  points=["X-ray → Increased density / opaque  ·  Decreased density / lucent",
          "CT → Increased attenuation / hyperdense  ·  hypodense",
          "MRI → Increased signal intensity  ·  decreased signal intensity",
          "US → Increased echogenicity / sonodense  ·  sonolucent",
          "Nuclear medicine → Increased tracer uptake  ·  photopenic",
          "Barium → Radiopaque  ·  nonopaque / radiolucent"],
  high=["CT မှာ အဖြူကို 'hyperdense'၊ US မှာ 'echogenic'၊ nuclear မှာ အမည်းကို 'photopenic' လို့ခေါ်တယ်။"])

s(5,"Radiographic Densities ၅ မျိုး", key=True,
  core="X-ray ဓာတ်ရောင်ခြည်ကို ဘယ်လောက် စုပ်ယူလဲဆိုတာနဲ့ အနက်အဖြူ ဆုံးဖြတ်တယ်။ စုပ်ယူများ = ဖြူ။",
  points=["Air — အနည်းဆုံးစုပ် → အမည်းဆုံး","Fat — မီးခိုး၊ soft tissue ထက် အနည်းငယ် ပိုမည်း",
          "Fluid / soft tissue — အရည်၊ သွေး၊ ကြွက်သား **density တူတယ်**","Calcium — အများဆုံးစုပ်၊ အရိုး",
          "Metal — အကုန်စုပ် → အဖြူဆုံး (ဥပမာ barium)"],
  high=["Air → Fat → Fluid/Soft tissue → Calcium → Metal (မည်းမှ ဖြူ) အစဉ်လိုက် မှတ်ပါ။"],
  trap=["**Fluid, blood, muscle က density တူတယ်။** ဒါကြောင့် plain X-ray နဲ့ သွေးလား၊ ရေလား၊ အသားလား ခွဲမရဘူး။ အမေးများ။"])

s(6,"CXR Views",
  core="View ရွေးတာက ဘာရှာချင်လဲ အပေါ် မူတည်တယ်။",
  points=["CXR (PA view) — standard","CXR (Lateral view)","CXR (AP or Supine view) — အိပ်ရာထဲက လူနာ",
          "Lateral decubitus — small effusion / pneumothorax","Apical view"],
  high=["**နည်းနည်းလေး effusion သို့ pneumothorax** ရှာချင်ရင် → **Lateral decubitus**"])

s(7,"PA view နဲ့ AP view ကွာခြားချက်", key=True,
  core="PA က စံ။ AP က အိပ်ရာထဲမှာ ရိုက်တာမို့ နှလုံး ပိုကြီးပြီး အနေအထား ပြောင်းသွားတယ်။",
  points=["Scapula — PA: thorax အနားမှာ  ·  AP: lung field ပေါ်မှာ",
          "Clavicles — PA: lung field ပေါ် ကျ  ·  AP: apex အထက်မှာ",
          "Ribs — PA: posterior ribs ကွဲကွဲ  ·  AP: anterior ribs ကွဲကွဲ",
          "Marker — PA / AP"],
  high=["Scapula က lung field ပေါ်ရောက်နေရင် → AP film ဖြစ်တယ်။ ဒါဆို cardiomegaly လို့ မဆိုနိုင်တော့ဘူး။"])

s(8,"Five Key Areas to look — Lateral view", key=True,
  core="Lateral film မှာ မဖြစ်မနေ ကြည့်ရမယ့် နေရာ ၅ ခု။ PA မှာ လွတ်သွားတဲ့ ရောဂါတွေ ဒီမှာ ပေါ်တယ်။",
  points=["The retro-sternal clear space","The hilar region","The fissures","The thoracic spine",
          "The diaphragm and posterior costo-phrenic angles"],
  high=["ဒီ ၅ ခုကို အလွတ်ရအောင် မှတ်ပါ — \"Five key areas\" လို့ တိုက်ရိုက်မေးတတ်တယ်။"])

s(9,"Lateral Decubitus Position", key=True,
  core="လူနာကို ဘေးစောင်း အိပ်ခိုင်းပြီး ရိုက်တာ။ **အောက်ဘက် (down side) ကို လိုက်ပြီး နာမည်ပေးတယ်။**",
  points=["Left lateral decubitus = လူနာရဲ့ ဘယ်ဘက် အောက်ဘက်ရောက်နေတာ",
          "မတ်တတ်ရပ် film မှာ မမြင်ရတဲ့ **pleural effusion** ကို ဖော်ထုတ်ပေးတယ်",
          "အရည်က **dependent (အနိမ့်ဆုံး) နေရာ** မှာ စုတယ်"],
  high=["အနည်းငယ်သာရှိတဲ့ effusion သံသယရှိရင် → lateral decubitus ရိုက်ပါ။"])

s(10,"Review of Basics — ရိုက်ချက် အရည်အသွေး စစ်ခြင်း", key=True,
  core="Film တစ်ခုကို ဖတ်မယ်ဆိုရင် ရောဂါမရှာခင် **technical quality အရင်စစ်ရတယ်**။",
  points=["Name / Date","Marker","Inspiration","Rotation","Penetration"],
  high=["Rotation မရှိရင် — **clavicles are equidistant from the spinous processes of thoracic spine**",
        "Penetration မှန်ရင် — **lower thoracic spine ကို မြင်ရမယ်**"])

s(11,"Rib counting",
  core="နံရိုး ရေတွက်တာက lesion ဘယ်နေရာလဲ ပြောဖို့ လိုတယ်။",
  points=["ညာဘက်မှာ **posterior ribs**၊ ဘယ်ဘက်မှာ **anterior ribs** ကို ရေတွက်ပြထားတယ်"],
  high=["Posterior ribs က horizontal-ဆန်ပြီး ကွဲကွဲ၊ anterior ribs က အောက်ဘက်စောင်း။"])

s(12,"Poor Inspiration", key=True,
  core="အသက် ကောင်းကောင်း မရှူဘဲ ရိုက်ရင် အဆုတ်က ကျဉ်းပြီး **ရောဂါရှိသလို ထင်ရတယ်** — ဒါ false positive ရဲ့ အကြောင်းရင်း အကြီးဆုံး။",
  points=["Inspiration လုံလောက်မှု = anterior 6 ribs သို့ posterior 10 ribs အထိ မြင်ရမယ်",
          "Poor inspiration ဆိုရင် နှလုံး ပိုကြီးသလို၊ အောက်ပိုင်း lung field ဖြူသလို ဖြစ်တယ်"],
  trap=["Poor inspiration film ကို \"cardiomegaly\" သို့ \"basal consolidation\" လို့ မဖတ်မိပါစေနဲ့။"])

s(13,"Penetration", key=True,
  core="Exposure မှန်မမှန် စစ်တဲ့ စံ ၂ ခု။",
  points=["**Lower thoracic vertebrae ကို နှလုံးအလွှာကျော်ပြီး မြင်ရရမယ်**",
          "နှလုံးနောက်ကွယ်က bronchovascular structures (trachea, aortic arch, pulmonary arteries) မြင်ရရမယ်"],
  high=["\"Properly exposed CXR မှာ ဘာမြင်ရမလဲ?\" → **နှလုံးထဲကနေ lower thoracic vertebrae**"])

s(14,"Underexposure နဲ့ Overexposure", key=True,
  core="Exposure မှားရင် ရောဂါ ရှိသလို / မရှိသလို ဖြစ်သွားတယ်။",
  points=["**Underexposure** — cardiac shadow က opaque၊ thoracic vertebrae မမြင်ရ။ အဆုတ်က **ပိုဖြူ** → **infiltrate ရှိသလို ထင်ရ**",
          "**Overexposure** — နှလုံးက radiolucent ဖြစ်ပြီး အဆုတ်က **ပိုမည်း** → **emphysema လို အဆုတ်တစ်ရှူး မရှိသလို ထင်ရ**"],
  high=["Under = ဖြူ = infiltrate ထင်ရ  ·  Over = မည်း = emphysema ထင်ရ။ ဒီ ၂ ခု လဲမမှားပါနဲ့။"])

s(15,"Rotation — သဘောတရား",
  core="လူနာ လှည့်နေရင် mediastinum နဲ့ hilum ပုံစံ ပြောင်းသွားပြီး ရောဂါလို့ ထင်စေတယ်။",
  points=["ပုံ A / B / C က လှည့်မှု အနေအထား ၃ မျိုးကို ပြထားတယ်"])

s(16,"Rotation — အတိအကျ စစ်နည်း", key=True,
  core="Spinous process နဲ့ clavicle နှစ်ဖက် အကွာအဝေး တူမတူ ကြည့်ပါ။",
  points=["**Spinous process က clavicle နှစ်ဖက်ရဲ့ medial end တွေနဲ့ အကွာအဝေး တူရင် → rotation မရှိ**",
          "**Cassette နဲ့ ဝေးတဲ့ဘက်က hilum က ပိုကြီးသလို ပေါ်တယ်**",
          "**Cassette နဲ့ ဝေးတဲ့ဘက်က hemidiaphragm က ပိုမြင့်သလို ပေါ်တယ်**"],
  trap=["Rotated film မှာ hilum ကြီးနေတာကို \"hilar enlargement\" လို့ မဖတ်မိပါစေနဲ့။"])

s(17,"Pediatric points", key=True,
  core="ကလေးမှာ normal တန်ဖိုးတွေ လူကြီးနဲ့ မတူဘူး — ဂဏန်း ၃ ခု တိတိကျကျ မှတ်ပါ။",
  points=["**Infant AP film — CTR ၆၀% မကျော်ရ**","**ကလေး PA film — CTR ၅၀% အနည်းငယ်ကျော်လို့ရ၊ ဒါပေမယ့် ၂ နှစ်ကျော်ရင် ၅၀% ခဲခဲမှ ကျော်**",
          "**Thymic shadow — မွေးကတည်းက မြင်ရပြီး အသက် ၂ နှစ်နဲ့ ၈ နှစ်ကြားမှာ ပျောက်သွားတယ် (involutes)**"],
  high=["ကလေးမှာ mediastinum ကြီးနေတာ မြင်ရင် thymus ဖြစ်နိုင်တယ် — tumour လို့ မကောက်ချက်ချနဲ့။"])

s(18,"Angulation — ရိုက်ကွက် ထောင့်",
  points=["A — Erect chest (မတ်တတ်)","B — Apical lordotic view","C — Semi-recumbent chest"],
  high=["Apical lordotic view က apex (အဆုတ်ထိပ်) ကို clavicle မကာအောင် ကြည့်ဖို့ သုံးတယ်။"])

s(19,"Angulation — စစ်နည်း", key=True,
  points=["**Clavicle က 3rd rib ပေါ်မှာ ရှိနေရမယ်**"],
  high=["Clavicle က 3rd rib ပေါ် မရှိရင် angulation မှားနေပြီ။"])

s(20,"Cardiothoracic Ratio (CTR) တိုင်းနည်း", key=True,
  core="နှလုံးကြီးမကြီး တိုင်းတဲ့ နည်း။ လူကြီးမှာ ၅၀% ကျော်ရင် cardiomegaly။",
  points=["A–B = midline ကနေ နှလုံး ညာစွန်းအထိ","C–D = midline ကနေ နှလုံး ဘယ်စွန်းအထိ",
          "E–F = thorax အတွင်း အကျယ်ဆုံး","**AB + CD သည် EF ရဲ့ ၅၀% အောက် ဖြစ်ရမယ်**"],
  high=["**Adult PA film မှာ CTR > 50% = cardiomegaly။** AP film မှာတော့ မတိုင်းရဘူး (နှလုံး ပိုကြီးပြတယ်)။"])

s(21,"Normal chest နဲ့ Normal infant chest",
  points=["ဘယ်ဘက် — normal adult PA နဲ့ lateral","ညာဘက် — normal infant chest (thymus, CTR ပိုကြီး)"])

s(22,"SCHEME — CXR ဖတ်ရမယ့် အစဉ်လိုက်", key=True,
  core="ဒါက CXR တစ်ချပ်ကို စနစ်တကျ ဖတ်တဲ့ checklist။ OSCE နဲ့ MCQ နှစ်မျိုးလုံးအတွက် အသုံးဝင်ဆုံး slide။",
  points=["Patient demography","Technical aspect","Trachea","Heart and mediastinum","Diaphragms","Pleura",
          "CP angles","Hilum","Lung field","Hidden areas","Below diaphragm","Soft tissue","Bones"],
  high=["ဒီအစဉ်အတိုင်း လိုက်ဖတ်ရင် ဘာမှ မလွတ်ဘူး။ Hidden areas နဲ့ Below diaphragm ကို အများဆုံး မေ့တတ်တယ်။"])

s(23,"CXR ပေါ်က Normal Anatomy", key=True,
  core="နှလုံးရဲ့ border တစ်ခုချင်းစီက ဘယ် chamber လဲ ဆိုတာ MCQ မှာ တိုက်ရိုက်မေးတယ်။",
  points=["Trachea","Aortic knuckle","Pulmonary conus","Left atrial appendage","SVC",
          "**Right atrium — ညာဘက် နှလုံးအနား**","**Left ventricle — ဘယ်ဘက် နှလုံးအနား**",
          "Cardiophrenic angle","Costophrenic angle"],
  high=["**ညာဘက် heart border = Right atrium  ·  ဘယ်ဘက် heart border = Left ventricle**  ဒါ အမေးအများဆုံး။"])

s(24,"Lung Fields — Zones ၃ ခု",
  core="Lobe နဲ့ zone မတူဘူး။ PA film မှာ zone နဲ့ ပြောတယ်။",
  points=["Upper zone","Middle zone","Lower zone"],
  trap=["**Zone ≠ Lobe။** \"Right middle zone opacity\" ဆိုတာ right middle lobe လို့ တန်းမကောက်ပါနဲ့။"])

s(25,"Fissures — ဘယ် lobe တွေ ခွဲလဲ", key=True,
  core="Fissure က ရောဂါရဲ့ နယ်နိမိတ် (boundary) ကို ဆုံးဖြတ်ပေးတယ် — consolidation က fissure မှာ ရပ်တယ်။",
  points=["**Major Oblique Fissure** — LUL ကို LLL နဲ့ ခွဲ","**Right Major Fissure** — RUL/RML ကို RLL နဲ့ ခွဲ",
          "**Right Minor Fissure** — RUL ကို RML နဲ့ ခွဲ"],
  high=["Opacity က fissure မှာ ရုတ်တရက် ရပ်နေရင် → **lobar process (consolidation/collapse)** ဖြစ်တယ်။"])

s(26,"Horizontal Fissure", key=True,
  points=["**ညာဘက် hilum အလယ်ကနေ axillary line မှာ 6th rib အဆင့်အထိ** ရွေ့တယ်"],
  high=["Horizontal (minor) fissure က ညာဘက်မှာပဲ ရှိတယ် — ဘယ်ဘက်မှာ မရှိဘူး။"])

s(27,"Oblique Fissure",
  points=["Anterior view မှာ lobe တွေ ဘယ်လို တည်နေလဲ ပြထားတယ်","Upper / middle / lower lobe အနေအထား"])

s(28,"Lobe တစ်ခုချင်းစီ CXR ပေါ် ဘယ်နေရာလဲ", key=True,
  core="အပြာရောင် ခြယ်ထားတာက lobe တစ်ခုစီရဲ့ တည်နေရာ။ Consolidation ဘယ် lobe လဲ ခွဲဖို့ ဒါကို မှတ်ရမယ်။",
  points=["RUL — အပေါ်ပိုင်း","RML — အလယ်၊ ညာဘက် heart border နဲ့ ထိ","RLL — အောက်ပိုင်း၊ နောက်ဘက်"],
  high=["**RML consolidation က ညာဘက် heart border ကို ဖျောက်တယ် (silhouette sign)။ RLL က diaphragm ကို ဖျောက်တယ်။**"])

s(29,"Hidden Areas — မေ့တတ်တဲ့ နေရာများ", key=True,
  core="ဒီ ၃ နေရာက PA film မှာ လွယ်လွယ် လွတ်သွားတတ်တယ် — MCQ က အဲဒါကို သိတယ်။",
  points=["**APICAL REGION** — Pancoast tumour · Cervical ribs · Fungal ball · Apical pneumothorax",
          "**CARDIO/COSTOPHRENIC ANGLES** — Minimal pleural effusion · Pericardial effusion · Gas under diaphragm · Lower lobe collapse",
          "**BEHIND THE HEART** — Achalasia cardia · Hiatus hernia · **Air fluid level behind the heart**"],
  high=["နှလုံးနောက်မှာ **air-fluid level** တွေ့ရင် → hiatus hernia သို့ achalasia ကို စဉ်းစားပါ။"])

s(30,"Hilum နဲ့ Mediastinum", key=True,
  core="Hilum ထဲမှာ ဘာတွေပါလဲ၊ ဘယ်ဘက်က ပိုမြင့်လဲ — ဒီ ၂ ခုပဲ မေးတယ်။",
  points=["Hila ထဲမှာ အဓိက **major bronchi နဲ့ pulmonary veins and arteries** ပါတယ်",
          "Hila က symmetrical မဟုတ်ပေမယ့် ဖွဲ့စည်းပုံ တူတယ်",
          "**ဘယ်ဘက် hilum က ညာဘက်ထက် ပုံမှန်အားဖြင့် ပိုမြင့်တယ်**",
          "နှစ်ဖက်လုံး အရွယ်အစားနဲ့ density ဆင်တူရမယ်"],
  high=["Hilum ထဲမှာ **lymph node မပါဘူး** (normal မှာ) — bronchi နဲ့ vessels ပဲ။"])

s(31,"Hilar Points",
  points=["ညာဘက်နဲ့ ဘယ်ဘက် hilar point ကို ပြထားတယ်","Upper lobe vein နဲ့ pulmonary artery ဆုံတဲ့ နေရာ"])

s(32,"HILA ASSESSMENT", key=True,
  core="Hilum ကြီးနေလား ခွဲတဲ့ စည်းမျဉ်း။",
  points=["**ဘယ်ဘက် hilum က ညာဘက်ထက် မြင့်ရမယ်။** တစ်ခါတလေ အဆင့်တူတတ်တယ်",
          "🔴 **ညာဘက် hilum က ဘယ်ဘက်ထက် ဘယ်တော့မှ မမြင့်ရဘူး**",
          "Enlarged hila တွေက များသောအားဖြင့် **lumpy/bumpy ပြီး တစ်ဖက်ထက် ပိုသိပ်သည်း (denser)**",
          "Normal hila အချို့က prominent ပေါ်ပေမယ့် normal range ထဲမှာပဲ ရှိတယ်"],
  trap=["**ညာဘက် hilum ပိုမြင့်နေရင် = ပုံမှန်မဟုတ်တော့ဘူး။** ဒါ အမြဲ မေးတယ်။"])

s(33,"Hilar Adenopathy — CXR",
  points=["နှစ်ဖက်လုံး **lobulated hilar opacities** (မြှားပြထားတာ) — bilateral hilar adenopathy ကြောင့်"],
  high=["Bilateral hilar adenopathy တွေ့ရင် → **Sarcoidosis, Lymphoma, TB** စဉ်းစားပါ။"])

s(34,"Diaphragm",
  core="Diaphragm ရဲ့ normal ပုံစံ ၂ ချက်။",
  points=["**နှစ်ဖက်လုံး lateral chest wall နဲ့ ချွန်တဲ့ အနားသတ် (sharp margin) ဖြစ်ရမယ်**",
          "**နှစ်ဖက်လုံး contour က spine အထိ အတွင်းဘက် ကွက်ကွက်ကွင်းကွင်း မြင်ရရမယ်**"],
  high=["CP angle ခေါင်းသွားနေရင် (blunting) → pleural effusion အနည်းဆုံး ၂၀၀–၃၀၀ mL ရှိပြီ။"])

s(35,"Diaphragmatic Elevations",
  points=["Diaphragm မြင့်နေတဲ့ ဥပမာ film များ"])

s(36,"Sub-diaphragmatic Region", key=True,
  core="Diaphragm အောက်က လေကို မေ့မကြည့်ဘဲ မဖြစ်ဘူး — perforation ရဲ့ တစ်ခုတည်းသော သဲလွန်စ ဖြစ်နိုင်တယ်။",
  points=["**Lateral chest X-ray မှာ အကောင်းဆုံး စစ်နိုင်တယ်**","ဘယ်ဘက် → **fundal gas** (ပုံမှန်)",
          "**GUD = gas under diaphragm** — Perforation of an abdominal viscus · Abdominal surgery အပြီး"],
  high=["Erect CXR မှာ **gas under right dome** တွေ့ရင် → **perforated viscus** ဟု ယူဆပါ။ ဘယ်ဘက်မှာ fundal gas က normal။"])

s(37,"WHITE LESIONS — ဖြူတဲ့ အကြောင်းရင်းများ", key=True,
  core="CXR မှာ အဖြူတွေ့ရင် ဒီစာရင်းထဲက ရွေးရတယ်။ စာရင်းလိုက် ကျက်ပါ။",
  points=["Collapse","Volume loss","Consolidation","Effusion","Plaques",
          "Nodules (solitary / multiple / reticulonodular / miliary)","Rings / cavities","Fibrosis","Calcification"])

s(38,"BLACK LESION — မည်းတဲ့ အကြောင်းရင်းများ", key=True,
  core="အမည်း = လေများ သို့ တစ်ရှူးနည်း။ စာရင်း ၄ ခုပဲ။",
  points=["COPD","Pneumothorax","**Mastectomy** (soft tissue လျော့သွားလို့ ဖြစ်တာ)","Pulmonary hypoplasia"],
  high=["တစ်ဖက်တည်း အမည်းဖြစ်နေရင် **mastectomy** ကို မမေ့နဲ့ — အဆုတ်ရောဂါ မဟုတ်ဘဲ soft tissue ပျောက်တာ။"])

s(39,"TOO BIG (Cardiomegaly) — အကြောင်းရင်းများ",
  points=["DCM (Dilated cardiomyopathy)","Pericardial effusion","Multi valvular heart disease","Ventricular aneurysm"],
  high=["Pericardial effusion က cardiomegaly အတု ဖြစ်စေတယ် — 'water bottle' ပုံစံ။"])

s(40,"WRONG PLACES — မှားနေရာမှာ ရှိတဲ့အရာများ",
  points=["Dextrocardia","Abnormal ribs — fracture / malignant deposits","Surgical emphysema"])

s(41,"Total Left Pneumonectomy", key=True,
  core="အဆုတ် တစ်ဖက်လုံး ဖြတ်ထုတ်ထားရင် ကျန်တဲ့ဘက်က ကျယ်လာပြီး mediastinum က **ဖြတ်ထုတ်တဲ့ဘက်ကို ဆွဲငင်တယ်**။",
  points=["Herniation of right upper lobe (ကျန်တဲ့ အဆုတ်က ဟိုဘက်ကို ကူးလာ)",
          "**Trachea deviation to left** — ဖြတ်ထုတ်တဲ့ ဘယ်ဘက်ကို ဆွဲ"],
  high=["Volume loss → trachea က **ရောဂါရှိတဲ့ဘက်ကို ဆွဲ**။ Volume gain (tension pneumothorax) → **တစ်ဖက်ကို တွန်း**။"])

s(42,"Total Left Pneumonectomy (ထပ်ပြထားခြင်း)",
  points=["အပေါ်က slide နဲ့ တူတယ် — trachea ဘယ်ဘက်ကို ဆွဲထားတာ ကြည့်ပါ"])

s(43,"Right Upper Lobe Consolidation", key=True,
  core="Consolidation က volume မလျော့ဘူး — ဒါက collapse နဲ့ ခွဲတဲ့ အဓိက အချက်။",
  points=["**Trachea — no shift**","**White lesion above horizontal fissure** (RUL ဖြစ်လို့)"],
  high=["**Consolidation = shift မရှိ။ Collapse = shift ရှိ။** ဒါ အမေးအများဆုံး ကွာခြားချက်။"])

s(44,"Pleural Effusion — ပုံစံများ", key=True,
  points=["**Meniscus sign +** — အရည်က ဘေးနံရံဘက် တက်နေတဲ့ ကွေးကွေး မျဉ်း",
          "**Subpulmonic effusion** — diaphragm အထက်မှာ အရည်စု၊ diaphragm မြင့်နေသလို ထင်ရတယ်"],
  trap=["**Subpulmonic effusion ကို 'raised hemidiaphragm' လို့ မဖတ်မိပါစေနဲ့။** Lateral decubitus ရိုက်ပြီး အတည်ပြုပါ။"])

s(45,"Pleural Effusion — CXR",
  points=["Effusion ရှိတဲ့ film နှစ်ချပ်"])

s(46,"Large Pleural Effusion", key=True,
  points=["အဆုတ်တစ်ဖက်လုံးနီးပါး ဖြူနေတယ်","Mediastinum က **တစ်ဖက်ကို တွန်း** (push away)"],
  high=["အဖြူကြီး တစ်ဖက်လုံး + **mediastinum တစ်ဖက်ကို တွန်း** → **massive effusion**။ အဖြူကြီး + **ဆွဲ** → **collapse**။"])

s(47,"Atelectasis (Collapse)",
  points=["Volume loss ရှိတယ် — trachea/mediastinum က **ရောဂါဘက်ကို ဆွဲ**","Diaphragm မြင့်တက်လာတတ်တယ်"])

s(48,"CT Chest — Pneumothorax နဲ့ Atelectasis",
  points=["ဘယ်ဘက် — pneumothorax (pleural space ထဲ လေ)","ညာဘက် — atelectasis (အဆုတ် ခေါက်သိမ်း)"])

s(49,"Right Hydro-pneumothorax", key=True,
  core="Pleural space ထဲမှာ **လေရော အရည်ရော** ရှိရင် ဖြစ်တယ်။",
  points=["**Air-fluid level** ပေါ်တယ် — ဒါက hydro-pneumothorax ရဲ့ လက္ခဏာ"],
  high=["Pleural space ထဲ **horizontal air-fluid level** တွေ့ရင် → hydropneumothorax။ Effusion သက်သက်မှာ air-fluid level မရှိဘူး။"])

s(50,"Pneumothorax vs Obstructive Atelectasis", key=True,
  core="နှစ်ခုလုံး အဆုတ် ခေါက်တယ်။ ဒါပေမယ့် **density နဲ့ shift က ဆန့်ကျင်ဘက်** ဖြစ်တယ်။",
  points=["**Pleural space** — Pneumothorax: visceral နဲ့ parietal pleura ခွဲသွား  ·  Atelectasis: မခွဲဘူး",
          "**Density** — Pneumothorax: **အမည်း (lucent)**  ·  Atelectasis: **အဖြူ (opaque)**",
          "**Shift** — Pneumothorax: **ဘယ်တော့မှ ရောဂါဘက်ကို မဆွဲ**  ·  Atelectasis: **အမြဲနီးပါး ရောဂါဘက်ကို ဆွဲ**"],
  high=["ဒီဇယားက ဒီ deck ရဲ့ အမြင့်ဆုံး yield slide ဖြစ်တယ်။ **မည်း+မဆွဲ = pneumothorax  ·  ဖြူ+ဆွဲ = atelectasis**"])

s(51,"RUL Atelectasis", points=["PA နဲ့ lateral — RUL ခေါက်သိမ်းနေတာ"])
s(52,"RML Atelectasis", points=["ညာဘက် heart border ဖျောက်သွားတာ ကြည့်ပါ (silhouette sign)"],
   high=["RML collapse → **ညာဘက် heart border ပျောက်**"])
s(53,"LLL Atelectasis", points=["ဘယ်ဘက် အောက်ပိုင်း၊ နှလုံးနောက်ကွယ်မှာ triangular opacity"],
   high=["LLL collapse → နှလုံးနောက်မှာ **sail sign**၊ ဘယ်ဘက် diaphragm ပျောက်"])
s(54,"RLL Atelectasis — Lateral view",
   points=["Lateral view မှာ **major fissure က နောက်ဘက်ကို ရွေ့သွားတယ်**",
           "**Posterior costophrenic sulcus မှာ triangular density** — lower lobe atelectasis ရဲ့ ပုံမှန်နေရာ"])
s(55,"Atelectasis of Left / Right Lung", points=["အဆုတ်တစ်ဖက်လုံး ခေါက်သိမ်းသွားတဲ့ film ၂ ချပ်"])

s(56,"Raised Right Dome of Diaphragm — D/D", key=True,
  core="ညာဘက် diaphragm မြင့်နေရင် အကြောင်းရင်း ၄ ခု ခွဲစဉ်းစားရမယ်။",
  points=["**Enlarged liver**","**Collapse RLL**","**Subpulmonary pleural effusion**","**Diaphragmatic palsy**"],
  high=["ဒီ ၄ ခုကို စာရင်းလိုက် မေးတတ်တယ်။ Subpulmonary effusion ကို မမေ့ပါနဲ့။"])

s(57,"Solitary Pulmonary Nodule — D/D", key=True,
  core="တစ်လုံးတည်းသော nodule ရဲ့ အကြောင်းရင်း ၅ ခု။",
  points=["RA nodule (rheumatoid)","Infarction","Infection","A-V malformation","Benign / Malignant tumour"])

s(58,"Lung Metastases — Cannon Ball Appearance", key=True,
  points=["အဆုတ်နှစ်ဖက်လုံးမှာ **အလုံးကြီးကြီး၊ အနားသတ်ကောင်း၊ အရေအတွက်များ** nodule တွေ"],
  high=["**\"Cannon ball\" appearance = haematogenous metastasis**။ Renal cell ca, choriocarcinoma, sarcoma တို့က အဖြစ်များ။"])

s(59,"Lung Metastasis from Ca Colon — CT",
  points=["CT မှာ အရွယ်အစား အမျိုးမျိုး lesion များ၊ နှစ်ဖက်လုံး"])

s(60,"Reticulonodular Shadows in Malignancy", key=True,
  points=["**Lymphangitis carcinomatosa** — ca breast / ca lung ကနေ ပျံ့နှံ့လာတာ","**Pneumocystis infection**"])

s(61,"Reticulonodular pattern — film", points=["Reticulonodular shadowing ပြထားတဲ့ film"])

s(62,"Lymphangitis Carcinomatosa", key=True,
  points=["Lymphatic လမ်းကြောင်းအတိုင်း ပျံ့တဲ့ reticulonodular shadow","Kerley B lines ပါတတ်တယ်"],
  high=["Ca breast ရှိသူမှာ တဖြည်းဖြည်း မောလာပြီး reticulonodular shadow တွေ့ရင် → lymphangitis carcinomatosa။"])

s(63,"Pneumocystis Infection", key=True,
  points=["**Reticulonodular shadow — classically middle zone မှာ**","**Upper နဲ့ lower zone ကို ချန်ထားတယ် (sparing)**"],
  high=["Immunocompromised (HIV) + middle zone reticulonodular + upper/lower sparing → **PCP**"])

s(64,"Pulmonary Fibrosis", points=["အောက်ပိုင်း zone တွေမှာ reticular shadowing၊ အဆုတ် အရွယ်လျော့"])

s(65,"Miliary TB — CXR (D/D)", key=True,
  core="Miliary = ဆန်စေ့လောက် သေးသေးလေး၊ တညီတည်း၊ အဆုတ်တစ်ခုလုံး ပြန့်နေတာ။",
  points=["**TB**","**Sarcoidosis**","**Chicken pox pneumonia**","**Miliary metastasis**","**LVF**","**Fungal infection**"],
  high=["Miliary pattern ရဲ့ D/D ၆ ခုကို စာရင်းလိုက် မေးတယ်။"])

s(66,"Miliary TB — CT",
  points=["HRCT မှာ **random distribution** နဲ့ သေးငယ်တဲ့ nodule အများအပြား"],
  high=["Miliary TB = **random distribution**။ ဒါက perilymphatic (sarcoid) နဲ့ ကွာတယ်။"])

s(67,"Numerous Calcified Nodules — D/D", key=True,
  points=["Infection (chickenpox / histoplasmosis)","Inhalation (**silicosis**)","CRF (chronic renal failure)",
          "Lymphoma following RT","**Chronic pulmonary hypertension in MS (mitral stenosis)**"])

s(68,"Calcified Pleural / Pericardial Plaques", key=True,
  points=["**Asbestosis**"],
  high=["Calcified pleural plaque တွေ့ရင် → **asbestos exposure**။ ဒါ တစ်ခုတည်းသော အဖြေ။"])

s(69,"Extensive Koch's Lung with Cavitations",
  points=["အဆုတ်တစ်ခုလုံး ပျက်စီးပြီး cavity များစွာ ပါဝင်တဲ့ ရှေးဟောင်း TB"])

s(70,"Bronchiectasis", key=True,
  points=["**Tramline shadows** (လမ်းရထားလမ်း ပုံစံ မျဉ်းပြိုင်)","**Ring shadows** (အကွင်းပုံစံ)"],
  high=["**Tramline / ring shadows = bronchiectasis** ရဲ့ buzzword။ CT မှာ **signet ring sign**။"])

s(71,"ARDS",
  points=["နှစ်ဖက်လုံး ပြန့်နေတဲ့ alveolar shadowing","နှလုံး အရွယ် **ပုံမှန်** (ဒါက LVF နဲ့ ကွာတယ်)"],
  high=["**ARDS = bilateral infiltrate + normal heart size။ LVF = bilateral infiltrate + cardiomegaly။**"])

s(72,"LVF — ABCDE", key=True,
  core="Left ventricular failure ရဲ့ CXR လက္ခဏာ ၅ ခုကို ABCDE နဲ့ မှတ်ပါ။ ဒါ အလွန်အမေးများတယ်။",
  points=["**A — Alveolar oedema (Bat wing appearance)**","**B — Kerley B lines**","**C — Cardiomegaly**",
          "**D — Dilated upper lobe veins**","**E — Bilateral pleural effusion (PE)**"],
  high=["ABCDE ကို အလွတ်ရအောင် ကျက်ပါ။ \"Bat wing\" နဲ့ \"Kerley B lines\" က buzzword။"])

s(73,"COPD", key=True,
  points=["အဆုတ် hyperinflated — **posterior ribs ၁၀ ချောင်းကျော် မြင်ရ**","Diaphragm **ပြားသွား (flattened)**",
          "နှလုံး ရှည်ပြီး ကျဉ်းသွား","Retrosternal airspace ကျယ်လာ"],
  high=["Flattened diaphragm + hyperinflation + narrow heart = COPD။"])

s(74,"Bullous Lesion", points=["နံရံပါးပါး၊ လေပြည့်နေတဲ့ အကွက်ကြီး"])

s(75,"Bullae နဲ့ Lung Cysts",
  points=["ဘယ်ဘက် — emphysema နဲ့ bullae ကြီးများ","ညာဘက် — lung cysts"])

s(76,"CT Chest — Left Pneumothorax", points=["Pleural space ထဲ လေ၊ အဆုတ်အနား ခေါက်သိမ်း"])

s(77,"CT — Bulla နဲ့ Pneumothorax ခွဲခြားခြင်း", key=True,
  core="ဒီ ၂ ခု ခွဲမရရင် chest tube မှားထည့်မိနိုင်တယ် — ဒါကြောင့် အမေးများတယ်။",
  points=["**Bulla** — နံရံပါးပါး၊ **အဆုတ်အတွင်း (intraparenchymal)**၊ ပုံစံ **လုံးဝိုင်း**",
          "**Pneumothorax** — **pleural space** ထဲ၊ အဆုတ်အနားက **ခေါက်သိမ်း (collapsed edge)** မြင်ရ"],
  trap=["Giant bulla ကို pneumothorax လို့ မှားပြီး chest tube ထည့်မိရင် bronchopleural fistula ဖြစ်နိုင်တယ်။"])

s(78,"CT Chest — Left Pneumothorax (ထပ်မံ)", points=["အပေါ်နဲ့ တူတဲ့ film"])

s(79,"Pneumomediastinum", key=True,
  points=["**Mediastinum ထဲမှာ လေ** — trachea (T) နဲ့ oesophagus (E) ပတ်လည်မှာ အမည်းကွက်"],
  high=["Pneumomediastinum ရဲ့ အကြောင်းရင်း — **oesophageal rupture (Boerhaave), asthma, ventilation**"])

s(80,"CT Chest — Surgical Emphysema", points=["Chest wall soft tissue ထဲ လေဝင်နေတာ"])

s(81,"Surgical Emphysema — CXR", key=True,
  points=["Soft tissue ထဲမှာ လေ — ကြွက်သားမျှင်တွေအတိုင်း အမည်းရောင် streak တွေ"],
  high=["Surgical emphysema တွေ့ရင် → **pneumothorax** သို့ **airway injury** ရှိမရှိ ရှာပါ။"])

s(82,"MacLeod's Syndrome", key=True,
  points=["**Left pulmonary hypoplasia** — အဆုတ်တစ်ဖက် သေးပြီး အမည်း (hyperlucent)"],
  high=["**Unilateral hyperlucent lung = MacLeod's (Swyer-James) syndrome**။ Post-infectious bronchiolitis obliterans ကြောင့်။"])

s(83,"Unilateral Hilar Enlargement — D/D", key=True,
  points=["**Malignancy**","**Infective (TB)**","**Pulmonary artery aneurysm**"])

s(84,"Bilateral Hilar Enlargement — D/D", key=True,
  points=["**Sarcoidosis**","**Lymphoma**"],
  high=["**တစ်ဖက် = malignancy/TB  ·  နှစ်ဖက် = sarcoidosis/lymphoma**။ ဒီ ၂ ခု တွဲမေးတယ်။"])

s(85,"Mediastinal Enlargement", key=True,
  points=["**Anterior mediastinal tumour**","**Silhouette sign** ကို သုံးပြီး နေရာ ဆုံးဖြတ်တယ်"],
  high=["Anterior mediastinal mass ၄ T — **Thymoma, Teratoma, Thyroid, Terrible lymphoma**"])

s(86,"Fungal Ball (Mycetoma)", key=True,
  points=["Cavity ထဲမှာ လုံးဝိုင်း mass၊ ပတ်လည်မှာ **air crescent**","လူနာ လှည့်ရင် mass က **ရွေ့တယ် (mobile)**"],
  high=["**Cavity + air crescent + ရွေ့နိုင်သော mass = aspergilloma (mycetoma)**။ ရှေးဟောင်း TB cavity ထဲမှာ အဖြစ်များ။"])

s(87,"Pectus Excavatum", key=True,
  points=["ရင်ဘတ်အရိုး အတွင်းဘက် ချိုင့်ဝင်နေတာ","PA မှာ **ညာဘက် heart border မှုန်** ပြီး နှလုံး ဘယ်ဘက် ရွှေ့သလို ထင်ရ"],
  trap=["Pectus excavatum ကို **RML consolidation** လို့ မဖတ်မိပါစေနဲ့ — lateral film က အဖြေပေးတယ်။"])

s(88,"Lobar Pneumonia — CXR", key=True,
  points=["**Homogenous opacity** — right upper နဲ့ middle zone မှာ","ဒါက lobar pneumonia ရဲ့ **consolidation**"],
  high=["Lobar pneumonia = lobe တစ်ခုလုံး တညီတည်း ဖြူ + **shift မရှိ** + **air bronchogram ရှိ**"])

s(89,"Lobar Pneumonia — CT",
  points=["Axial CT မှာ right upper lobe segment တစ်ခုမှာ consolidation","Streptococcus pneumoniae ကြောင့်၊ ဖျား/ချောင်းဆိုး ၃ ရက်အကြာ"])

s(90,"Bronchopneumonia — CXR", key=True,
  points=["**Nodules (heterogeneous opacities)** — အဆုတ်အကုန်မှာ ပြန့်နေတယ်"],
  high=["**Lobar = homogenous, lobe တစ်ခုတည်း。 Bronchopneumonia = heterogeneous, patchy, နှစ်ဖက်ပြန့်။**"])

s(91,"Lung Cavity — CXR", key=True,
  points=["Right upper zone မှာ cavity","**Cavity = ring opacity with central lucency**",
          "**Pulmonary TB (အထူးသဖြင့် secondary TB) မှာ အဖြစ်အများဆုံး**"],
  high=["Upper zone cavity = TB အရင်စဉ်းစား။ Cavity ရဲ့ တခြား D/D — abscess, ca lung, Wegener's။"])

s(92,"Multiple Lung Cavities — CT", points=["Axial CT မှာ cavity များစွာ"])

s(93,"Multiple Lung Cavities & Pleural Effusion — CT",
  points=["Coronal reconstruction — နံရံပါး cavity များ နဲ့ ညာဘက် pleural effusion"])

s(94,"RUL Consolidation — Air Bronchograms", key=True,
  points=["အဖြူထဲမှာ **လေပြည့်နေတဲ့ bronchus အမည်းမျဉ်း** ပေါ်နေတာ = air bronchogram"],
  high=["**Air bronchogram ရှိရင် = alveoli ထဲ အရည်ဝင်နေတာ (consolidation)၊ pleural effusion မဟုတ်ဘူး။** အလွန်အရေးကြီး။"])

s(95,"Air Bronchograms — CT", points=["CT မှာ consolidation ထဲက bronchus လမ်းကြောင်း မြင်ရတာ"])

s(96,"Malignant Lung Lesion",
  points=["Mass lesion — အနားသတ် မညီ၊ spiculated"],
  high=["Malignant nodule ရဲ့ လက္ခဏာ — **spiculated margin, > 3 cm, အလျင်မြန် ကြီးထွား, cavitation နံရံထူ**"])

s(97,"Malignant Lung Lesion (ထပ်မံ)", points=["CT နဲ့ CXR တွဲပြထားတဲ့ malignant lesion"])

s(98,"Malignant Lung Lesion — Chest Wall Invasion", key=True,
  points=["Mass က **chest wall ထဲ ကူးဝင်နေတယ်**၊ နံရိုး ပျက်စီးမှု ပါနိုင်တယ်"],
  high=["Chest wall invasion ရှိရင် staging မြင့်တက်ပြီး resectability ကျဆင်းတယ်။"])

s(99,"Pancoast Tumour", key=True,
  core="အဆုတ်ထိပ် (apex) မှာ ဖြစ်တဲ့ tumour။ နေရာကြောင့် လက္ခဏာ ထူးခြားတယ်။",
  points=["**Apex မှာ mass** — apical region က hidden area ဖြစ်လို့ လွတ်သွားတတ်တယ်",
          "Brachial plexus ကို ဖိလို့ **လက်နာခြင်း**","Sympathetic chain ကို ဖိလို့ **Horner's syndrome**",
          "နံရိုး (1st/2nd rib) ပျက်စီးနိုင်တယ်"],
  high=["**Apical opacity + လက်နာ + Horner's syndrome = Pancoast tumour**။ ဒါ classic MCQ scenario။"])

s(100,"Alveolar Cell Carcinoma", key=True,
  points=["Consolidation နဲ့ တူတဲ့ ပုံစံ — **pneumonia လို့ မှားတတ်တယ်**","ဆေးပေးလည်း မပျောက်ဘဲ ကြာရှည်တယ်"],
  high=["Antibiotic ပေးလည်း မပျောက်တဲ့ 'pneumonia' → **alveolar cell carcinoma (adenocarcinoma in situ)** စဉ်းစားပါ။"])

C = {
 "title": "🫁 Radiology 01 — Respiratory (Chest X-ray)",
 "subtitle": "Slide ၁၀၀ လုံး · MCQ အတွက် High-Yield · ဘယ်ဘက်မှာ ပုံ၊ ညာဘက်မှာ ရှင်းပြချက်",
 "top": [
   "**Density အစဉ်: Air → Fat → Fluid/Soft tissue → Calcium → Metal** (မည်းမှ ဖြူ)。 **Fluid, blood, muscle က density တူ**",
   "**Technical စစ်ရန် ၅ ချက်: Name/Date · Marker · Inspiration · Rotation · Penetration**",
   "**Penetration မှန် = နှလုံးထဲကနေ lower thoracic vertebrae မြင်ရ**",
   "**Rotation မရှိ = spinous process က clavicle နှစ်ဖက်နဲ့ အကွာအဝေး တူ**",
   "**Adult CTR > 50% = cardiomegaly (PA film မှာသာ)。 Infant AP = 60% မကျော်ရ**",
   "**Thymic shadow — မွေးကတည်းက ရှိ၊ ၂–၈ နှစ်ကြား ပျောက်**",
   "**ညာ heart border = Right atrium · ဘယ် heart border = Left ventricle**",
   "**ဘယ် hilum က ညာထက် ပိုမြင့်။ ညာဘက် hilum ဘယ်တော့မှ မမြင့်ရ**",
   "🔴 **Pneumothorax = မည်း + shift မရှိ  ·  Atelectasis = ဖြူ + ရောဂါဘက်ကို ဆွဲ**",
   "**Consolidation = shift မရှိ + air bronchogram ရှိ。 Collapse = shift ရှိ**",
   "**LVF = A**lveolar oedema (bat wing) · **B**-Kerley B lines · **C**ardiomegaly · **D**ilated upper lobe veins · **E**ffusion နှစ်ဖက်",
   "**Bilateral hilar enlargement = Sarcoidosis / Lymphoma  ·  Unilateral = Malignancy / TB / PA aneurysm**",
   "**Cannon balls = haematogenous metastasis  ·  Tramline/ring shadows = bronchiectasis**",
   "**Calcified pleural plaque = Asbestosis  ·  Unilateral hyperlucent lung = MacLeod's**",
   "**Cavity + air crescent + ရွေ့နိုင် = Aspergilloma。 Upper zone cavity = TB**",
   "**Gas under diaphragm (erect) = perforated viscus。 ဘယ်ဘက် fundal gas က normal**",
   "**Apical mass + လက်နာ + Horner's = Pancoast tumour**",
 ],
 "foot": "Source: '01 Respiratory' deck ၊ slide ၁၀၀ လုံးကို တိုက်ရိုက်ဖတ်ပြီး ရေးသားထားသည် (2026-09-13)။ Gemini မသုံးပါ — TASTE #75။ slide ပေါ်မှာ တကယ်ရေးထားတာကိုသာ ရေးထားပြီး၊ ဖြည့်စွက် မှတ်ချက်များကို 🌟 Exam အကွက်တွင် ခွဲပြထားသည်။",
 "slides": S,
}
json.dump(C, open("/private/tmp/claude-501/-Users-sky-Desktop-antigravity-claude-school-lectures/f1931584-87a9-4b8f-beae-ef994ae3c3d8/scratchpad/c01.json","w",encoding="utf-8"), ensure_ascii=False)
print("slides with teaching:", len(S), "| key slides:", sum(1 for v in S.values() if v.get("key")))
