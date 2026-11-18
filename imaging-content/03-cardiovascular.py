# -*- coding: utf-8 -*-
# 03 Cardiovascular — 116 slides. Claude reads the slides, Claude writes the Myanmar (TASTE #75).
# Rule: only what is ON the slide goes in points[]. Added exam knowledge goes in high[] (🌟 box).
import json
S = {}
def s(n, t, core=None, points=None, high=None, trap=None, key=False):
    S[str(n)] = {k: v for k, v in
                 dict(t=t, core=core, points=points or [], high=high or [], trap=trap or [], key=key).items() if v}

s(1,"Cardiovascular System — မိတ်ဆက်",
  core="နှလုံးသွေးကြောစနစ်ကို ပုံရိပ်ဖော်နည်း lecture။",
  points=["Dr. Moe Phyu Zaw","Senior Consultant / Associate Professor",
          "Department of Radiology & Imaging, Yangon General Hospital"])

s(2,"Plain Chest PA Film ရိုက်နည်း", key=True,
  core="PA film ရဲ့ စံ setting ၃ ချက်။ ဒီကိန်းဂဏန်းတွေ တိုက်ရိုက် မေးတတ်တယ်။",
  points=["လူနာက မတ်တတ်ရပ်၊ ရင်ဘတ်ကို ဖလင်နဲ့ ကပ်ထား၊ လက်နှစ်ဖက် ခါးမှာထောက်",
          "**FFD = 6 feet (1.85 m)** — Focus-to-Film Distance","**Full inspiration** — အသက်အပြည့်ရှူသွင်းပြီး ရိုက်",
          "**Centering at T5** — T5 အရိုးဆစ်မှာ ချိန်"],
  high=["FFD ကို ၆ ပေ ထားရတဲ့ အကြောင်းရင်း — **အဝေးကြီးကနေ ရိုက်မှ နှလုံးပုံ အချဲ့ခံရတာ အနည်းဆုံး** ဖြစ်ပြီး အရွယ်အစား မှန်တယ်။"])

s(3,"Chest AP (Supine) Film ရိုက်နည်း", key=True,
  core="အိပ်ရာထဲက မထနိုင်တဲ့ လူနာအတွက်။ အနီးကပ် ရိုက်ရတာမို့ **နှလုံး ပိုကြီးပြီး မြင်ရတယ်**။",
  points=["လူနာက ပက်လက်အိပ် (supine)၊ ဖလင်က ကျောအောက်မှာ","**FFD = 48 လက်မ (၄ ပေ)** — PA ထက် ပိုနီး"],
  high=["အကွာအဝေး နီးလေ **magnification များလေ**။ ဒါကြောင့် **AP film မှာ cardiomegaly လို့ မဆိုရ** — ဒါ အမေးများဆုံး ထောင်ချောက်။"],
  trap=["AP film မှာ CTR ၅၀% ကျော်တာ ပုံမှန်ပါ။ Film က AP လား PA လား **အရင်ကြည့်ပြီးမှ** နှလုံးအရွယ် ဆုံးဖြတ်ပါ။"])

s(4,"Modalities of Imaging — စက် ၆ မျိုး", key=True,
  core="နှလုံးကို ကြည့်လို့ရတဲ့ နည်းလမ်း ၆ မျိုး။ စာရင်းလိုက် မေးတတ်တယ်။",
  points=["1. **CXR**","2. **Echo** — Transoesophageal echo · Contrast echo · Stress echo",
          "3. **Radionuclide imaging**","4. **CT**","5. **MRI**","6. **Angio** (angiography)"],
  high=["**Echo က နှလုံးအတွက် ပထမဆုံး ရွေးစရာ** — ရောင်ခြည်မပါ၊ valve နဲ့ chamber ရဲ့ လှုပ်ရှားမှုကို တိုက်ရိုက်မြင်ရ။",
        "**Coronary artery ကို တိုက်ရိုက်ကြည့်ချင်ရင် angiography** — ဒါက gold standard။"])

s(5,"နှလုံး Chamber များကို ပုံပေါ်မှာ ရှာနည်း",
  core="Chamber တစ်ခုချင်းစီက CXR ရဲ့ ဘယ်နားမှာ ရှိလဲ ဆိုတာကို အရောင်ခြယ်ပြထားတယ်။",
  points=["အပေါ်ဘယ် — PA film ၄ ချပ်ပေါ်မှာ chamber တစ်ခုစီ အရောင်ခြယ်ပြထား",
          "အပေါ်ညာ — Lateral film၊ Right Ventricle · Left Ventricle · Left Atrium အနေအထား",
          "အောက်ဘယ် — Coronary artery ပုံ — **RCA · LCX · LAD**","အောက်ညာ — Cardiac MRI (cine နဲ့ real-time)"],
  high=["Coronary artery ကြီး ၃ ခု — **LAD · LCX · RCA**။ ဒီ ၃ ခုက နှလုံးသွေးကြောပိတ်ရဲ့ အခြေခံ။"])

s(6,"Angiography · Echo · Nuclear Imaging",
  core="သွေးကြောထဲ ပြွန်ထည့်ပြီး ရိုက်တာ (angio)၊ အသံလှိုင်း (echo)၊ ဓာတ်ရောင်ခြည်ဆေး (nuclear) — ၃ မျိုးကို ယှဉ်ပြထား။",
  points=["အပေါ်ဘယ် — ပြွန်ထည့်တဲ့ နေရာပုံ — **femoral artery နဲ့ radial artery**",
          "အပေါ်ညာ — Coronary angiogram ၆ ချပ်","အောက်ဘယ် — Echo (colour Doppler) နဲ့ 3D echo",
          "အောက်ညာ — **99mTc SPECT** နဲ့ **Flurpiridaz F18 PET** — အရောင်စုံ myocardial perfusion ပုံ"],
  high=["Nuclear imaging က **ကြွက်သားထဲ သွေးရောက်မရောက် (perfusion)** ကို ပြတယ် — ပုံသဏ္ဌာန်မဟုတ်ဘဲ **လုပ်ဆောင်ချက်** ကို ကြည့်တာ။"])

s(7,"Heart — Anterior Exposure (အနာတမီ)",
  core="ရင်ဘတ်ကို ရှေ့ကနေ ဖွင့်ကြည့်ရင် မြင်ရမယ့် အစီအစဉ်။ **ရှေ့ဆုံးမှာ RV၊ ဘယ်ဘက်စွန်းမှာ LV**။",
  points=["Aortic arch — အပေါ်ဆုံး","Pul trunk (pulmonary trunk) — aorta ရဲ့ အောက်ဘယ်ဘက်",
          "RA — ညာဘက်","RV — ရှေ့ဘက်အလယ်","LV — ဘယ်ဘက်စွန်း"],
  high=["**RV က ရင်ဘတ်နံရံနဲ့ အနီးဆုံး (ရှေ့ဆုံး)** — ဒါကြောင့် lateral film မှာ RV က sternum နောက်ကပ်နေတာ။"])

s(8,"PA Film ကို ဖတ်နည်း — အနားသတ် တစ်ခုချင်း", key=True,
  core="PA film မှာ နှလုံးရဲ့ အနားသတ်ကို **ဘယ် chamber က ဖန်တီးလဲ** ဆိုတာ အလွတ်မှတ်ရမယ်။",
  points=["ညာဘက် အထက် — Pul artery (pulmonary artery)","ဘယ်ဘက် အထက် — Aortic arch နဲ့ Pul artery",
          "**ညာဘက် အနားသတ် — Rt atrium**","**ဘယ်ဘက် အနားသတ် — Lt ventricle**",
          "အောက်ဘက်အလယ် — Rt ventricle (အနားသတ် မဖန်တီးဘူး)"],
  high=["🔴 **PA film မှာ ညာအနားသတ် = Right Atrium၊ ဘယ်အနားသတ် = Left Ventricle။**",
        "**Right Ventricle က PA film မှာ အနားသတ် မဖန်တီးဘူး** — ရှေ့မှာ ရှိလို့။ RV ကြည့်ချင်ရင် **lateral film**။"])

s(9,"Lateral Film ကို ဖတ်နည်း", key=True,
  core="Lateral မှာ **ရှေ့ဘက်က RV၊ နောက်ဘက်က LA နဲ့ LV**။ PA နဲ့ ပေါင်းမှ chamber ၄ ခုလုံး ခွဲလို့ရ။",
  points=["RV — sternum (ရင်ညွန့်ရိုး) နောက်ကပ်လျက် **ရှေ့ဘက်**",
          "LA — **အထက်နောက်ဘက်**","LV — **အောက်နောက်ဘက်**"],
  high=["**RV ကြီးရင် sternum နောက်က နေရာလွတ် (retrosternal space) ပျောက်သွားတယ်။**",
        "**LV ကြီးရင် အနားသတ်က နောက်ဘက် spine ဆီ ကျော်ထွက်လာတယ်။**"])

s(10,"Lateral View — အနားသတ်နဲ့ IVC",
  core="Lateral မှာ မှတ်ရမယ့် အနားသတ် ၃ ခုနဲ့ ပုံမှန် အနက်ရောင် ဖြစ်ရမယ့် နေရာ။",
  points=["ဘယ်ဘက်ပုံ — **border of left atrium** · **border of left ventricle** · **IVC** ကို မြှားနဲ့ ပြထား",
          "ညာဘက်ပုံ — မြှားကြီးက အောက်နောက်ဘက်ကို ညွှန်၊ စာတန်း **\"Lungs become more radiolucent\"**",
          "ဆိုလိုတာ — အောက်နောက်ဘက် ဆင်းလေလေ အဆုတ် ပိုမည်းလေလေ (ပုံမှန်)"],
  high=["Lateral မှာ **အောက်နောက်ပိုင်း (spine ရှေ့) က အောက်ဆင်းလာလေ ပိုမည်းရမယ်။** ဒီနေရာ **ဖြူနေရင် ပုံမှန်မဟုတ်** — lower lobe collapse၊ effusion၊ LV ကြီးနေတာ ဖြစ်နိုင်။"])

s(11,"Cardiothoracic Ratio (CTR)", key=True,
  core="နှလုံးအကျယ်ကို ရင်ဘတ်အတွင်း အကျယ်ဆုံးနဲ့ စားတာ။ **ပုံမှန် ၅၀% အောက်**။",
  points=["အနီရောင်မျဉ်း — နှလုံးရဲ့ အကျယ် (midline ကနေ ဘယ်/ညာ အစွန်းအထိ ပေါင်း)",
          "အစိမ်းရောင်မျဉ်း — **maximum internal thoracic diameter** (ရင်ဘတ်အတွင်း အကျယ်ဆုံး)",
          "စာတန်း — **Normal < 50%**"],
  high=["CTR ကို **PA film မှာပဲ တိုင်းလို့ရတယ်။ AP မှာ မရဘူး။**",
        "တွက်နည်း — **နှလုံးအကျယ် ÷ ရင်ဘတ်အတွင်းအကျယ် × 100**"])

s(12,"Chamber တစ်ခုချင်း ကြီးလာရင် ဘယ်နားလဲ", key=True,
  core="Chamber ၄ ခုကို PA film ပေါ်မှာ အရောင်ခြယ်ပြထားတယ် — တစ်ခုစီ ကြီးလာရင် ဘယ်အနားသတ် ပြောင်းလဲ ဆိုတာ မှတ်ဖို့။",
  points=["အပေါ်ဘယ် — **Left Atrium** နဲ့ **Left Atrial Appendage** (အလယ်၊ နှလုံးအထဲမှာ)",
          "အပေါ်ညာ — **Right Atrium** (ညာဘက်အနား)","အောက်ဘယ် — **Left Ventricle** (ဘယ်ဘက်အနား၊ အောက်ဆုံး apex)",
          "အောက်ညာ — **Right Ventricle** (အလယ်ရှေ့၊ diaphragm ပေါ်မှာ ကပ်)"],
  high=["LA က နှလုံးရဲ့ **အလယ်/အနောက်ဘက်** မှာ ရှိလို့ ကြီးလာရင် **အနားသတ် မထွက်ဘဲ အလယ်မှာ ဖြူလာတယ် (double density)**။"])

s(13,"Valve များရဲ့ အနေအထား နဲ့ Pacemaker",
  core="Valve ၄ ခု ဘယ်နားမှာလဲ၊ pacemaker ကြိုးက ဘယ်လမ်းကြောင်းသွားလဲ ဆိုတာ ပြထားတယ်။",
  points=["အပေါ်ဘယ် — Lateral film ပေါ် chamber အရောင်ခြယ်","အပေါ်အလယ် — PA နဲ့ lateral ပေါ်မှာ **AV · PV · MV · TV** valve ၄ ခုကို မျဉ်းဆွဲပြထား",
          "အောက် — Pacemaker ထည့်ထားတဲ့ CXR ၂ ချပ် (မြှားနဲ့ lead ကို ညွှန်)",
          "အောက်ညာ — Pacemaker ပုံကြမ်း — subclavian vein → SVC → RA/RV၊ lead အဖျား active (screw) နဲ့ passive (hook)"],
  high=["Pacemaker lead က **subclavian vein → SVC → Right Atrium → Right Ventricle** သွားတယ်။ Lead အဖျားက **ညာဘက်မှာပဲ ရှိရမယ်** — ဘယ်ဘက်ရောက်နေရင် မှားနေတာ။"])

s(14,"Heart Size & Shape — CT Ratio", key=True,
  core="CT Ratio ဆိုတာ **နှလုံးအရွယ်ကို ရင်ဘတ်အတွင်းအချင်းနဲ့ ရာခိုင်နှုန်းအဖြစ် တွက်တာ**။ အများဆုံး ၅၀%။",
  points=["**CT Ratio** — percentage of heart size with respect to internal thoracic diameter",
          "**Maximum — 50%**","**နိုမွန်ကလေး (neonate) နဲ့ သက်ကြီးရွယ်အို မှာ တက်တယ်** (ပိုကြီးတာ ပုံမှန်)"],
  high=["ကိန်းဂဏန်း ၃ ခု တွဲမှတ် — **လူကြီး ၅၀%** · **ကလေး (PA film) ၅၅%** · **နိုမွန်/AP film ၆၀%**။"],
  trap=["နှလုံးကြီးနေတိုင်း ရောဂါမဟုတ်ဘူး — **နိုမွန်၊ အဘိုးအဘွား၊ AP film၊ အသက်မပြည့်ရှူထားတဲ့ film** တွေမှာ ကြီးပြီး မြင်ရတယ်။"])

s(15,"Heart Diseases — အမျိုးအစား ခွဲခြားခြင်း", key=True,
  core="နှလုံးရောဂါကို ကြီးကြီးမားမား **၂ မျိုး** ခွဲ — မွေးရာပါ (congenital) နဲ့ ရရှိလာတာ (acquired)။",
  points=["**Congenital Heart disease** — Acyanotic (ပြာမနေ) · Cyanotic (ပြာနေ)",
          "**Acquired Heart disease** — Coronary heart disease · Myocardial heart disease · Valvular heart disease · Pericardial disease"],
  high=["ဒီ classification က lecture တစ်ခုလုံးရဲ့ အရိုးစု။ နောက်က slide တွေက ဒီ အကိုင်းအခက်တွေကို တစ်ခုချင်း ဖြည့်သွားတာ။"])

s(16,"Congenital Heart Disease ကို ချဉ်းကပ်နည်း — ၅ ဆင့်", key=True,
  core="🔴 **ဒါက ဒီ lecture ရဲ့ အနှစ်ချုပ်ပါ။** မွေးရာပါ နှလုံးရောဂါကို CXR နဲ့ ခွဲဖို့ ဒီ ၅ ဆင့် အစဉ်လိုက် ကြည့်ရမယ်။",
  points=["**History — Acyanosis လား Cyanosis လား** (ပြာလား မပြာလား)","**PA နဲ့ Lateral chest ရိုက်ပြီး —**",
          "1. **Situs** — အင်္ဂါတွေ ဘယ်/ညာ မှန်လား","2. **Side of Aortic Arch** — aortic arch က ဘယ်ဘက်လား ညာဘက်လား",
          "3. **Heart size — chamber enlargement** — ဘယ် chamber ကြီးလဲ","4. **Pulmonary vascularity** — အဆုတ်သွေးကြော များလား နည်းလား",
          "5. **Bone and soft tissue changes** — အရိုးနဲ့ အသား ပြောင်းလဲမှု"],
  high=["🔴 **ဒီ ၅ ဆင့်ကို အစဉ်လိုက် အလွတ်ရအောင် ကျက်ပါ။** Slide 17 ကနေ 92 အထိ တစ်ခုချင်း ဖွင့်ပြသွားတာပါ။",
        "အဓိက ဆုံးဖြတ်ချက် ၂ ခု — **ပြာလား မပြာလား** နဲ့ **အဆုတ်သွေးကြော များလား နည်းလား**။ ဒီ ၂ ခု ပေါင်းလိုက်ရင် ရောဂါက အုပ်စု ၄ စုထဲ ကျသွားတယ်။"])

s(17,"အဆင့် ၁ — SITUS",
  core="Situs ဆိုတာ **ခန္ဓာကိုယ်အတွင်းအင်္ဂါတွေရဲ့ ဘယ်/ညာ အစီအစဉ်**။ ပထမဆုံး ကြည့်ရမယ့် အချက်။",
  points=["ခေါင်းစဉ် slide — **1. SITUS**"])

s(18,"Situs အမျိုးအစား ၃ မျိုး", key=True,
  core="**Solitus = ပုံမှန်။ Inversus = အကုန် ပြောင်းပြန်။ Ambiguous = ဘယ်ညာ မခွဲရ၊ အန္တရာယ်အရှိဆုံး။**",
  points=["**Situs Solitus** — ပုံမှန်။ ညာအဆုတ် ၃ lobe၊ ဘယ်အဆုတ် ၂ lobe၊ အသည်း ညာဘက်၊ အစာအိမ်နဲ့ ဘေလုံး ဘယ်ဘက်",
          "**Situs Inversus** — အားလုံး မှန်ထဲကလို ပြောင်းပြန်။ အသည်း ဘယ်ဘက်၊ အစာအိမ် ညာဘက်",
          "**Situs Ambiguous** — bilateral right morphology (နှစ်ဖက်လုံး ညာလို၊ trilobed) သို့ bilateral left morphology (နှစ်ဖက်လုံး ဘယ်လို၊ bilobed)၊ အသည်းက အလယ်မှာ၊ ဘေလုံး မရှိ/များနေ"],
  high=["**Situs Inversus Totalis + bronchiectasis + sinusitis = Kartagener syndrome**။ အမေးများ။",
        "**Situs Ambiguous (heterotaxy) မှာ မွေးရာပါ နှလုံးရောဂါ ဖြစ်နိုင်ခြေ အမြင့်ဆုံး။** Solitus/Inversus က များသောအားဖြင့် ကောင်းတယ်။"],
  trap=["Situs ကို ဆုံးဖြတ်ဖို့ **နှလုံးကို မကြည့်ရဘူး — အစာအိမ်လေပူဖောင်း (gastric bubble) နဲ့ အသည်း ဘယ်ဘက်မှာလဲ ကြည့်ရတယ်။** နှလုံးအနေအထားက သီးခြား အချက်တစ်ခု။"])

s(19,"Situs Solitus with Dextrocardia",
  core="အင်္ဂါတွေက ပုံမှန် (solitus) ဒါပေမဲ့ **နှလုံးကပဲ ညာဘက် ရောက်နေတာ**။ ဒါက အန္တရာယ်ရှိတဲ့ အမျိုးအစား။",
  points=["CXR PA","နှလုံးက **ညာဘက်** မှာ ရှိနေ","မြှားနဲ့ ညွှန်ပြထား","အောက်စာတန်း — Situs Solitus with Dextrocardia"],
  high=["**Situs inversus + dextrocardia = ကောင်းတယ်** (အားလုံး လိုက်ဖက်နေလို့)။",
        "**Situs solitus + dextrocardia = မကောင်းဘူး** — မွေးရာပါ နှလုံးရောဂါ **၉၀%** အထိ ပါတတ်တယ်။"])

s(20,"CT ပေါ်မှာ Chamber ၄ ခု",
  core="CT axial ပေါ်မှာ chamber ၄ ခုကို အမည်တပ်ပြထားတယ် — ရှေ့ကနေ နောက်ကို RV → LV၊ RA → LA။",
  points=["Contrast CT axial","**RV** — အရှေ့ဘက်ဆုံး","**LV** — အပေါ်ဘယ်","**RA** — အလယ်ညာ","**LA** — အနောက်ဘက်"],
  high=["**အနောက်ဆုံးက LA၊ အရှေ့ဆုံးက RV။** ဒါကြောင့် LA ကြီးရင် **oesophagus (အစာပြွန်) ကို နောက်ဘက် တွန်းတယ်** (slide 69)။"])

s(21,"အဆင့် ၂ — Side of Aortic Arch",
  core="Aortic arch က ဘယ်ဘက်မှာလား ညာဘက်မှာလား ကြည့်တာ — ဒါက မွေးရာပါရောဂါရဲ့ အရေးကြီးတဲ့ သဲလွန်စ။",
  points=["ခေါင်းစဉ် slide — **2. Side of Aortic Arch**"])

s(22,"Right-sided Aortic Arch — CXR", key=True,
  core="ပုံမှန်ဆို aortic knuckle က **ဘယ်ဘက်** မှာ။ ညာဘက်မှာ တွေ့ရင် မွေးရာပါ ရောဂါ သံသယရှိရမယ်။",
  points=["CXR PA","မြှားနဲ့ စာတန်း — **Rt sided aortic arch**","Trachea (လေပြွန်) က **ဘယ်ဘက်ကို** တွန်းခံရ"],
  high=["**Right-sided aortic arch ရဲ့ အဖြစ်များဆုံး တွဲရောဂါ — Tetralogy of Fallot (၂၅%)**၊ ပြီးရင် truncus arteriosus။",
        "Trachea ဘယ်ဘက် ရွေ့နေရင် arch က ညာဘက် — ဒါက အမြန်ဆုံး သဲလွန်စ။"])

s(23,"Right-sided Aortic Arch — CT",
  core="CXR မှာ သံသယရှိရင် CT နဲ့ အတည်ပြုတယ်။ Aorta က trachea ရဲ့ ညာဘက်ကနေ ဖြတ်နေတာ မြင်ရတယ်။",
  points=["Contrast CT axial (window ပြင်းထား)","Aorta က **trachea ရဲ့ ညာဘက်** မှာ","အလယ်မှာ trachea အနက်ကွက်"])

s(24,"အဆင့် ၃ — Heart Size and Chamber Enlargement",
  core="နှလုံး ကြီးလား၊ ကြီးရင် **ဘယ် chamber** ကြီးလဲ ခွဲတာ။",
  points=["ခေါင်းစဉ် slide — **3. HEART SIZE AND CHAMBER ENLARGEMENT**"])

s(25,"LA နဲ့ RA Enlargement", key=True,
  core="**LA ကြီးရင် အလယ်မှာ အရိပ်ထပ်ပြီး bronchus ကို အပေါ်တွန်း။ RA ကြီးရင် ညာအနားသတ် ပိုဖောင်းထွက်။**",
  points=["**LA enlargement — အချက် ၄ ချက်**","· **Double Rt heart border** (ညာအနားသတ် ၂ ထပ်)",
          "· **Elevation of the Lt main bronchus** (ဘယ် bronchus အပေါ်တက်)","· **Splaying of carina** (carina အက်ကျယ်လာ)",
          "· **Enlargement of Lt atrial appendage**","ပုံကြမ်းမှာ — increased density၊ LA appendage၊ displacement of descending aorta (ငယ်ရွယ်သူမှာသာ တန်ဖိုးရှိ)",
          "**RA enlargement** — **Lateral prominence of Rt heart border with an increased convexity**",
          "ပုံကြမ်း — midline ကနေ **1/3 ထက်ပို** ထွက်နေရင် RA ကြီးတယ်"],
  high=["🔴 **LA enlargement ရဲ့ ၄ ချက်ကို အလွတ်ကျက်** — MCQ မှာ စာရင်းလိုက် မေးတယ်။",
        "**Carina angle ပုံမှန် ၆၀–၇၅ ဒီဂရီ။ ၉၀ ကျော်ရင် LA ကြီးနေပြီ။**",
        "LA ကြီးတဲ့ အဖြစ်များဆုံး အကြောင်းရင်း — **Mitral Stenosis**။"])

s(26,"LV Enlargement", key=True,
  core="**LV ကြီးရင် နှလုံးက ဘေးကို ရော အောက်ကို ရော ချဲ့ထွက်တယ်** — apex က diaphragm အောက် နစ်သွားတယ်။",
  points=["**Increase CT ratio**","**Heart — enlarged laterally & inferiorly** (ဘေးကို နဲ့ အောက်ကို)",
          "ပုံကြမ်း ၂ ခု — PA မှာ ဘယ်အနားသတ် ဘေးထွက်၊ lateral မှာ နောက်ဘက် spine ဆီ ကျော်"],
  high=["**LV = ဘေး + အောက် (down and out)။ RV = ဘေး + အပေါ် (up and out)။** ဒီ ၂ ခု ခွဲမေးတတ်တယ်။",
        "LV ကြီးရဲ့ အကြောင်းရင်း — **hypertension · aortic stenosis/regurgitation · mitral regurgitation · cardiomyopathy**။"])

s(27,"RV Enlargement", key=True,
  core="**RV ကြီးရင် နှလုံးက ဘေးကို ရော အပေါ်ကို ရော တက်တယ်** — apex က diaphragm ကနေ မြောက်တက်လာတယ်။",
  points=["**Heart — enlarged laterally & upward** (ဘေးကို နဲ့ အပေါ်ကို)",
          "ပုံကြမ်း ၂ ခု — PA မှာ နှလုံး ဘောလုံးပုံ၊ lateral မှာ sternum နောက် နေရာလွတ် ပြည့်သွား"],
  high=["Lateral film မှာ **retrosternal space (sternum နောက်က အနက်) ပြည့်သွားရင် RV ကြီးနေတာ။** ဒါ အတည်ပြုချက် အကောင်းဆုံး။",
        "RV ကြီးရဲ့ အကြောင်းရင်း — **pulmonary hypertension · pulmonary stenosis · ASD · Tetralogy of Fallot**။"])

s(28,"နှလုံး အလွန်အမင်း ကြီးခြင်း — အကြောင်းရင်း ၄ ခု", key=True,
  core="နှလုံးက **အလွန်ကြီး (marked cardiomegaly)** ဆိုရင် အကြောင်းရင်း ၄ ခုပဲ ရှိတယ်။",
  points=["1. **Cardiomyopathy**","2. **Pericardial Effusion**","3. **Multivalvular heart disease**","4. **Ebstein's anomaly**"],
  high=["🔴 **ဒီ ၄ ခုက စာရင်းလိုက် အမေးအများဆုံး။** နောက် slide ၄ ခုက တစ်ခုချင်း ရှင်းပြသွားတယ်။",
        "ဒီထဲမှာ **Ebstein's anomaly တစ်ခုတည်းက မွေးရာပါ (congenital)**။ ကျန် ၃ ခုက acquired။"])

s(29,"Dilated Cardiomyopathy — CXR",
  core="နှလုံးကြွက်သား အားနည်းပြီး **နှလုံးတစ်ခုလုံး ပုံကြီးချဲ့သလို ဖောင်းလာတာ**။",
  points=["CXR PA","နှလုံးက ဘေးနှစ်ဖက်လုံး ကြီးကျယ်နေ (globular/ball ပုံ)","CTR အလွန်များနေ",
          "အဆုတ်အောက်ပိုင်းမှာ မှုန်ဝါးမှု အနည်းငယ်","အောက်စာတန်း — Dilated Cardiomyopathy"])

s(30,"Cardiomyopathy ရဲ့ အကြောင်းရင်း ၆ ခု", key=True,
  core="နှလုံးကြွက်သား ပျက်စီးစေတဲ့ အကြောင်းရင်း ၆ ခု။",
  points=["1. **Alcoholism** (အရက်)","2. **Coronary artery disease**","3. **Collagen-vascular disease**",
          "4. **Myocarditis** — e.g. rheumatic","5. **Amyloidosis**","6. **Nutritional** — e.g. **Beriberi**"],
  high=["မြန်မာနိုင်ငံအတွက် သတိထားစရာ ၂ ခု — **အရက်** နဲ့ **Beriberi (thiamine/B1 ချို့တဲ့မှု)**။ ဒီ ၂ ခုက ကုလို့ရတယ်။"])

s(31,"Pericardial Effusion — CXR", key=True,
  core="နှလုံးအိတ်ထဲ အရည်ဝင်တာ။ CXR မှာ နှလုံးက **ရေဘူးပုံ/တဲပုံ (water-bottle heart)** ဖြစ်သွားတယ်။",
  points=["CXR PA","နှလုံးအရိပ် ကြီးကျယ်ပြီး **အနားသတ် ချောမွေ့နေ**","ပုံမှန် နှလုံးမှာ မြင်ရတဲ့ ကွေးကောက်မှုတွေ ပျောက်နေ",
          "အောက်စာတန်း — Pericardial Effusion"],
  high=["**Cardiomyopathy နဲ့ pericardial effusion ကို CXR နဲ့ ခွဲမရဘူး — Echo လုပ်မှ ရတယ်။** ဒါ အမေးများ။",
        "Effusion မှာ နှလုံးက ကြီးပေမဲ့ **အဆုတ်သွေးကြောက ပုံမှန်ကျန်တယ်** (failure မဟုတ်လို့)။"])

s(32,"Pericardial Effusion — CT",
  core="CT မှာ နှလုံးပတ်လည် အရည်လွှာကို **တိုင်းလို့တောင် ရတယ်**။",
  points=["Contrast CT axial","နှလုံးပတ်လည်မှာ အရည်လွှာ (နှလုံးထက် ပိုမည်း)",
          "အတိုင်းအတာ ၂ ခု — **37.88 mm** နဲ့ **33.35 mm**"],
  high=["Pericardium ပုံမှန် ထူ **၂ mm အောက်**။ ဒီပုံမှာ ၃၀ mm ကျော် — အလွန်များတဲ့ effusion။"])

s(33,"Pericardial Effusion ရဲ့ အကြောင်းရင်း ၇ ခု", key=True,
  core="နှလုံးအိတ်ထဲ ရေဝင်စေတဲ့ အကြောင်းရင်း ၇ ခု — စာရင်းလိုက် မေးတယ်။",
  points=["1. **Viral pericarditis**","2. **Collagen-vascular disease** — e.g. lupus","3. **Uremia** (ကျောက်ကပ် ပျက်)",
          "4. **TB**","5. **Trauma**","6. **Post myocardial infarction**","7. **Metastasis**"],
  high=["မြန်မာနိုင်ငံမှာ **TB က အဓိက အကြောင်းရင်း** — မမေ့ပါနဲ့။",
        "Post-MI pericarditis ကို **Dressler's syndrome** လို့ခေါ်တယ် (MI ပြီး ရက်သတ္တပတ်အနည်းငယ်အကြာ)။"])

s(34,"Hydropneumopericardium",
  core="နှလုံးအိတ်ထဲ **အရည်ရော လေရော** ရှိတာ — ဒါကြောင့် **မျဉ်းဖြောင့် (air-fluid level)** ပေါ်တယ်။",
  points=["CXR","နှလုံးအရိပ် ကြီးကျယ်နေ","အိတ်ထဲမှာ လေ (အမည်း) နဲ့ အရည် (အဖြူ) ခွဲနေ",
          "အောက်စာတန်း — Hydropneumopericardium"],
  high=["**Hydro = ရေ၊ Pneumo = လေ၊ Pericardium = နှလုံးအိတ်။** အကြောင်းရင်း — ဒဏ်ရာ၊ ခွဲစိတ်မှု၊ အစာပြွန်ပေါက် (fistula)။"])

s(35,"Pneumopericardium — CXR နဲ့ CT",
  core="နှလုံးအိတ်ထဲ **လေ** ဝင်နေတာ။ နှလုံးပတ်လည်မှာ အနက်ရောင် အနားကွပ် မြင်ရတယ်။",
  points=["A — CXR PA၊ မြှားနဲ့ ညွှန်ထား","B — Lateral film၊ မြှားနဲ့ ညွှန်ထား",
          "C — CT axial၊ နှလုံးအထက်မှာ လေအလွှာ (အနက်) ကို မြှားနဲ့ ညွှန်ထား"],
  high=["**Pneumopericardium နဲ့ pneumomediastinum ခွဲနည်း** — pericardium က aortic arch အထက်ကို **မကျော်ဘူး**၊ mediastinal လေကတော့ လည်ပင်းအထိ တက်သွားတယ်။"])

s(36,"Ebstein's Anomaly — ဖွဲ့စည်းပုံ",
  core="Tricuspid valve က **အောက်ဘက်ကို ရွေ့ကျနေတာ**။ ဒါကြောင့် RA က အလွန်ကြီးပြီး RV က သေးသွားတယ်။",
  points=["ပုံကြမ်း — **Dilated right atrium** · **Atrial septal defect** · **Atrialised right ventricle**",
          "**Displaced septal leaflet of the tricuspid valve** · **Displaced antero-superior leaflet**",
          "**Functionally small right ventricle**","ဒုတိယပုံကြမ်း — Enlarged RA · \"Atrialized\" RV · Downwardly displaced tricuspid valve leaflets",
          "ညာဘက် — CXR မှာ နှလုံး အလွန်ကြီးနေ"],
  high=["Ebstein က **cyanotic + နှလုံးအလွန်ကြီး + အဆုတ်သွေးကြောနည်း** — ဒီ ၃ ခု ပေါင်းရင် Ebstein ပဲ။"])

s(37,"Ebstein's Anomaly — CXR အသေးစိတ်", key=True,
  core="**\"Box-like\" သို့ \"Pumpkin-like\" heart** — ဒါ Ebstein ရဲ့ buzzword။",
  points=["**Downward displacement of dysplastic tricuspid valve**","Right side of the heart includes:",
          "· **Enlarged RA**","· **Enlarged atrialized RV**","· **Small RV**",
          "**Hypoplastic aorta & pulmonary trunk**","**Narrow vascular pedicle**",
          "**\"Box-like\" or \"Pumpkin-like\" heart — cardiomegaly**","**Severe decrease pulmonary vasculature**",
          "**IVC and azygos dilatation due to tricuspid regurgitation**"],
  high=["🔴 **Box-shaped / pumpkin-shaped heart = Ebstein's anomaly.** ဒါ တိုက်ရိုက် မေးတဲ့ buzzword။",
        "မိခင် ကိုယ်ဝန်ဆောင်စဉ် **lithium** သောက်ထားရင် Ebstein ဖြစ်နိုင်ခြေ တက်တယ်။"])

s(38,"Ebstein's Anomaly — ကလေး CXR နဲ့ CT",
  core="ကလေးငယ်မှာ နှလုံးက ရင်ဘတ်တစ်ခုလုံးနီးပါး ဖုံးနေတယ်။",
  points=["ဘယ်ဘက် — ကလေး CXR၊ နှလုံး အလွန်ကြီး","ညာဘက် — CT၊ **RA** အလွန်ကြီးနေတာ အမည်တပ်ထား၊ မြှားနဲ့ valve ကို ညွှန်",
          "စာတန်း — **Large RA and apical displacement of the tricuspid valve leaflets**"])

s(39,"အဆင့် ၄ — PULMONARY VASCULARITY",
  core="အဆုတ်သွေးကြော **များလား နည်းလား** — မွေးရာပါ နှလုံးရောဂါခွဲရာမှာ အဆုံးအဖြတ်ပေးတဲ့ အချက်။",
  points=["ခေါင်းစဉ် slide — **4. PULMONARY VASCULARITY**"])

s(40,"Congestive Heart Failure ရဲ့ အကြောင်းရင်း ၆ ခု", key=True,
  core="နှလုံး ရောင်ရမ်း/အားနည်းမှု ဖြစ်စေတဲ့ အကြောင်းရင်း ၆ ခု။",
  points=["1. **Coronary artery disease**","2. **Hypertension** (သွေးတိုး)","3. **Cardiomyopathy**",
          "4. **Valvular lesions — AS, MS** (aortic stenosis, mitral stenosis)","5. **Left-to-right shunts**","6. **Fluid overload**"],
  high=["အဖြစ်များဆုံး ၂ ခု — **coronary artery disease နဲ့ hypertension**။ ဒီ ၂ ခုက CHF ရဲ့ ၇၀% လောက်။"])

s(41,"အဆုတ်သွေးကြော များခြင်း — Left to Right Shunt ၆ မျိုး", key=True,
  core="သွေးက ဘယ်ဘက်ကနေ ညာဘက် ယိုစီးရင် **အဆုတ်ထဲ သွေးပိုရောက်ပြီး သွေးကြောတွေ ထင်ထင်ရှားရှား ပိုမြင်ရတယ်**။",
  points=["**Congenital Heart Disease (Left to Right Shunt)**","1. **Atrial Septal Defect (ASD)**",
          "2. **Ventricular Septal Defect (VSD)**","3. **Patent Ductus Arteriosus (PDA)**",
          "4. **Aortico-Pulmonary window (AP window)**","5. **Endocardial cushion defect**",
          "6. **Partial anomalous pulmonary venous return**"],
  high=["🔴 **L→R shunt = ပြာမနေဘူး (acyanotic) + အဆုတ်သွေးကြော များတယ်။** ဒီ ပေါင်းစပ်မှုက ASD/VSD/PDA ကို ညွှန်တယ်။",
        "အရင်ဆုံး မှတ်ရမယ့် ၃ ခု — **ASD · VSD · PDA**။ ကျန် ၃ ခုက ရှားတယ်။"])

s(42,"Cephalization — အထက်ပိုင်း သွေးကြော ထင်လာခြင်း", key=True,
  core="ပုံမှန်ဆို **အောက်ပိုင်းသွေးကြော ပိုကြီးရမယ်** (မြေဆွဲအားကြောင့်)။ အထက်ပိုင်းက ညီ သို့ ပိုကြီးလာရင် **ဖိအားတက်နေပြီ**။",
  points=["CXR PA နဲ့ အထက်/အောက် အဆုတ်ကို စက်ဝိုင်းနဲ့ ဝိုင်းပြထား",
          "စာတန်း — **Upper lobe vessels equal to or larger than size of lower lobe vessels = Cephalization**"],
  high=["**Cephalization က pulmonary venous hypertension ရဲ့ အစောဆုံး လက္ခဏာ** — Kerley line တွေ မပေါ်ခင် ပေါ်တယ်။",
        "အဖြစ်များဆုံး အကြောင်းရင်း — **left heart failure** နဲ့ **mitral stenosis**။"])

s(43,"Kerley B Lines",
  core="အဆုတ်အနားစွန်း အောက်ခြေမှာ **pleura ကို ထောင့်မတ်ကျ ထိနေတဲ့ အဖြူမျဉ်းတိုလေးတွေ**။ အရည်စိမ့်ဝင်နေတဲ့ လက္ခဏာ။",
  points=["CXR အနီးကပ် (အဆုတ်အောက်ခြေ)","မြှား ၂ ခုနဲ့ မျဉ်းတိုလေးတွေကို ညွှန်ပြထား",
          "စာတန်း — **Kerley B Lines are short, white lines perpendicular to the pleural surface at the lung base**"],
  high=["**Kerley B = တို · အောက်ခြေ · pleura ကို ထောင့်မတ် ထိ။** ဒီ ၃ ချက် တွဲမှတ်။"])

s(44,"Kerley (Septal) Lines — A · B · C · D", key=True,
  core="Interlobular septa ထူလာလို့ ပေါ်တဲ့ မျဉ်းတွေ။ **Wedge pressure 20–25 mmHg ရောက်မှ ပေါ်တယ်**။",
  points=["**Septal lines (Kerley lines)** — interlobular septa ထင်လာတာ၊ lymphatic ရောင်ခြင်း သို့ အရည်ဝင်ခြင်းကြောင့်",
          "**Pulmonary capillary wedge pressure 20–25 mmHg ရောက်မှ ပေါ်တယ်**",
          "**Kerley A** — ၂–၆ စင်တီမီတာ ရှည်၊ စောင်းနေ၊ **၁ mm အောက် ပါး**၊ hila ဆီ ဦးတည်၊ အထက်ပိုင်း",
          "**Kerley B** — ၁–၂ စင်တီမီတာ၊ အနားစွန်း၊ pleura ကို ထောင့်မတ်ကျ၊ **အဆုတ်အောက်ခြေ**",
          "**Kerley C** — မျဉ်းတိုတိုတွေ၊ pleura အထိ မရောက်၊ hila ကနေလည်း မထွက်",
          "**Kerley D** — Kerley B နဲ့ အတူတူ၊ ဒါပေမဲ့ **lateral film မှာ retrosternal air gap ထဲ** မြင်ရတာ"],
  high=["🔴 **Kerley B ကို အသုံးအများဆုံး** — ရှည် ၁–၂ စင်တီမီတာ၊ အောက်ခြေ၊ pleura ထိ။ MCQ မှာ ဒီ ၃ ချက်နဲ့ မေးတယ်။",
        "Kerley A တွေ့ဖို့ **HRCT က အကောင်းဆုံး** လို့ slide မှာ ရေးထားတယ်။"],
  trap=["Kerley B line က **နှလုံးအားနည်းမှုတစ်ခုတည်း မဟုတ်ဘူး** — lymphangitis carcinomatosa နဲ့ interstitial fibrosis မှာလည်း ပေါ်တယ်။"])

s(45,"Pulmonary Oedema — CXR (၁)",
  core="အဆုတ်ထဲ အရည်ဝင်တာ။ နှလုံးအနားကနေ အပြင်ဘက် ဖြာထွက်တဲ့ **bat-wing (လင်းနို့တောင်ပံ)** ပုံစံ။",
  points=["CXR PA","အဆုတ်နှစ်ဖက်လုံး၊ အထူးသဖြင့် hilum ပတ်လည်မှာ မှုန်ဝါးဖြူနေ",
          "အနားစွန်းတွေက အမည်းကျန်နေ","နှလုံး ကြီးနေ","အောက်စာတန်း — Pulmonary oedema"],
  high=["**Bat-wing / butterfly pattern = အလယ်ဗဟို (perihilar) မှာ ဖြူပြီး အနားစွန်း လွတ်နေတာ** — cardiogenic pulmonary oedema ရဲ့ classic ပုံ။"])

s(46,"Pulmonary Oedema — CXR (၂)",
  core="ပိုဆိုးလာတဲ့ အဆင့် — အဆုတ်တစ်ခုလုံး ဖြူသွားပြီ။",
  points=["CXR PA","အဆုတ်နှစ်ဖက်လုံး တစ်ပြင်လုံး မှုန်ဝါးဖြူနေ","နှလုံးအနားသတ် မှုန်သွား","အောက်စာတန်း — Pulmonary oedema"])

s(47,"Pulmonary Oedema — CT",
  core="CT မှာ **ground-glass (မှန်မှုန်ပုံ)** အဖြူတွေ အလယ်ပိုင်းမှာ များပြီး အနားစွန်းမှာ နည်းတယ်။",
  points=["CT lung window axial","အဆုတ်နှစ်ဖက်လုံး အလယ်ပိုင်းမှာ မှုန်ဝါးဖြူ (ground-glass)",
          "အနားစွန်းတွေ အမည်းကျန်","သွေးကြောတွေ ထူလာ"])

s(48,"Main Pulmonary Artery ကြီးခြင်း — အကြောင်းရင်း ၄ ခု", key=True,
  core="အဆုတ်သွေးကြောမကြီး ကြီးလာစေတဲ့ အကြောင်းရင်း ၄ ခု။",
  points=["1. **L to R shunt** (ဘယ်မှ ညာ ယိုစီးမှု)","2. **Pulmonary arterial hypertension**",
          "3. **Pulmonic stenosis**","4. **Idiopathic dilatation of pulmonary artery**"],
  high=["ခွဲနည်း — **Shunt ဆိုရင် အဆုတ်သွေးကြော အားလုံး ကြီးတယ်။ Pulmonic stenosis ဆိုရင် main PA ပဲ ကြီးပြီး အနားက သွေးကြောတွေ ပုံမှန် (post-stenotic dilatation)။**"])

s(49,"Pulmonary Arterial Hypertension — CXR",
  core="အဆုတ်သွေးဖိအား တက်နေတာ။ **အလယ်က သွေးကြောကြီးပေမဲ့ အနားစွန်းမှာ ရုတ်တရက် ပြတ်သွားတယ်**။",
  points=["CXR PA","Hilum နှစ်ဖက်လုံးမှာ သွေးကြောကြီးတွေ ထင်ရှားနေ","နှလုံး ကြီးနေ",
          "အောက်စာတန်း — Pul Arterial Hypertension"],
  high=["**\"Pruning\" (သစ်ကိုင်းဖြတ်သလို) — အလယ်မှာ ကြီး၊ အနားမှာ ရုတ်တရက် သေးသွားတာ။** ဒါ pulmonary hypertension ရဲ့ အမှတ်အသား။"])

s(50,"Pulmonary Artery နဲ့ Aorta ကို ယှဉ်တိုင်းခြင်း", key=True,
  core="CT မှာ **pulmonary artery က ascending aorta ထက် ကြီးနေရင် pulmonary hypertension**။",
  points=["Contrast CT axial","အနီရောင် မြှား — pulmonary artery ရဲ့ အချင်း",
          "အပြာရောင် မြှား — ဘေးက သွေးကြောရဲ့ အချင်း","နှစ်ခုကို ယှဉ်တိုင်းပြထား"],
  high=["🔴 **PA : Aorta အချိုး > 1 ဆိုရင် pulmonary hypertension။** လွယ်ပြီး အသုံးဝင်တဲ့ စည်းမျဉ်း။"])

s(51,"Main Pulmonary Artery ကို တိုင်းခြင်း", key=True,
  core="Main pulmonary artery ရဲ့ အချင်းကို CT မှာ တိုက်ရိုက် တိုင်းတယ်။",
  points=["Contrast CT axial","အပြာရောင် မျဉ်းနဲ့ တိုင်းထား — **35.4 mm**","Aorta က ဘေးမှာ ပိုသေးနေ"],
  high=["**Main pulmonary artery ပုံမှန် ၂၉ mm အောက်။ ၂၉ mm ကျော်ရင် pulmonary hypertension။** ဒီပုံက ၃၅ mm — များနေတယ်။"])

s(52,"နှလုံးနဲ့ Aorta ကြီးနေတဲ့ CT",
  core="နှလုံးနဲ့ သွေးကြောကြီးတွေ နှစ်ခုလုံး ကြီးနေတဲ့ CT။",
  points=["Contrast CT axial","နှလုံးက ရင်ဘတ်အများစုကို ဖုံးနေ","Aorta နဲ့ pulmonary artery နှစ်ခုလုံး ကြီးနေ",
          "စာတန်း — Warning: Not for diagnostic use"])

s(53,"Pulmonary Hypertension နဲ့ Aortic Aneurysm/Dissection ခွဲခြားခြင်း", key=True,
  core="နှစ်ခုလုံး mediastinum ကို ကျယ်စေတယ်။ **ဘယ်သွေးကြော ကြီးနေလဲ** ကြည့်ပြီး ခွဲရတယ်။",
  points=["ခေါင်းစဉ် slide — Difference between pulmonary arterial hypertension and aortic aneurysm/dissection"],
  high=["**Pulmonary hypertension** — **hilum နှစ်ဖက်လုံး** ကြီး၊ pulmonary artery ကြီး၊ အနားစွန်း pruning",
        "**Aortic aneurysm/dissection** — **aortic knuckle နဲ့ descending aorta** ကြီး၊ mediastinum ကျယ်၊ trachea တွန်းခံရ"])

s(54,"Aortic Dissection — CXR",
  core="Aorta နံရံ ကွဲပြီး သွေးဝင်နေတာ။ CXR မှာ **mediastinum ကျယ်လာတယ်**။",
  points=["CXR PA","Mediastinum က အလွန်ကျယ်နေ","Aortic knuckle ကြီးပြီး ပုံပျက်နေ",
          "ဘယ်ဘက်အဆုတ် အောက်ပိုင်း အဖြူ","အောက်စာတန်း — Aortic dissection"],
  high=["CXR ရဲ့ အချက် — **mediastinum ၈ စင်တီမီတာ ကျော် ကျယ်တာ** နဲ့ **calcium sign** (aorta နံရံက ထုံးက အပြင်နားကနေ ၅ mm ကျော် အတွင်းရောက်နေတာ)။",
        "🔴 **သံသယရှိရင် CT angiography ချက်ချင်း ရိုက်ရမယ်** — CXR ပုံမှန်ဖြစ်နေလည်း dissection ဖြစ်နိုင်သေးတယ်။"])

s(55,"Aortic Dissection — CT",
  core="CT မှာ **intimal flap (အတွင်းနံရံလွှာ)** က aorta ကို ၂ ပိုင်း ခွဲနေတာ တိုက်ရိုက် မြင်ရတယ်။",
  points=["Contrast CT axial","Ascending aorta အလွန်ကြီးနေ","Aorta ထဲမှာ မျဉ်းတစ်ကြောင်း (flap) က နှစ်ပိုင်း ခွဲထား",
          "True lumen နဲ့ false lumen နှစ်ခု မြင်ရ"],
  high=["**Intimal flap တွေ့ရင် dissection အတည်။** ဒါ pathognomonic ပါ။"])

s(56,"Aortic Dissection — Sagittal Reconstruction",
  core="Aorta တစ်ခုလုံးကို ဘေးတိုက်ဖြတ် ပြန်တည်ဆောက်ပြထားတာ — dissection ဘယ်ကစပြီး ဘယ်အထိ ရောက်လဲ ပြတယ်။",
  points=["Contrast CT sagittal reconstruction","Aortic arch တစ်ခုလုံး မြင်ရ","Aorta ကြီးနေပြီး အတွင်းမှာ flap",
          "လည်ပင်းသွေးကြောတွေ အထိ မြင်ရ"],
  high=["**Stanford classification** — **Type A = ascending aorta ပါ (ခွဲစိတ်ရမယ်)** · **Type B = descending ပဲ (ဆေးနဲ့ ကု)**။ ဒါ အမေးများ။"])

s(57,"Increased Flow Vascularity ရဲ့ အကြောင်းရင်း", key=True,
  core="အဆုတ်ထဲ သွေးစီးဆင်းမှု များစေတဲ့ အုပ်စု ၂ စု — **shunt** နဲ့ **high-output**။",
  points=["**A. Left-to-right shunts**","1. Atrial septal defect","2. Ventricular septal defect",
          "3. Patent ductus arteriosus","4. Total anomalous pulmonary venous return","5. AV communis",
          "**B. High-output states**"],
  high=["High-output states ဆိုတာ — **အသွေးအားနည်းရောဂါ (anaemia) · thyroid အလုပ်များ · ကိုယ်ဝန် · beriberi · AV fistula**။"])

s(58,"ACYANOSIS — အဆုတ်သွေးကြော များတဲ့ အုပ်စု", key=True,
  core="**ပြာမနေဘူး + အဆုတ်သွေးကြော များ** ဆိုရင် ဒီ ၄ ခုထဲက တစ်ခု။",
  points=["**ASD**","**VSD**","**PDA**","**COARCTATION OF AORTA**"],
  high=["🔴 **ဒီ ၄ ခုကို အလွတ်ကျက်။** Slide 114 မှာ ထပ်ပြထားတယ် — ဆရာက အလေးထားတဲ့ သက်သေ။"])

s(59,"CYANOSIS — ပြာနေတဲ့ အုပ်စု ၂ ခွဲ", key=True,
  core="🔴 **ပြာနေရင် နောက်တစ်ဆင့် — အဆုတ်သွေးကြော နည်းလား များလား ကြည့်။** ဒါဆို ရောဂါက အုပ်စု ၂ စုထဲ ကျသွားတယ်။",
  points=["**DECREASED PULMONARY VASCULATURE (သွေးကြောနည်း)**","· **Tetralogy of Fallot**",
          "· **Ebstein's anomaly**","· **Tricuspid atresia**","· **Pulmonary stenosis with ASD**",
          "**INCREASED PULMONARY VASCULATURE (သွေးကြောများ)**","· **Transposition of great arteries**",
          "· **Truncus arteriosus**","· **Total anomalous pulmonary venous return**","· **Single ventricle**",
          "· **Double outlet right ventricle**"],
  high=["🔴 **ဒီ slide က lecture တစ်ခုလုံးရဲ့ အမေးအများဆုံး slide ပါ။** Slide 115 မှာ ထပ်ပြထားတယ်။",
        "မှတ်နည်း — **သွေးကြောနည်း = အဆုတ်ဆီ သွားတဲ့လမ်း ပိတ်နေတာ** (TOF, PS, tricuspid atresia)။ **သွေးကြောများ = သွေးရောနေတာ/လမ်းမှားနေတာ** (TGA, truncus, TAPVR)။"])

s(60,"Left to Right Shunt — ASD",
  core="ပထမဆုံး L→R shunt — Atrial Septal Defect။",
  points=["ခေါင်းစဉ် slide — Left to Right Shunt · **ASD**"])

s(61,"ASD — သွေးစီးဆင်းပုံ",
  core="နှလုံးအထက်အခန်း ၂ ခုကြား အပေါက်ရှိလို့ **သွေးက LA ကနေ RA ကို ကူးတယ်** → ညာဘက် နှလုံး ဝန်ပိလာတယ်။",
  points=["ဘယ်ဘက်ပုံ — ASD ရဲ့ အရောင်ပုံကြမ်း၊ မြှားက **LA → RA** ကို ညွှန်",
          "အမည်တပ်ချက် — RA · RV · LA · LV · SVC · IVC · MPA · Ao · TV · MV",
          "ညာဘက်ပုံ — အနက်အဖြူ ပုံကြမ်း၊ သွေးစီးလမ်းကြောင်းကို မြှားနဲ့ ပြထား"],
  high=["ASD မှာ **ညာဘက် (RA, RV) ပဲ ကြီးတယ်။ ဘယ်ဘက် မကြီးဘူး** — သွေးက ဘယ်ကနေ ထွက်သွားလို့။"])

s(62,"ASD — X-ray Findings", key=True,
  core="ASD ရဲ့ CXR အချက် ၆ ချက် — **ညာဘက် ကြီး + အဆုတ်သွေးကြော များ**။",
  points=["**Cardiomegaly**","**RA enlargement**","**RV enlargement**","**Full pulmonary conus** (pulmonary artery နေရာ ဖောင်းထွက်)",
          "**Increased pulmonary vascular markings**","**Plethoric lung fields** (အဆုတ်ထဲ သွေးပြည့်နေ)",
          "**Triangular appearance of the heart** — pulmonary artery ကြီးလာလို့ ascending နဲ့ transverse aorta က ပုံမှန်အနားသတ် မဖန်တီးနိုင်တော့တာကြောင့်"],
  high=["🔴 **ASD = ညာဘက် chamber ကြီး (slide 116 ရဲ့ အဖြေ)။** VSD နဲ့ PDA နဲ့ ခွဲရမယ့် အဓိက အချက်။",
        "**Aortic knuckle သေးနေတာ (small aorta)** က ASD ရဲ့ ထူးခြားချက် — သွေးက aorta ဆီ နည်းနည်းပဲ ရောက်လို့။"])

s(63,"ASD — CXR",
  core="လက်တွေ့ CXR ပုံ — နှလုံးကြီးပြီး အဆုတ်သွေးကြောတွေ ထင်ရှားနေတယ်။",
  points=["CXR PA","နှလုံး ကြီးနေ၊ ညာဘက်အနားသတ် ဖောင်းထွက်","Pulmonary artery နေရာ ဖောင်းနေ",
          "အဆုတ်သွေးကြောတွေ များပြီး ထင်ရှားနေ","အောက်စာတန်း — ASD"])

s(64,"ASD with Pulmonary Hypertension",
  core="ASD ကြာလာရင် အဆုတ်ဖိအား တက်လာပြီး **အလယ်က သွေးကြောကြီးပေမဲ့ အနားစွန်း ပြတ်သွားတယ်**။",
  points=["CXR PA","Pulmonary artery အလွန်ကြီးနေ","နှလုံးကြီးနေ","အဆုတ်အနားစွန်းက သွေးကြော နည်းသွား",
          "အောက်စာတန်း — ASD with PTH (pulmonary hypertension)"],
  high=["ဒါက **Eisenmenger ဖြစ်လာတော့မယ့် လမ်းကြောင်း** — shunt က နောက်ဆုံး ပြောင်းပြန်ဖြစ်ပြီး လူနာ ပြာလာတယ် (slide 68)။"])

s(65,"Ventricular Septal Defect (VSD)",
  core="နှလုံးအောက်အခန်း ၂ ခုကြား အပေါက်။",
  points=["ခေါင်းစဉ် slide — **Ventricular Septal Defect**"])

s(66,"VSD — ကိန်းဂဏန်းများ", key=True,
  core="**VSD က မွေးရာပါ နှလုံးရောဂါထဲမှာ အဖြစ်အများဆုံး (၃၀%)**။ Membranous အမျိုးအစားက အများဆုံး။",
  points=["**Most common congenital cardiac anomaly : 30%** (bicuspid aortic valve ပြီးရင်)",
          "(a) **Isolated 25%**","(b) **With other cardiac anomalies 5%**",
          "**Membranous 75–80%**","**Muscular 10–20%**","**Supracristal 5%**","**Atrioventricular (AV) canal 5%**"],
  high=["🔴 **ကိန်းဂဏန်း ၂ ခု တွဲမှတ် — VSD က congenital heart disease ရဲ့ ၃၀%၊ ဒီထဲမှာ membranous type က ၇၅–၈၀%။**"],
  trap=["Slide မှာ **\"after bicuspid aortic valve\"** လို့ ရေးထားတယ် — ဆိုလိုတာ **bicuspid aortic valve က တကယ်တော့ အဖြစ်အများဆုံး** မွေးရာပါ နှလုံးချို့ယွင်းချက်၊ VSD က **ဒုတိယ**။ ဒါ သေချာ ခွဲမေးတတ်တယ်။"])

s(67,"VSD — အမျိုးအစားများ",
  core="အပေါက်က septum ရဲ့ ဘယ်နေရာမှာလဲ ဆိုတာနဲ့ အမည်ခွဲတယ်။",
  points=["ပုံကြမ်း — **Outlet (infundibular)(Supracristal)** · **Membranous (80%)** · **Muscular (5–20%)** · **Inlet**",
          "အောက်ဘယ် — Echo၊ Right Atrium · Left Atrium · Right Ventricle · Left Ventricle နဲ့ **VSD** ကို မြှားနီနဲ့ ညွှန်",
          "အောက်ညာ — သွေးစီးပုံကြမ်း၊ ventricular septal defect ကနေ သွေးကူးနေတာ"])

s(68,"VSD — Hemodynamics နဲ့ Eisenmenger's Syndrome", key=True,
  core="🔴 **Eisenmenger = L→R shunt ကြာရှည်စွာ ဖြစ်နေလို့ အဆုတ်ဖိအားတက်ပြီး shunt က R→L ပြောင်းပြန် ဖြစ်သွားတာ → လူနာ ပြာလာတယ်။**",
  points=["**LV → VSD → RV : left to right shunt**","**Small to moderate defects are asymptomatic**",
          "**Large defect (significant shunt: Qpulm/Qaorta > 2)** — enlargement of **RV, Pulmonary Artery and LA**",
          "**Eisenmenger's syndrome (Physiology)**","· Prolonged left to right shunt",
          "· Seen in **VSD, ASD, PDA**","· Pulmonary hypertension (reactive intima and muscular hypertrophy in microscopic pulmonary arteries)",
          "· **End result is R→L shunt → cyanosis**"],
  high=["🔴 **Eisenmenger ဖြစ်သွားရင် ခွဲစိတ်လို့ မရတော့ဘူး** — အပေါက်ကို ပိတ်လိုက်ရင် ညာဘက်နှလုံး ရပ်သွားမယ်။ ဒါက အရေးကြီးဆုံး အကျိုးဆက်။",
        "**Qp/Qs > 2 ဆိုရင် significant shunt** — ခွဲစိတ်ဖို့ စဉ်းစားရတဲ့ အဆင့်။"])

s(69,"LA ကြီးခြင်း — အစာပြွန် နောက်တွန်းခံရခြင်း",
  core="LA က အနောက်ဘက်မှာ ရှိလို့ ကြီးလာရင် **အနောက်က အစာပြွန်ကို တွန်းတယ်**။ Barium မျိုပြီး ရိုက်ရင် မြင်ရတယ်။",
  points=["ဘယ်ဘက် — ကလေး CXR ပုံမှန်","ညာဘက် — barium ပါတဲ့ CXR၊ မြှား ၂ ခုနဲ့ အစာပြွန် ရွေ့နေတာကို ညွှန်ပြ",
          "စာတန်း — **Posterior displacement of the esophagus indicating left atrial dilation**"],
  high=["**LA ကြီးကြောင်း အတည်ပြုနည်း — barium swallow မှာ အစာပြွန် နောက်ရွေ့သွားတာ။** အရင်ခေတ်က အသုံးများ၊ အခု echo နဲ့ အစားထိုးပြီ။"])

s(70,"LV နဲ့ Biventricular Enlargement", key=True,
  core="Lateral film မှာ LV ကြီးမကြီး တိုင်းနည်း — **IVC ကနေ ၁.၈ စင်တီမီတာ ကျော်ထွက်ရင် LV ကြီးနေတာ**။",
  points=["ဘယ်ဘက် — **LV enlargement**၊ lateral film၊ **LV extends > 1.8 cm from IVC**",
          "ညာဘက် — **Biventricular enlargement**၊ PA နဲ့ lateral ၂ ချပ်",
          "စာတန်း — **Enlargement of RV, LV, Pulmonary Artery and LA**"],
  high=["🔴 **Hoffman-Rigler sign — lateral film မှာ LV အနားသတ်က IVC နဲ့ ဖြတ်တဲ့နေရာရဲ့ အနောက်ဘက် ၁.၈ စင်တီမီတာ ကျော်ရင် LV ကြီးနေတာ။**",
        "**Biventricular enlargement (RV+LV+PA+LA အားလုံး) = VSD** — slide 116 ရဲ့ အဖြေ။"])

s(71,"ကလေး CXR — နှလုံးကြီးခြင်း",
  core="ကလေးငယ်ရဲ့ CXR — နှလုံးက ရင်ဘတ်အလယ်တစ်ခုလုံး ဖုံးနေတယ်။",
  points=["ကလေး CXR (AP)","နှလုံးအရိပ် ကြီးနေ","Thymus က အပေါ်မှာ ရှိနိုင်"],
  trap=["ကလေးငယ်မှာ **thymus က နှလုံးနဲ့ ရောပြီး နှလုံးကြီးသလို ထင်ရတယ်။** Thymus က **sail sign (ရွက်လှေပုံ)** နဲ့ ပေါ်တယ် — ဒါ ပုံမှန်ပါ။"])

s(72,"Membranous VSD — MRI",
  core="MRI နဲ့ အပေါက်ကို တိုက်ရိုက် မြင်ရတယ်။",
  points=["Cardiac MRI ၂ ချပ်","Ventricle နှစ်ခုကြား septum မှာ အပေါက်","ခေါင်းစဉ် — Membranous VSD"],
  high=["**Cardiac MRI က ရောင်ခြည်မပါဘဲ chamber အရွယ်နဲ့ shunt ပမာဏကို အတိကျဆုံး တိုင်းပေးတယ်။**"])

s(73,"Patent Ductus Arteriosus (PDA)",
  core="မွေးပြီးရင် ပိတ်သွားရမယ့် ပြွန် မပိတ်ဘဲ ကျန်နေတာ။",
  points=["ခေါင်းစဉ် slide — **Patent Ductus Arteriosus (PDA)**"])

s(74,"PDA — ပုံမှန် ဘယ်အချိန် ပိတ်ရမလဲ", key=True,
  core="Ductus က **သန္ဓေသားမှာ ပုံမှန် လမ်းကြောင်း** — အဆုတ်ကို ကျော်ဖြတ်ဖို့။ မွေးပြီးရင် ပိတ်ရမယ်။",
  points=["**PDA is a normal pathway of blood flow in fetus**",
          "**Fetal circulation: flow from Pulmonary Artery to Aorta** as intrauterine bypass of lungs",
          "**PDA closes functionally 2 days after delivery**","**PDA closes anatomically after 4 weeks**"],
  high=["🔴 **ကိန်းဂဏန်း ၂ ခု — functional ၂ ရက်၊ anatomical ၄ ပတ်။** တိကျစွာ မေးတတ်တယ်။",
        "သတိပြုရန် — **သန္ဓေသားမှာ သွေးက PA → Aorta (ညာကနေ ဘယ်)။ မွေးပြီးရင် ပြောင်းပြန် Aorta → PA (ဘယ်ကနေ ညာ) ဖြစ်သွားတယ်** — ဒါကြောင့် L→R shunt ဖြစ်တာ။"])

s(75,"PDA — အနာတမီ",
  core="Ductus က **aorta နဲ့ pulmonary trunk ကို ချိတ်ထားတဲ့ ပြွန်**။",
  points=["အနာတမီပုံ","**Aorta** — အပေါ်ဘက် ကွေးနေတဲ့ သွေးကြောကြီး","**PDA** — aorta နဲ့ pulmonary trunk ကြားက ပြွန်",
          "**Lt Pul trunk** · **Rt Pul trunk** · **Pul trunk**"],
  high=["Ductus က **aortic arch ရဲ့ အောက်ဘက်၊ left subclavian artery ရဲ့ အနီး** မှာ ချိတ်တယ် — ဒါကြောင့် coarctation နဲ့ နေရာ နီးစပ်တယ်။"])

s(76,"PDA — CT နဲ့ 3D Reconstruction",
  core="CT မှာ ပြွန်ကို တိုက်ရိုက် မြင်ရတယ်။",
  points=["ဘယ်ဘက် — CT sagittal၊ **AoA** (aortic arch) · **CPA** · **dA** (descending aorta) အမည်တပ်",
          "ညာဘက် — 3D reconstruction၊ မြှားနဲ့ ductus ကို ညွှန်","အောက် — axial CT ၃ ချပ်၊ မြှားဝါနဲ့ ductus ကို ညွှန်ပြထား",
          "ခေါင်းစဉ် — Patent Ductus Arteriosus"])

s(77,"PDA — CXR Findings", key=True,
  core="🔴 **PDA = ဘယ်ဘက် chamber (LA, LV) ကြီး + aorta ကြီး။** ASD (ညာဘက်) နဲ့ ဒီနေရာမှာ ကွာတယ်။",
  points=["**Acyanosis**","**Increased pulmonary vascularity**","**LA is enlarged**","**LV is enlarged**",
          "(ဒီ ၂ ခုကို — **Left chambers enlargement** လို့ တွဲပြထား)",
          "**Aorta and aortic arch are enlarged**","**Eisenmenger physiology** (နောက်ဆုံးမှာ)",
          "ဘယ်ဘက် — ကလေး CXR၊ ညာဘက် — MRI ၂ ချပ်"],
  high=["🔴 **PDA မှာ aortic knuckle ကြီးတယ်။ ASD မှာ aortic knuckle သေးတယ်။** ဒါက ခွဲဖို့ အကောင်းဆုံး အချက်။",
        "PDA ရဲ့ လက္ခဏာ — **continuous \"machinery\" murmur** နဲ့ **bounding pulse (wide pulse pressure)**။"])

s(78,"PDA — Chest X-ray အချက် ၄ ချက်",
  core="ပုံမှန် CXR နဲ့ PDA CXR ကို ဘေးချင်းယှဉ်ပြထားတယ်။",
  points=["1. **Pulmonary plethora** (အဆုတ်ထဲ သွေးပြည့်)","2. **The main pulmonary artery segment dilated**",
          "3. **Cardiomegaly (LV, LA)**","4. **Diameter of ascending aorta is large to normal**",
          "ဘယ်ဘက် — Normal · ညာဘက် — PDA case (နံပါတ် ၁–၄ မြှားနဲ့ ညွှန်ပြထား)"])

s(79,"PDA — Left Chambers Enlargement",
  core="Main pulmonary artery ဖောင်းပြီး aortic arch က သူ့အပေါ်မှာ ထင်ရှားနေတယ်။",
  points=["ဘယ်ဘက် — CXR၊ စာတန်း **Main pulmonary artery convex, and the aortic arch prominent above the MPA**",
          "ညာဘက် — RAO view၊ စာတန်း **RAO view demonstrates the esophagus to be indented by a large left aortic arch & posterior displacement by dilated left atrium**"],
  high=["**Aortic arch က main pulmonary artery ထက် ထင်ရှားနေတာ = PDA။** ASD မှာတော့ ပြောင်းပြန် — pulmonary artery က ထင်ရှားပြီး aorta က သေးတယ်။"])

s(80,"Tetralogy of Fallot",
  core="အဖြစ်အများဆုံး **ပြာတဲ့** မွေးရာပါ နှလုံးရောဂါ။",
  points=["ခေါင်းစဉ် slide — **Tetralogy of Fallot**"])

s(81,"Tetralogy of Fallot — CXR",
  core="TOF ရဲ့ CXR — နှလုံးက **ဖိနပ်ပုံ (boot-shaped)**၊ အဆုတ်က အမည်း (သွေးကြောနည်း)။",
  points=["CXR PA","နှလုံး apex က မြောက်တက်နေ","Pulmonary artery နေရာမှာ ခွက်ဝင်နေ (concave)",
          "အဆုတ်နှစ်ဖက်လုံး အမည်းပို (သွေးကြော နည်း)","အောက်စာတန်း — TOF"])

s(82,"Tetralogy of Fallot — General", key=True,
  core="**မွေးရာပါ နှလုံးရောဂါအားလုံးရဲ့ ၁၀%။ နိုမွန်ကာလ ကျော်ပြီးရင် ပြာတဲ့ ရောဂါထဲ အဖြစ်အများဆုံး။**",
  points=["**About 10% of all congenital heart lesions**",
          "**Most common cause of cyanotic heart disease beyond neonatal period**"],
  high=["🔴 **\"Beyond neonatal period\" ဆိုတဲ့ စကားလုံးက အရေးကြီးတယ်။** နိုမွန်ကာလ **အတွင်း** ပြာတဲ့ အဖြစ်အများဆုံးက **Transposition of Great Arteries (TGA)**။ ဒီ ၂ ခုကို ခွဲမေးတယ်။"])

s(83,"Tetralogy of Fallot — အစိတ်အပိုင်း ၄ ခု", key=True,
  core="🔴 **TOF ရဲ့ ၄ ချက် — အလွတ်ကျက်ရမယ်။**",
  points=["1. **Right ventricular outflow tract obstruction** (pulmonary stenosis)","2. **Right ventricular hypertrophy**",
          "3. **Ventricular septal defect**","4. **Overriding aorta**",
          "slide ပေါ်က ထပ်ဆောင်း — **The most common cyanotic congenital heart defect**",
          "· **CXR: Boot-shaped heart**","· **Single loud S2**","· **Harsh systolic murmur (pulmonary stenosis)**",
          "· **Squatting helps to counteract \"Tet spells\"** — squatting increases systemic vascular resistance"],
  high=["🔴 **မှတ်နည်း — PROVe: Pulmonary stenosis · Right ventricular hypertrophy · Overriding aorta · VSD**",
        "**Squatting (ထိုင်ချ) လုပ်ရင် ဘာလို့ သက်သာလဲ** — systemic resistance တက်လို့ R→L shunt လျော့ပြီး အဆုတ်ဆီ သွေးပိုသွားတယ်။ ဒါ အမေးများ။"])

s(84,"Boot-shaped Heart", key=True,
  core="**Pulmonary artery နေရာ ခွက်ဝင် + apex မြောက်တက် = ဖိနပ်ပုံ။** ဒါ TOF ရဲ့ လက်မှတ်။",
  points=["ဘယ်ဘက် — CXR ပုံမှန်ပုံစံ","ညာဘက် — တူညီတဲ့ CXR ပေါ်မှာ **ဖိနပ်ပုံ (boot) ကို အရောင်ခြယ် ထပ်ပြထား**",
          "စာတန်း — **Concavity in the region of pulmonary artery; elevation of cardiac apex**",
          "အောက်စာတန်း — **Boot-shaped Heart**"],
  high=["🔴 **Boot-shaped heart (coeur en sabot) = Tetralogy of Fallot။** တိုက်ရိုက် မေးတဲ့ buzzword။",
        "Apex မြောက်တက်ရတဲ့ အကြောင်းရင်း — **right ventricular hypertrophy** က apex ကို အပေါ်တွန်းလို့။"])

s(85,"Tetralogy of Fallot — CXR နောက်ထပ်",
  core="လူကြီးနဲ့ ကလေး နှစ်ယောက်စလုံးမှာ ဖိနပ်ပုံ မြင်ရတယ်။",
  points=["ဘယ်ဘက် — လူကြီး CXR","ညာဘက် — ကလေး CXR",
          "စာတန်း — **Concavity in the region of pulmonary artery with elevation of the cardiac apex creating the classic \"boot-shaped\" heart**"])

s(86,"Tetralogy of Fallot — CXR နဲ့ Angiogram",
  core="Angiogram မှာ RV ကနေ ထွက်တဲ့လမ်း ကျဉ်းနေတာ တိုက်ရိုက် မြင်ရတယ်။",
  points=["ဘယ်ဘက် — CXR၊ နှလုံး ဖိနပ်ပုံ၊ အဆုတ် အမည်း",
          "ညာဘက် — Angiogram၊ **RV** အမည်းတပ်ထား၊ မြှားနဲ့ ကျဉ်းနေတဲ့ outflow tract ကို ညွှန်ပြ"])

s(87,"အဆင့် ၅ — Bone and Soft Tissue Changes",
  core="နောက်ဆုံးအဆင့် — အရိုးနဲ့ အသားမှာ ပြောင်းလဲမှု ရှိလား ကြည့်တာ။",
  points=["ခေါင်းစဉ် slide — **5. Bone and soft tissue changes**"],
  high=["ဒီအဆင့်ရဲ့ အရေးကြီးဆုံး တွေ့ရှိချက်က **rib notching** — coarctation of aorta ကို ညွှန်တယ် (slide 89)။"])

s(88,"Coarctation of Aorta",
  core="Aorta တစ်နေရာ ကျဉ်းနေတာ။",
  points=["ခေါင်းစဉ် slide — **Coarctation of Aorta**"])

s(89,"Coarctation of the Aorta — CXR", key=True,
  core="Aorta ကျဉ်းတဲ့နေရာ အထက်မှာ ဖောင်းပြီး၊ သွေးက နံရိုးအောက်က သွေးကြောလမ်းကြောင်းတွေကနေ ဖြတ်သွားလို့ **နံရိုးတွေ စားခံရတယ် (rib notching)**။",
  points=["CXR PA","**Ascending aorta may be dilated, normal or small**",
          "**Convexity above aortic knob due to dilated LSCA (left subclavian artery) or aorta proximal to coarct** — မြှားနီနဲ့ ညွှန်ပြ",
          "**Yellow arrows point to rib notching** — နံရိုးအောက်နား စားခံရနေတာ","အောက်စာတန်း — Coarctation of the Aorta"],
  high=["🔴 **Rib notching = Coarctation of the Aorta။** အမေးအများဆုံး တွဲချက်။",
        "နံရိုး **၃ ကနေ ၈** ကြားမှာပဲ ဖြစ်တယ်၊ **နံရိုးရဲ့ အောက်နား (inferior border)** မှာ။ ပထမ ၂ ချောင်းမှာ မဖြစ်ဘူး။",
        "လူငယ် + သွေးတိုး + ခြေထောက်သွေးကြောခုန်သံ အားနည်း → **coarctation ကို စဉ်းစား**။"])

s(90,"Coarctation — အမျိုးအစား ၂ မျိုး နဲ့ Collateral",
  core="Ductus ရဲ့ အထက်မှာလား အောက်မှာလား ဆိုတာနဲ့ ၂ မျိုး ခွဲတယ်။",
  points=["**Postductal or Adult-type aortic coarctation**","**Preductal or Infantile-type aortic coarctation**",
          "ညာဘက်ပုံ — collateral လမ်းကြောင်းပုံ — Coarctation · Ascending aorta · Descending aorta · Ligamentum arteriosum · **Intercostal arteries** · **Internal thoracic (mammary) artery** · Axillary artery",
          "အောက်ညာ — intercostal collateral တွေရဲ့ ပုံကြမ်း — ၂nd, ၃rd intercostal"],
  high=["**Adult (postductal) type က အသက်ရှင်ပြီး ကြီးလာလို့ rib notching ပေါ်ဖို့ အချိန်ရတယ်။ Infantile (preductal) type က နိုမွန်ကတည်းက ဆိုးတယ်။**",
        "Rib notching ဖြစ်ရတဲ့ လမ်းကြောင်း — **internal mammary artery → intercostal arteries → descending aorta**။"])

s(91,"Coarctation — Rib Notching နဲ့ Post-stenotic Dilatation",
  core="နံရိုးအောက်နားက စားခံရတဲ့ အကွက်လေးတွေနဲ့ ကျဉ်းရာအထက်/အောက် ဖောင်းနေတာကို ပြထားတယ်။",
  points=["အပေါ် — CXR အနီးကပ် ၂ ချပ်၊ မြှားဖြူတွေနဲ့ **Rib notching** ကို ညွှန်ပြ",
          "အောက် — CXR၊ မြှားနီတွေက နံရိုး၊ **မြှားအပြာ = coarctation**၊ **မြှားအစိမ်း = post stenotic dilatation**",
          "စာတန်း — Coarctation (blue) & post stenotic dilatation (green)"])

s(92,"No. 3 Sign (Figure-3 Sign)", key=True,
  core="Aorta က ကျဉ်းရာနေရာ အထက်နဲ့ အောက် နှစ်ဖက်လုံး ဖောင်းနေလို့ **အင်္ဂလိပ်ဂဏန်း ၃ ပုံသဏ္ဌာန်** ဖြစ်တယ်။",
  points=["ဘယ်ဘက် — CXR၊ စာတန်း **Ribs notching, poststenotic dilatation**",
          "ညာဘက် — တူညီတဲ့နေရာကို **ဂဏန်း 3 ပုံ အဝါရောင်နဲ့ ဆွဲပြထား**",
          "စာတန်း — **Prominent aortic knob and poststenotic dilatation. Occurs in 1/3–1/2 of patients with coarct**"],
  high=["🔴 **Figure-3 sign = Coarctation of the Aorta။** လူနာ **၁/၃ ကနေ ၁/၂** မှာပဲ တွေ့ရတယ် — ဒီကိန်းဂဏန်းပါ မေးတတ်တယ်။",
        "Barium မျိုပြီး ရိုက်ရင် အစာပြွန်မှာ **ပြောင်းပြန် E (reverse-3 / E sign)** ဖြစ်တယ် — တူညီတဲ့ အကြောင်းရင်း။"])

s(93,"Valvular Heart Diseases",
  core="Valve ရောဂါများ အပိုင်း စတင်ခြင်း။",
  points=["ခေါင်းစဉ် slide — **VALVULAR HEART DISEASES**"])

s(94,"Mitral Valve",
  core="LA နဲ့ LV ကြားက valve။",
  points=["ခေါင်းစဉ် slide — **Mitral Valve**"])

s(95,"Left Atrium ကြီးခြင်း — အကြောင်းရင်း ၆ ခု", key=True,
  core="LA ကြီးစေတဲ့ အကြောင်းရင်း ၆ ခု — အများစုက **mitral valve** နဲ့ ဆိုင်တယ်။",
  points=["1. **CHF** (congestive heart failure)","2. **Mitral stenosis**","3. **Mitral regurgitation**",
          "4. **Prolapsed mitral valve**","5. **Papillary muscle dysfunction**","6. **Left atrial myxoma**"],
  high=["**၆ ခုထဲက ၄ ခုက mitral valve နဲ့ ဆိုင်တယ်။** LA ကြီးနေတာ တွေ့ရင် **mitral valve ကို အရင်စဉ်းစား**။",
        "**Left atrial myxoma က နှလုံးအတွင်း အကျိတ်ထဲမှာ အဖြစ်အများဆုံး** — ရုတ်တရက် သတိလစ်ခြင်း/embolism နဲ့ လာတတ်တယ်။"])

s(96,"Mitral Stenosis — CXR",
  core="Mitral valve ကျဉ်းလို့ LA ထဲ သွေးပိတ်မိနေတာ။ **LA ကြီးပြီး အဆုတ်ထဲ ဖိအားတက်တယ်**။",
  points=["CXR PA","နှလုံး အလယ်ပိုင်းမှာ အရိပ်ထပ်နေ (double density = LA ကြီး)",
          "ဘယ်ဘက် နှလုံးအနားသတ် ဖြောင့်နေ","အဆုတ်အထက်ပိုင်း သွေးကြော ထင်ရှားလာ","အောက်စာတန်း — Mitral Stenosis"],
  high=["MS ရဲ့ CXR ၄ ချက် — **LA ကြီး · ဘယ်အနားသတ် ဖြောင့် (straightening) · carina ကျယ် · အဆုတ်ဖိအားတက်**။ **LV က ပုံမှန်ကျန်တယ်**။"])

s(97,"Mitral Stenosis — Kerley B Line ပါ",
  core="Mitral stenosis ကြာလာရင် **Kerley B line တွေ ပေါ်လာတယ်** — အဆုတ်ထဲ အရည်စိမ့်နေပြီ ဆိုတဲ့ လက္ခဏာ။",
  points=["CXR PA (အပြာရောင် ဓာတ်ပုံ)","မြှားနဲ့ **Kerley B line** ကို အဆုတ်အောက်ခြေမှာ ညွှန်ပြထား",
          "နှလုံး အလယ်ပိုင်း ကြီးနေ","အောက်စာတန်း — Mitral Stenosis"],
  high=["**Mitral stenosis + Kerley B lines = wedge pressure ၂၀ mmHg ကျော်နေပြီ** (slide 44 နဲ့ ချိတ်ဆက်)။"])

s(98,"Mitral Stenosis — Left Atrial Appendage ဖောင်းခြင်း", key=True,
  core="ဘယ်ဘက်နှလုံးအနားသတ်မှာ **ပုံမှန်ဆို ခွက်ဝင်နေရမယ့်နေရာ ဖောင်းထွက်လာတာ** = LA appendage ကြီးနေတာ။",
  points=["CXR PA","မြှားနီနဲ့ ညွှန်ပြထား — **Convexity from enlarged left atrial appendage**",
          "စက်ဝိုင်းနဲ့ ဝိုင်းပြထားတဲ့ နေရာ ၂ ခု","အောက်စာတန်း — Mitral Stenosis"],
  high=["🔴 **Left atrial appendage ဖောင်းတာက mitral stenosis (rheumatic) ကို အလွန်ညွှန်တယ်။** တခြား LA ကြီးတဲ့ အကြောင်းရင်းတွေမှာ ဒီလောက် မဖောင်းဘူး။"])

s(99,"Mitral Regurgitation — CXR",
  core="Valve ပိတ်လို့ မရဘဲ သွေး ပြန်ယိုတာ။ **LA ရော LV ရော နှစ်ခုလုံး ကြီးတယ်** → နှလုံး အလွန်ကြီး။",
  points=["CXR PA","နှလုံး အလွန်ကြီးနေ (MS ထက် ပိုကြီး)","ဘယ်ဘက်အနားသတ် ဘေးကို အများကြီး ထွက်နေ",
          "အောက်စာတန်း — Mitral Regurgitation"],
  high=["**MS မှာ LA ပဲ ကြီး၊ LV ပုံမှန်။ MR မှာ LA ရော LV ရော နှစ်ခုလုံး ကြီး။** ဒါက ခွဲဖို့ အဓိက အချက်။"])

s(100,"Mitral Stenosis နဲ့ Mitral Regurgitation — နှလုံးအရွယ် ကွာခြားချက်", key=True,
  core="🔴 **MS = နှလုံး အရွယ် သိပ်မကြီး။ MR = နှလုံး အလွန်ကြီး။** ဒါ တိုက်ရိုက် မေးတဲ့ ခွဲခြားချက်။",
  points=["ခေါင်းစဉ် — **Difference in heart size – MS and MR**","ဘယ်ဘက်ပုံ — နှလုံး အရွယ် ပိုသေး (MS)",
          "ညာဘက်ပုံ — နှလုံး ပိုကြီး (MR)"],
  high=["🔴 **အကြောင်းရင်း — MS မှာ LV ထဲ သွေး နည်းနည်းပဲ ဝင်လို့ LV မကြီးဘူး။ MR မှာ LV ထဲ သွေး အပိုပြန်ဝင်လို့ LV ကြီးတယ်။**",
        "MS ရဲ့ အဓိက အကြောင်းရင်း — **rheumatic heart disease**။"])

s(101,"Pulmonary Valve",
  core="RV နဲ့ pulmonary artery ကြားက valve။",
  points=["ခေါင်းစဉ် slide — **Pulmonary Valve**"])

s(102,"Pulmonary Stenosis", key=True,
  core="Pulmonary valve ကျဉ်းတာ။ **Dome-shaped က ၉၅%**။ တွဲဖြစ်တတ်တဲ့ syndrome ၃ ခု ရှိတယ်။",
  points=["**Stenotic valve or Partially fused valve**","**Types:** — **Dome-shaped 95%** · **Dysplastic 5%**",
          "**Most patients are asymptomatic**","**Family history of pulmonary stenosis**","**Association:**",
          "· **Coarctation Syndrome: Triad of Coarctation, PDA, VSD**","· **Turner's Syndrome**","· **Circle of Willis aneurysm**",
          "ညာဘက်ပုံ — valve ပုံကြမ်း ၃ ခု — Normal · Dome-shaped · Dysplastic"],
  high=["🔴 **Turner's syndrome နဲ့ တွဲတဲ့ နှလုံးချို့ယွင်းချက် ၂ ခု — coarctation of aorta နဲ့ bicuspid aortic valve** (ဒီ slide မှာ pulmonary stenosis ကိုပါ တွဲပြထားတယ်)။",
        "**Dome-shaped ၉၅% / Dysplastic ၅%** — ကိန်းဂဏန်း မေးတတ်တယ်။ Dysplastic type က **Noonan syndrome** နဲ့ တွဲတယ်။"])

s(103,"Pulmonary Stenosis — Post-stenotic Dilatation",
  core="🔴 **အဓိက အချက် — main pulmonary artery ဖောင်းပေမဲ့ အဆုတ်သွေးကြောက ပုံမှန်ကျန်တယ်။**",
  points=["CXR PA","မြှား ၂ ခုနဲ့ ဖောင်းနေတဲ့ pulmonary artery ကို ညွှန်ပြ",
          "စာတန်း — **Pulmonary stenosis · Post stenotic dilatation · Normal vasculature**",
          "ညာဘက် — Stenotic Pulmonary Valve ပုံကြမ်း"],
  high=["🔴 **သွေးကြောကြီး ဖောင်းပေမဲ့ အဆုတ်ထဲ သွေးပုံမှန် = pulmonary stenosis။** L→R shunt မှာတော့ အဆုတ်ထဲ သွေးများတယ် — ဒီနေရာမှာ ခွဲရတယ်။"])

s(104,"Pulmonary Stenosis — CXR အသေးစိတ်",
  core="Main pulmonary artery နဲ့ ဘယ်ဘက် pulmonary artery ကြီးပေမဲ့ **နှလုံးက ပုံမှန်အရွယ်**။",
  points=["CXR PA","မြှားအပြာ ၂ ခု — **Prominent main pulmonary artery segment** နဲ့ **Enlarged Lt Pul artery**",
          "စာတန်း — **Normal sized heart**","အောက်စာတန်း — Pulmonary Stenosis"],
  high=["**ဘယ်ဘက် pulmonary artery ပဲ ကြီးပြီး ညာဘက် မကြီးတာ** က pulmonary stenosis ရဲ့ ထူးခြားချက် — သွေးစီးက ဘယ်ဘက်ကို တည့်တည့် ပစ်လိုက်လို့။"])

s(105,"Pulmonary Stenosis — MRI နဲ့ Flow",
  core="MRI မှာ valve ကို ဖြတ်ပြီး သွေးက အရှိန်နဲ့ ပန်းထွက်နေတာ မြင်ရတယ်။",
  points=["ဘယ်ဘက်အပေါ် — CXR၊ ခေါင်းစဉ် **Pulmonary Stenosis with Post-stenotic dilatation**",
          "ဘယ်ဘက်အောက် — CXR အနီးကပ်၊ မြှားနဲ့ ညွှန်",
          "ညာဘက် — MRI ၂ ချပ်၊ စာတန်း **Systolic flow acceleration (arrow) across the pulmonary valve into a severely dilated MPA**"])

s(106,"Post-stenotic Dilatation & Rounding of Apex",
  core="ကျဉ်းရာနေရာရဲ့ အောက်ဘက် ဖောင်းပြီး နှလုံး apex က လုံးဝိုင်းလာတယ် (RV ထူလာလို့)။",
  points=["CXR ၂ ချပ်","Pulmonary artery နေရာ ဖောင်းနေ","နှလုံး apex လုံးဝိုင်းလာ",
          "စာတန်း — **Post-stenotic dilatation & rounding of apex**"],
  high=["**Apex လုံးဝိုင်း/မြောက်တက်လာတာ = right ventricular hypertrophy။** TOF မှာလည်း ဒီအတိုင်းပဲ (slide 84)။"])

s(107,"Aortic Stenosis",
  core="LV နဲ့ aorta ကြားက valve ကျဉ်းတာ။",
  points=["ခေါင်းစဉ် slide — **Aortic Stenosis**"])

s(108,"Aortic Stenosis — အမျိုးအစား ၃ မျိုး", key=True,
  core="ကျဉ်းတဲ့နေရာက valve ရဲ့ **အောက် · valve မှာ · အထက်** — ၃ မျိုး ခွဲတယ်။",
  points=["**Subvalvular stenosis** — Membranous subaortic stenosis · Hypertrophic subaortic stenosis",
          "**Valvular aortic stenosis** — **Bicuspid aortic valve (most common CHD)** · Single horseshoe-shaped valve",
          "**Supravalvular aortic stenosis** — **Hourglass deformity of ascending aorta (William syndrome)** · Hyperplastic ascending aorta",
          "ညာဘက်ပုံကြမ်း — 1. Membranous · 2. Hypertrophic fibromuscular (subvalvular)",
          "အောက်ညာပုံကြမ်း — Normal · **Bicuspid (Most common)** · **Unicommissural (Horseshoe-shaped)**"],
  high=["🔴 **Bicuspid aortic valve က မွေးရာပါ နှလုံးချို့ယွင်းချက်ထဲမှာ အဖြစ်အများဆုံး** (slide 66 နဲ့ ချိတ်ဆက်ပါ)။",
        "**Hourglass (နာရီမှန်ပုံ) ascending aorta = William syndrome။** Supravalvular type ရဲ့ buzzword။"])

s(109,"Supravalvular Aortic Stenosis နဲ့ Valve ပုံစံများ",
  core="Valve ကို အပေါ်ကနေ ကြည့်ရင် ပုံစံ ၄ မျိုး၊ ပြီးတော့ supravalvular ၂ မျိုး။",
  points=["ဘယ်ဘက် — valve ပုံကြမ်း ၄ ခု — **Normal aortic valve** · **Bicuspid aortic valve** · **Senile aortic stenosis** · **Bicuspid aortic stenosis**",
          "ညာဘက် — **Hourglass** နဲ့ **Hyperplastic** ascending aorta ပုံကြမ်း",
          "ခေါင်းစဉ် — Supravalvular aortic stenosis"],
  high=["**Senile (calcific) aortic stenosis က အသက်ကြီးသူမှာ အဖြစ်အများဆုံး။ Bicuspid valve က အသက်ငယ်သူမှာ (၄၀–၆၀ ကြား) အဖြစ်အများဆုံး။**"])

s(110,"Aortic Stenosis — Normal နဲ့ ယှဉ်ကြည့်ခြင်း", key=True,
  core="AS ရဲ့ CXR ၂ ချက် — **ascending aorta ဖောင်းတာ** နဲ့ **valve မှာ ထုံးတက်တာ**။",
  points=["အပေါ် — **Normal Chest** (PA နဲ့ lateral)",
          "အောက်ဘယ် — မြှားနီနဲ့ ညွှန်၊ စာတန်း **Post-stenotic dilatation**",
          "အောက်ညာ — Lateral film၊ စက်ဝိုင်းအပြာနဲ့ ဝိုင်းပြ၊ စာတန်း **Calcified Valve**",
          "ခေါင်းစဉ် — Aortic Stenosis"],
  high=["🔴 **Valve calcification ကို lateral film မှာ အကောင်းဆုံး မြင်ရတယ်** — PA မှာ ကျောရိုးနဲ့ ထပ်နေလို့။",
        "**AS မှာ နှလုံးအရွယ် ကြာကြာ ပုံမှန်ကျန်တယ်** — LV က ထူလာတာ (hypertrophy) ဖြစ်ပြီး ချဲ့ထွက်တာ မဟုတ်လို့။"])

s(111,"Aortic Stenosis — Prominence of Ascending Aorta",
  core="Valve ကျဉ်းရာကို ဖြတ်ပြီး သွေးက အရှိန်နဲ့ ရိုက်ခတ်လို့ **အောက်ဘက် aorta ဖောင်းလာတယ်**။",
  points=["CXR PA","မြှားနီနဲ့ ညွှန်ပြ — **Prominence of ascending aorta from post-stenotic dilatation**",
          "ညာဘက် အထက်ပိုင်း mediastinum က ဖောင်းထွက်နေ","အောက်စာတန်း — Aortic Stenosis"],
  high=["**Post-stenotic dilatation က AS နဲ့ PS နှစ်ခုလုံးမှာ ဖြစ်တယ်။** AS မှာ **ascending aorta (ညာဘက်)**၊ PS မှာ **main pulmonary artery (ဘယ်ဘက်)** — ဒီနေရာနဲ့ ခွဲပါ။"])

s(112,"Valvular နဲ့ Supra-valvular Aortic Stenosis ယှဉ်ကြည့်ခြင်း",
  core="Angiogram နဲ့ MRI မှာ ကျဉ်းတဲ့နေရာက valve မှာလား valve အထက်မှာလား ရှင်းရှင်း မြင်ရတယ်။",
  points=["ဘယ်ဘက် — Angiogram၊ မြှားနီတွေနဲ့ valve နေရာကို ညွှန်၊ စာတန်း **Valvular**",
          "ညာဘက် — MRI၊ စာတန်း **Supra-valvular**"])

s(113,"Thank You",
  core="ကျေးဇူးတင်ပါတယ် slide။",
  points=["ခေါင်းစဉ် — Thank You"])

s(114,"ACYANOSIS — ပြန်လည်နှစ်သိမ့်ခြင်း", key=True,
  core="**ဆရာက ဒီ slide ကို ၂ ခါ ပြထားတယ် (slide 58 နဲ့ ဒီမှာ) — ဒါ အမေးမယ့် သဲလွန်စ။**",
  points=["**ASD**","**VSD**","**PDA**","**COARCTATION OF AORTA**"],
  high=["🔴 **ပြာမနေဘဲ အဆုတ်သွေးကြောများ = ASD · VSD · PDA · Coarctation။** ဒီ ၄ ခု အလွတ်ရပါစေ။"])

s(115,"CYANOSIS — ပြန်လည်နှစ်သိမ့်ခြင်း", key=True,
  core="**ဒီ slide ကိုလည်း ၂ ခါ ပြထားတယ် (slide 59 နဲ့ ဒီမှာ)။**",
  points=["**DECREASED PULMONARY VASCULATURE** — Tetralogy of Fallot · Ebstein's anomaly · Tricuspid atresia · Pulmonary stenosis with ASD",
          "**INCREASED PULMONARY VASCULATURE** — Transposition of great arteries · Truncus arteriosus · Total anomalous pulmonary venous return · Single ventricle · Double outlet right ventricle"],
  high=["🔴 **ပြာနေရင် — သွေးကြောနည်းရင် TOF/Ebstein/Tricuspid atresia၊ သွေးကြောများရင် TGA/Truncus/TAPVR။**"])

s(116,"Conclusion — အနှစ်ချုပ်", key=True,
  core="🔴 **ဒီ slide တစ်ခုတည်းက lecture တစ်ခုလုံးရဲ့ အဖြေ။ ဘာမှ အချိန်မရှိရင် ဒါပဲ ကျက်ပါ။**",
  points=["**History: Acyanosis or Cyanosis**","**PA and Lateral Chest:**","· Situs","· Side of Aortic Arch",
          "· Pulmonary vascularity","· **Chamber enlargement due to volume overload:**",
          "🔴 **Right sided chamber enlargement = ASD**","🔴 **Left sided chamber enlargement = PDA**",
          "🔴 **Bilateral ventricular enlargement = VSD**",
          "· Bone and soft tissue changes. Eg: **rib notching in PDA** ← slide မှာ ဒီလို ရေးထားတယ်"],
  high=["🔴 **ဒီ ၃ ကြောင်းက ဒီ lecture ရဲ့ အမေးအများဆုံး MCQ ပါ —**",
        "**ညာဘက် ကြီး = ASD · ဘယ်ဘက် ကြီး = PDA · နှစ်ဖက်လုံး ကြီး = VSD**"],
  trap=["⚠️ **Slide မှာ \"rib notching in PDA\" လို့ ရေးထားပေမဲ့၊ rib notching က တကယ်တော့ COARCTATION OF THE AORTA ရဲ့ လက္ခဏာပါ။** ဒီ deck ရဲ့ slide 89–92 ကိုယ်တိုင်က rib notching ကို coarctation အောက်မှာ ပြထားတယ်။ **စာမေးပွဲမှာ rib notching ဆိုရင် coarctation ကို ရွေးပါ။**"])

C = {
  "title": "03 · Cardiovascular Radiology",
  "subtitle": "116 slides · Dr. Moe Phyu Zaw · မွေးရာပါနဲ့ ရရှိလာတဲ့ နှလုံးရောဂါများကို CXR နဲ့ ဖတ်နည်း",
  # deck-local short forms — safe here because this whole deck is cardiac (TASTE #77)
  "abbrev": {
    "LA": "Left Atrium", "LV": "Left Ventricle", "RA": "Right Atrium", "RV": "Right Ventricle",
    "AS": "Aortic Stenosis", "MR": "Mitral Regurgitation", "PS": "Pulmonary Stenosis",
    "TGA": "Transposition of the Great Arteries", "TAPVR": "Total Anomalous Pulmonary Venous Return",
    "DORV": "Double Outlet Right Ventricle", "CHD": "Congenital Heart Disease",
    "MPA": "Main Pulmonary Artery", "LSCA": "Left Subclavian Artery",
    "LAD": "Left Anterior Descending artery", "LCX": "Left Circumflex artery", "RCA": "Right Coronary Artery",
    "FFD": "Focus-to-Film Distance", "PTH": "Pulmonary Hypertension", "RAO": "Right Anterior Oblique",
  },
  "top": [
    "🔴 **Conclusion (slide 116)** — **ညာဘက်ကြီး = ASD · ဘယ်ဘက်ကြီး = PDA · နှစ်ဖက်လုံးကြီး = VSD**",
    "**ချဉ်းကပ်နည်း ၅ ဆင့် (slide 16)** — Situs → Aortic arch ဘက် → Chamber → Pulmonary vascularity → Bone/soft tissue",
    "**ပြာလား မပြာလား + အဆုတ်သွေးကြော များလား နည်းလား** (slide 58, 59) — ဒီ ၂ ခုနဲ့ ရောဂါ အုပ်စု ၄ စု ခွဲ",
    "**Tetralogy of Fallot ၄ ချက် + boot-shaped heart** (slide 83, 84)",
    "**Rib notching နဲ့ Figure-3 sign = Coarctation of the Aorta** (slide 89, 92)",
    "**LA enlargement ၄ ချက်** — double right heart border · left bronchus တက် · carina ကျယ် · appendage ဖောင်း (slide 25)",
    "**LV = ဘေး+အောက် · RV = ဘေး+အပေါ်** (slide 26, 27)",
    "**MS = နှလုံးသိပ်မကြီး · MR = နှလုံးအလွန်ကြီး** (slide 100)",
    "**Eisenmenger = L→R shunt ကြာလို့ R→L ပြောင်းပြန်ဖြစ်ပြီး ပြာလာတာ** (slide 68)",
    "**CTR ပုံမှန် ၅၀% အောက်၊ PA film မှာသာ တိုင်းရ** (slide 11, 14)",
    "**Marked cardiomegaly ၄ ခု** — cardiomyopathy · pericardial effusion · multivalvular · Ebstein (slide 28)",
  ],
  "foot": "03 Cardiovascular · 116 slides · slide ပေါ်မှာ တကယ်ရှိတာကိုပဲ points မှာ ရေးထားတယ်။ 🌟 Exam box က ထပ်ဖြည့် အသိပညာ။ ⚠️ box တစ်ခုမှာ slide ကိုယ်တိုင် မှားနေတာကို ထောက်ပြထားတယ် (slide 116)။",
  "slides": S,
}
json.dump(C, open(__file__.replace(".py", ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("slides:", len(S), "| key:", sum(1 for v in S.values() if v.get("key")))
