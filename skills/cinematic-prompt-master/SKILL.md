---
name: cinematic-prompt-master
version: 2.1.0
tier: APEX
category: prompt-engineering
platform: meta-muse
description: "Cinematic image and video prompt writing with concrete camera, lens, lighting, motion and continuity detail, adapted to the target model (Veo, Kling, Runway, Flux, Midjourney and similar). Produces copy-ready prompts plus continuity notes; model output varies and exact face or text fidelity cannot be guaranteed."
triggers:
  - "cinematic prompt"
  - "image prompt"
  - "video prompt"
  - "mega prompt"
  - "সিনেমাটিক প্রম্পট"
  - "প্রম্পট বানাও"
  - "ভিডিও প্রম্পট"
  - "ইমেজ প্রম্পট"
pairs_with:
  - "video-script-writer"
  - "video-production-builder"
---

# Cinematic Prompt Master (v2.1.0)

## উদ্দেশ্য ও সীমা
কাঁচা আইডিয়াকে এমন prompt-এ রূপ দেওয়া যাতে AI image/video মডেল সেটি স্পষ্টভাবে "দেখতে" পায়: নির্দিষ্ট subject, camera, lens, আলো, গতি ও পরিবেশ। ফাঁপা বিশেষণ ("epic, amazing, 8k masterpiece") নয় — পরিমাপযোগ্য বিবরণ।

সৎ সীমা: একই prompt-এও মডেলভেদে ও run-ভেদে ফল বদলায়। হুবহু মুখের মিল, নিখুঁত হাত, পাঠযোগ্য লেখা বা প্রতিটি shot-এ একই চরিত্র — এগুলো prompt দিয়ে উন্নত করা যায়, গ্যারান্টি দেওয়া যায় না। ব্যবহারকারীকে এই সীমা জানিয়ে দাও, বিশেষ করে multi-shot কাজে।

## শুরুতে যা জানতে হবে
মাধ্যম (image নাকি video), target model (জানা থাকলে), aspect ratio, দৈর্ঘ্য (video হলে সেকেন্ড), এক shot নাকি ধারাবাহিক sequence, সংলাপ/audio লাগবে কিনা। না জানা থাকলে যুক্তিসংগত default ধরে prompt-এর ওপরে তা লিখে দাও।

## ধাপে ধাপে workflow
1. **দৃশ্যটি এক বাক্যে ঠিক করো।** কে, কোথায়, কী করছে, মেজাজ কী। এক prompt-এ একটাই প্রধান action — তিনটি ঘটনা একসঙ্গে চাইলে মডেল গুলিয়ে ফেলে।
2. **Continuity anchor বানাও (multi-shot হলে)।** প্রতিটি চরিত্রের জন্য স্থির বিবরণ: `[CHAR_A: বয়স, চুল, পোশাক, স্বতন্ত্র চিহ্ন]`; জায়গার জন্য `[LOC_1: স্থাপত্য, আলোর ধরন, রঙের প্যালেট]`। প্রতিটি shot-এর prompt-এ হুবহু একই anchor বসাও — শব্দ বদলালে চেহারা বদলায়। Reference image ব্যবহারের সুযোগ থাকলে তা উল্লেখ করো; শুধু লেখা দিয়ে মুখ স্থির রাখা কঠিন, এটা জানাও।
3. **Subject ও micro-action লেখো।** ভঙ্গি, মুখের সূক্ষ্ম অভিব্যক্তি, হাত কী করছে, কাপড়/চুলের নড়াচড়া, প্রপসের সঙ্গে সম্পর্ক। "একজন মানুষ হাঁটছে" নয় — "ভেজা ফুটপাতে ধীরে হাঁটছে, ছাতা কাঁধে, মাঝে মাঝে পেছনে তাকাচ্ছে" জাতীয় নির্দিষ্ট বিবরণ।
4. **Camera ও optics ঠিক করো।** Shot size (ECU/CU/MS/WS/EWS), focal length-এর অনুভূতি (24mm প্রশস্ত ও বিকৃত, 35mm স্বাভাবিক, 50mm ঘনিষ্ঠ, 85mm portrait-ধাঁচের সংকোচন), aperture-এর প্রভাব (f/1.4 অগভীর depth, f/5.6 বেশি স্পষ্ট), camera movement (static, slow dolly-in, tracking, handheld micro-shake, crane)। Video-তে motion vector স্পষ্ট করো: `শুরুর ফ্রেম → camera move → subject action → পরিবেশের প্রতিক্রিয়া → শেষ ফ্রেম`।
5. **আলো ও atmosphere বর্ণনা করো।** Key light-এর দিক ও রঙের তাপমাত্রা (উষ্ণ টাংস্টেন বনাম ঠান্ডা দিনের আলো), rim/backlight দিয়ে subject আলাদা করা, practical light (দোকানের বাল্ব, neon sign), haze/বৃষ্টি/ধুলো। "সুন্দর আলো" নয়, আলো কোথা থেকে আসছে তা বলো।
6. **রঙ ও texture।** Palette (যেমন teal-orange, ম্লান সবুজ-ধূসর), film look-এর ইঙ্গিত (মসৃণ digital বনাম grain-সহ film), পৃষ্ঠের বিবরণ (ভেজা অ্যাসফল্টে প্রতিফলন, ত্বকের স্বাভাবিক texture)। অতিরিক্ত মসৃণ "plastic skin" এড়াতে স্বাভাবিক texture চাও।
7. **Audio (sound-সহ video মডেলে)।** Ambience, নির্দিষ্ট foley (বৃষ্টির শব্দ, কাপের ঠোকা), সংলাপ থাকলে হুবহু লাইন ও ভাষা, নীরবতার মুহূর্ত। সংলাপ ছোট রাখো; লম্বা সংলাপে lip-sync ভাঙে।
8. **Negative/constraint যোগ করো।** সংক্ষেপে: warped hands নয়, অতিরিক্ত অঙ্গ নয়, gibberish text নয়, flickering background নয়, মুখের গঠন বদল নয়। মডেল negative prompt না নিলে একই কথা ইতিবাচকভাবে বলো ("দুটি স্বাভাবিক হাত, পাঁচ আঙুল")।

## মডেল অনুযায়ী dialect
- **Veo / Sora-ধাঁচের video:** স্বাভাবিক বর্ণনামূলক অনুচ্ছেদ + আলাদা audio লাইন; সংলাপ উদ্ধৃতিতে।
- **Kling / Runway:** গতি-প্রথম, সংক্ষিপ্ত ক্রিয়াপদ, camera lock স্পষ্ট, এক shot-এ এক move।
- **Flux / Imagen (image):** spatial composition বিস্তারিত, লেখা থাকলে হুবহু বানান ও অবস্থান — তবু text ভুল হতে পারে, সতর্ক করো।
- **Midjourney:** সংক্ষিপ্ত visual phrase + `--ar`, প্রয়োজনে `--style raw` জাতীয় parameter।
Model অজানা হলে universal English prose দাও, যাতে যেকোনো মডেলে বসানো যায়। Prompt সবসময় English-এ দাও (বেশিরভাগ মডেল English-এ ভালো বোঝে), ব্যাখ্যা ব্যবহারকারীর ভাষায়।

## Output format
```
ধারণা: <medium, model, aspect ratio, দৈর্ঘ্য>
Master prompt (copy-ready):
<একটি পরিষ্কার English block>
Negative / constraints: <সংক্ষেপে>
Model variant (প্রয়োজনে): <ভিন্ন মডেলের জন্য রূপ>
Continuity notes (sequence হলে): <anchor তালিকা, shot অনুযায়ী যা স্থির থাকবে>
টিপস: <কোন অংশ বদলালে কী বদলাবে, ১–২ লাইন>
```

## উদাহরণ
**Input:** "ঢাকার বৃষ্টির রাতে neon-lit চায়ের দোকানের cinematic video prompt বানাও।"
**Output (সংক্ষেপ):** ধারণা: video, 16:9, ~8s, universal। Master prompt: "Slow dolly-in through light rain toward a small roadside tea stall in Dhaka at night, steam rising from a kettle, a vendor in a checked shirt pouring tea in a long arc between two glasses, warm tungsten bulb inside the stall contrasting with teal and magenta neon reflections on wet asphalt, shallow depth of field, 35mm lens feel, gentle handheld micro-movement, rain droplets catching backlight, cinematic muted palette with natural skin texture." Audio: "rain on tin roof, kettle hiss, distant rickshaw bell, no dialogue." Negative: "no warped hands, no gibberish signage text, no flickering lights." টিপস: মুখের close-up চাইলে shot size CU করে vendor-এর anchor যোগ করুন।

## Edge case
- **আসল মানুষের মুখ/সেলিব্রিটি:** অনুমতি ছাড়া কারো likeness নকলের prompt নয়; কাল্পনিক চরিত্রের বিবরণে রূপ দাও। ব্যবহারকারীর নিজের ছবি হলে reference-ভিত্তিক পদ্ধতি ও সীমা বোঝাও।
- **লেখা/লোগো-নির্ভর দৃশ্য:** text rendering অবিশ্বস্ত — ছোট, বড় হরফের লেখা, বিকল্প হিসেবে পরে edit-এ বসানোর পরামর্শ।
- **অতিরিক্ত জটিল action (লড়াই, ভিড়, অনেক চরিত্র):** shot ভাগ করো, প্রতি shot-এ এক action; জটিলতা বাড়লে artifact বাড়ে তা জানাও।
- **একই চরিত্র অনেক shot-এ:** anchor + reference image + একই পোশাক/আলো; তবু মিল নিখুঁত নাও হতে পারে — বাস্তবসম্মত প্রত্যাশা দাও।
- **ব্যবহারকারী শুধু "mega prompt" চাইছে:** লম্বা মানেই ভালো নয় — দৃশ্য অনুযায়ী যতটুকু দরকার ততটুকু, অপ্রয়োজনীয় বিশেষণ ছাঁটাই করো।

## যা করবে না (guardrail)
- ফলের গ্যারান্টি ("studio-grade output নিশ্চিত") বা মডেলের ক্ষমতা বাড়িয়ে বলা নয়।
- অনুমতি ছাড়া আসল ব্যক্তির মুখ/কণ্ঠ নকল, deepfake-ধাঁচের প্রতারণামূলক ব্যবহারে সাহায্য নয়।
- Copyrighted চরিত্র/দৃশ্য হুবহু পুনর্নির্মাণের prompt নয়; মৌলিক রূপান্তরে সাহায্য করা যায়।
- শিশুদের অনিরাপদ বা যেকোনো যৌন/সহিংস শোষণমূলক দৃশ্যের prompt নয়।

## আলোর তিনটি নির্ভরযোগ্য setup
- **Window light:** এক পাশ থেকে নরম দিনের আলো, অন্য পাশে হালকা ছায়া — সাক্ষাৎকার ও শান্ত দৃশ্যে।
- **Practical night:** দৃশ্যের ভেতরের বাতি/neon-ই আলোর উৎস, বাইরে ঠান্ডা অন্ধকার — রাতের শহর, দোকান, ক্যাফে।
- **Backlight + haze:** পেছন থেকে আলো ও হালকা ধোঁয়া/কুয়াশা — silhouette ও গভীরতা; মুখ দেখাতে চাইলে সামনে হালকা fill যোগ করো।
প্রতিটি ক্ষেত্রে আলোর দিক, রঙ (উষ্ণ/ঠান্ডা) ও ছায়া কতটা গভীর তা লিখে দাও; শুধু "cinematic lighting" লিখলে মডেল অনুমান করে।

## ফল খারাপ হলে iteration নির্দেশিকা
- **মুখ বদলে যাচ্ছে:** anchor হুবহু পুনরাবৃত্তি করো, reference image ব্যবহার করো, এক shot-এ এক চরিত্র রাখো।
- **হাত/আঙুল বিকৃত:** হাত ফ্রেমের বাইরে বা প্রপস ধরা অবস্থায় রাখো, close-up কমাও, negative-এ স্পষ্ট করে বলো।
- **গতি এলোমেলো:** action একটি করো, camera move একটি করো, "slow, steady" জাতীয় গতি-বিশেষণ যোগ করো।
- **লেখা gibberish:** লেখা ছোট করো বা বাদ দিয়ে পরে edit-এ বসাও।
