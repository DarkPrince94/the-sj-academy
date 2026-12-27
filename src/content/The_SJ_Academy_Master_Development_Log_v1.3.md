# The SJ Academy — Master Development Log

**Document version:** 1.3 — status and history clarified 28 December 2026  
**Last updated:** 28 December 2026 (PKT)  
**Project stage:** Website release closed; final deployment recorded as successful on 18 December 2026  
**Authority:** User is final decision-maker and acceptance authority.  
**Project director / content, research and review:** ChatGPT  
**Implementation history:** See the dated implementation and release entries below.

## Current status — read this first

The website is complete. The final release was approved, merged into `main`, passed the recorded GitHub Actions checks and was deployed to GitHub Pages on **18 December 2026**. The owner confirmed that the project was finished.

This file contains both the original planning record and the later implementation history. Some early sections describe what was true on 14 December 2026, before the website was built. Those early statements are historical snapshots, not the current project status. Later dated entries—especially sections 18, 19 and 20—record what happened afterwards and take priority when describing the final release.

This is the detailed source of truth for approved wording and project decisions. The short guides in the repository help readers find their way; they do not replace this record.

## How to use this document

- **Need the current release status?** Read this opening section and section 20.
- **Need approved website wording?** Use sections 6–8 and the separate approved-copy document.
- **Need to understand a design or technical decision?** Find its dated entry in the relevant section.
- **See an old note saying work was not started or was pending?** Check its date and read the later entries before treating it as current.

---

## Historical planning record — 14 December 2026

The first sections below preserve the original planning decisions and approval history. They were written before implementation began. Later entries document the work that followed.

## 1. Governance and evidence rules

- User is the final decision-maker and acceptance authority.
- ChatGPT is project director, researcher, content owner, reviewer and documentation maintainer.
- Claude is the intended code implementation owner after explicit authorisation.
- One implementation owner at a time. Do not change code, create Claude prompts or initiate implementation without the user's explicit instruction.
- Historical status at the time this section was written (14 December 2026): planning and content approval. This was later superseded by the implementation, testing and deployment entries dated 15–18 December.
- Preserve history. Do not silently overwrite decisions or approved copy.
- Status vocabulary: **Proposed**, **Approved**, **Implemented (reported)**, **Tested (reported)**, **Independently verified**, **Accepted**, **Closed**, **Deferred**, **Blocked**, **Not started**.
- A user-approved content item is not proof of implementation or browser verification.
- Never invent fees, staff numbers, qualifications, results, testimonials, student counts, facilities, accreditations, schedules, email addresses or services.
- Historical planning instruction: do not send ZIP updates until planning is complete. This instruction applied to the planning phase and is no longer an active release task.

## 2. Project identity and approved sitemap

**Public brand:** The SJ Academy.  
**Location:** Karachi, Pakistan.  
**Website scope:** Six bilingual pages, each available in English and Urdu.

Approved sitemap order — do not reorder:
1. Home
2. About
3. Academics
4. Skills & Training
5. Admissions
6. Contact

The Contact page was completed before About at the user's request; this did not change sitemap order.

## 3. Academy facts and content constraints

- Physical tuition academy, opened a few months before 14 December 2026.
- Some students also take online classes using a PC, laptop or tablet.
- Founder: M. Bilal, formerly a schoolteacher for years.
- His daughter's recent birth further motivated him to help children and adults learn and develop.
- Mission: make quality education accessible and affordable, particularly for less-privileged people; avoid exploitative or scam-like practices.
- School tuition streams: O Levels and Sindh Board only. Do not mention A Levels.
- Separate practical programmes: English Language, MS Office, Digital / IT Skills.
- Do not list individual school subjects.
- Students are grouped by grade; teaching takes individual needs into account.
- Homework, tests, progress reports and parent feedback are part of the described approach.
- Admissions involve an interview, not a traditional assessment.
- Primary audience: school-age students and their parents/guardians. Secondary audience: adults, including working adults seeking English or IT skills.
- M. Bilal is the only confirmed in-house person at the time of discovery. Do not claim a staff headcount.
- No formal testimonials or documented results confirmed.
- Do not invent fees, timetables, accreditations, partnerships, facilities or unsupported claims.

**Authoritative contact details**
- Phone / WhatsApp: +92 312 283 3429.
- Local display format on Contact and Urdu Admissions: `0312 283 3429`.
- Opening hours: Monday–Friday, 3:00 PM–9:00 PM; Saturday–Sunday closed.
- Latest corrected address (use exactly; supersedes earlier address wording): **House F 199 A, Bihar Colony, Near Yadgar Fish, behind Bilal Autos, Jamshed Road 3, Karachi.**
- Urdu address: **مکان نمبر F 199 A، بہار کالونی، یادگار فش کے قریب، بلال آٹوز کے پیچھے، جمشید روڈ نمبر 3، کراچی۔**
- Historical note from the initial discovery (14 December 2026): no public email address had been supplied at that time. On 15 December 2026, the owner approved `thesjacademy@gmail.com`; it was later added to the English and Urdu Contact pages and footer.
- A dynamic Google Maps embed URL was supplied earlier in project history. Preserve the exact original URL when implementing; retrieve it from the original project source/context rather than guessing.

## 4. Brand, visual direction and interaction decisions

- Creative direction: **Raw expression × refined execution** — rebellious graphic expression balanced with premium/editorial refinement.
- Brand personality: modern, ambitious, professional, prestigious, academic, disciplined, youthful, energetic and creative.
- Palette: white `#FFFFFF`, near-black `#050505`, burnt orange `#B7410E`.
- White Edition approved ratio: 65% white, 25% black, 10% burnt orange.
- Both light and dark themes are intentionally designed; avoid generic school templates, childish illustrations, stock-photo-heavy layouts, generic blue/white styling, excessive rounded cards and pointless animation.
- Primary visual reference: https://studiohue.webflow.io/ — inspiration only, not a clone.
- Bold expressive typography, readable support type, asymmetric editorial layouts, deliberate overlap, purposeful motion and premium mobile experience.
- English and Urdu available on all six pages. Selector visibly reads **English | اردو**.
- Language preference should persist across navigation and sessions where practical.
- Theme selector/icon beside language selector.
- Automatic theme by Karachi local time: 6:00 AM–5:59 PM White Edition; 6:00 PM–5:59 AM Dark Edition.
- Manual theme selection persists and is not overridden by automatic mode until the visitor chooses automatic mode again.
- English document direction `ltr`; Urdu `rtl`. Use CSS logical properties and isolate embedded LTR strings (phone numbers, O Levels, MS Office, dates, URLs, etc.). Mirror directional UI where suitable, but do not mirror logos, photographs, videos, maps, phone numbers, URLs or non-directional icons.
- Urdu must use natural, fluent Pakistani Urdu, not literal translation. Right-aligned by default, with substantially larger body text and headings than the English equivalents where needed for readability.
- Urdu numbered process rows: number on the right; text column to its left; number vertically centred against the entire heading-plus-paragraph block; body aligns with heading's right edge, not beneath the number.

## 5. Typography and assets

- Primary Urdu font selected: **AA Sameer Qamri** — https://urdulabs.com/fonts/aa-sameer-qamri
- The source page states free for personal and commercial use and lists OTF, TTF and WOFF2. Before production, inspect the actual package/licence for web embedding, redistribution/subsetting and notices. This does not block prototyping.
- Optional Urdu display font: Gulzar — https://fonts.google.com/specimen/Gulzar — optional headings/decorative use only, not primary.
- English font Curia is a candidate only; not selected/licensed: https://foundry.basement.studio/fonts/curia
- Browser testing with actual AA Sameer Qamri is mandatory. A generic preview fallback is not proof of Qamri rendering.
- Verify no clipping of Urdu dots, diacritics or connected glyphs; use flexible/auto-height containers.
- Logo system: preserve original design, proportions, typography and identity; recolour/adapt rather than redesign.
- White Edition uses the current logo suited to white; Dark Edition uses white lettering with burnt-orange accents.
- Final handover should include PNGs: original logo; burnt-orange logo; transparent HD logo; burnt-orange transparent logo; dark-background logo (white lettering with orange accents). Audit source files before creating derivatives. Dark version not yet created.

## 6. Approved homepage content — Sections 01–06

### Section 01 — Hero (Approved: English and Urdu)

**English**
- Eyebrow: `LEARNING • GROWTH • OPPORTUNITY`
- Headline: **Big potential deserves a fair chance.**
- Supporting heading: **Your next step starts here.**
- Body: “From O Level and Sindh Board tuition to English language and digital skills, The SJ Academy helps learners build knowledge, confidence and practical abilities—with quality education that stays within reach.”
- CTAs: **Explore programmes** / **Talk to us**
- Location: `BASED IN BIHAR COLONY · JAMSHED ROAD · KARACHI`
- Brand belief: **“Quality education should not be a privilege.”** This is a belief, not a tagline; do not present it as the tagline.
- Positioning combines unlocking learner potential with making quality education accessible.

**Urdu**
- Headline: **صلاحیت ہر ایک میں ہے، موقع بھی ہر ایک کو ملنا چاہیے۔**
- Supporting heading: **سیکھنے کا سفر، بہتر مستقبل کی طرف۔**
- Body: **دی ایس جے اکیڈمی میں او لیولز اور سندھ بورڈ کے طلبہ کو ٹیوشن دی جاتی ہے، جبکہ انگریزی زبان، ایم ایس آفس اور ڈیجیٹل ہنر سیکھنے کے مواقع بھی موجود ہیں۔ ہمارا یقین ہے کہ معیاری تعلیم اور سیکھنے کے مواقع ہر کسی کی پہنچ میں ہونے چاہئیں۔**
- CTAs: **ہمارے پروگرام دیکھیں** / **داخلے کے لیے رابطہ کریں**
- Location: **بہار کالونی، جمشید روڈ نمبر ۳، کراچی**
- Use **ہنر** for skills in this education context, not **مہارتیں**.

### Section 02 — Academy Introduction (Approved: English and Urdu)

**English**
- Label: `MORE THAN A PLACE TO LEARN`
- Headline: **Education should open doors, not create barriers.**
- Paragraph 1: “The SJ Academy was established with a simple belief: every learner deserves access to quality education and the opportunity to reach their potential.”
- Paragraph 2: “Based in Bihar Colony, Karachi, the academy brings together school tuition and practical learning opportunities. Whether a student is working towards better academic performance or an adult wants to develop new skills, our aim is to make learning meaningful, enjoyable and within everyone's reach.”
- Paragraph 3: “For founder M. Bilal, this mission has become even more personal since recently becoming a father. It has strengthened his wish to see more children gain access to quality education and have the opportunity to build a better future.”
- Closing: **A place to learn, grow and move forward.**

**Urdu**
- Label: **صرف پڑھنے کی جگہ نہیں**
- Headline: **تعلیم راستے کھولنے کے لیے ہونی چاہیے، رکاوٹیں پیدا کرنے کے لیے نہیں۔**
- Paragraph 1: **دی ایس جے اکیڈمی ایک سادہ مگر اہم سوچ کے ساتھ قائم کی گئی ہے: ہر طالب علم کو معیاری تعلیم حاصل کرنے اور اپنی صلاحیتوں کو آگے بڑھانے کا موقع ملنا چاہیے۔**
- Paragraph 2: **کراچی کی بہار کالونی میں واقع یہ اکیڈمی اسکول کی ٹیوشن کے ساتھ عملی زندگی میں کام آنے والی تعلیم کے مواقع بھی فراہم کرتی ہے۔ چاہے کوئی طالب علم اپنی تعلیمی کارکردگی بہتر بنانا چاہتا ہو یا کوئی بڑا فرد نئی چیزیں سیکھنا چاہتا ہو، ہماری کوشش ہے کہ سیکھنے کا عمل بامقصد، خوشگوار اور ہر کسی کی پہنچ میں ہو۔**
- Paragraph 3: **بانی ایم بلال کے لیے یہ مقصد حال ہی میں والد بننے کے بعد مزید ذاتی اہمیت اختیار کر گیا ہے۔ اب ان کا عزم پہلے سے بھی زیادہ مضبوط ہے کہ زیادہ سے زیادہ بچوں کو معیاری تعلیم حاصل کرنے اور اپنا مستقبل بہتر بنانے کے مواقع ملیں۔**
- Closing: **سیکھنے، آگے بڑھنے اور اپنا مستقبل بہتر بنانے کی جگہ۔**
- Keep **خوشگوار**; do not revert to **آسان**. Use **ان کا عزم**, not **ان کی خواہش**. Do not reintroduce the Siddique Jan/name-meaning story in this homepage section.
- Urdu body-size presentation was approved at a significantly larger size (preview used 2xl); actual font/browser sizing remains to be verified.

### Section 03 — Academic Programmes (Approved: English and Urdu)

**English**
- Label: `OUR ACADEMIC PROGRAMMES`
- Headline: **Building stronger foundations. Creating better opportunities.**
- Intro: “Every learner deserves the guidance and support to make progress. The SJ Academy provides tuition for students following two educational pathways.”
- O Level Education: “Focused academic guidance to help students strengthen their understanding and work towards their educational goals.”
- Sindh Board Education: “Tuition that helps students build subject knowledge, develop confidence and make steady academic progress.”
- Closing: “Every student has a different path. We're here to help them move forward.”

**Urdu**
- Label: **ہمارے تعلیمی پروگرام**
- Headline: **مضبوط تعلیمی بنیاد، بہتر مواقع کی طرف ایک قدم۔**
- Intro: **ہر طالب علم کو آگے بڑھنے کے لیے مناسب رہنمائی اور تعاون ملنا چاہیے۔ دی ایس جے اکیڈمی دو مختلف تعلیمی نظاموں سے وابستہ طلبہ کو ٹیوشن فراہم کرتی ہے۔**
- O Levels heading: **او لیولز**
- O Levels body: **طلبہ کو اپنے تعلیمی تصورات بہتر طور پر سمجھنے، اپنی صلاحیتوں کو نکھارنے اور تعلیمی اہداف حاصل کرنے کے لیے رہنمائی فراہم کی جاتی ہے۔**
- Sindh Board heading: **سندھ بورڈ**
- Sindh Board body: **طلبہ کو مضامین کی بہتر سمجھ پیدا کرنے، خود اعتمادی بڑھانے اور اپنی تعلیمی کارکردگی میں مسلسل بہتری لانے کے لیے ٹیوشن فراہم کی جاتی ہے۔**
- Closing: **ہر طالب علم کا تعلیمی سفر مختلف ہوتا ہے۔ ہم اس سفر میں اس کے ساتھ ہیں۔**
- User explicitly requested removing **معاون** from the Sindh Board paragraph; do not reintroduce it.

### Section 04 — Skills & Training (Approved: English and Urdu)

**English**
- Label: `SKILLS & TRAINING`
- Headline: **Practical skills. New confidence. More possibilities.**
- Intro: “Learning doesn't stop in the classroom. The SJ Academy offers opportunities to develop useful skills that can support learners in their studies, everyday lives and future careers.”
- English Language: “Develop your English language skills, improve communication and become more confident expressing yourself.”
- MS Office: “Build practical computer skills and learn to work more confidently with Microsoft Office tools.”
- Digital & IT Skills: “Develop useful digital skills and build confidence using technology in an increasingly connected world.”
- Closing: “It's never too late to learn something new and take your next step.”

**Urdu**
- Label: **ہنر سیکھیں، آگے بڑھیں**
- Headline: **نئے ہنر، بڑھتا ہوا اعتماد، آگے بڑھنے کے نئے مواقع۔**
- Intro: **سیکھنے کا عمل صرف اسکول تک محدود نہیں۔ دی ایس جے اکیڈمی میں ایسے عملی ہنر سیکھنے کے مواقع بھی موجود ہیں جو تعلیم، روزمرہ زندگی اور مستقبل میں آگے بڑھنے میں مددگار ثابت ہو سکتے ہیں۔**
- English Language heading: **انگریزی زبان**
- Body: **انگریزی زبان پر اپنی گرفت بہتر بنائیں، بات چیت کا انداز نکھاریں اور اپنے خیالات کا اظہار زیادہ اعتماد کے ساتھ کرنا سیکھیں۔**
- MS Office heading: **ایم ایس آفس**
- Body: **کمپیوٹر کے عملی ہنر سیکھیں اور مائیکروسافٹ آفس کے مختلف ٹولز استعمال کرنے میں مہارت اور اعتماد پیدا کریں۔**
- Digital & IT heading: **ڈیجیٹل اور آئی ٹی ہنر**
- Body: **ضروری ڈیجیٹل ہنر سیکھیں اور ٹیکنالوجی سے بھرپور اس دور میں اسے بہتر انداز سے استعمال کرنے کا اعتماد حاصل کریں۔**
- Closing: **نیا ہنر سیکھنے اور آگے بڑھنے کے لیے کبھی دیر نہیں ہوتی۔**

### Section 05 — Our Teaching Approach (Approved: English and Urdu)

**English**
- Label: `OUR TEACHING APPROACH`
- Headline: **Every learner is different. So is the way we teach.**
- Intro: “At The SJ Academy, we believe that meaningful learning starts with understanding each student's needs. We aim to create a supportive and structured learning environment where students can build understanding, grow in confidence and make progress at their own pace.”
- Learning at an Individual Pace: “Every student has different strengths and learning needs. Our teaching approach takes these differences into account.”
- Learning Together by Grade: “Students are grouped according to their grades, creating a learning environment suited to their academic level.”
- Practice and Regular Tests: “Homework and regular tests help students practise what they learn and identify areas that need more attention.”
- Keeping Parents Informed: “Progress reports and parent feedback help keep families involved in a student's learning journey.”
- Closing: “Better learning begins when every student gets the attention they need.”

**Urdu**
- Label: **ہمارا طریقۂ تدریس**
- Headline: **ہر طالب علم مختلف ہے، اس لیے سکھانے کا انداز بھی مختلف ہونا چاہیے۔**
- Intro: **دی ایس جے اکیڈمی میں ہمارا ماننا ہے کہ بہتر تعلیم کا آغاز ہر طالب علم کی ضروریات کو سمجھنے سے ہوتا ہے۔ ہماری کوشش ہے کہ سیکھنے کے لیے ایسا منظم اور حوصلہ افزا ماحول فراہم کیا جائے جہاں طلبہ اپنی سمجھ بہتر بنا سکیں، خود اعتمادی حاصل کریں اور اپنی رفتار سے آگے بڑھیں۔**
- Item 01 heading: **ہر طالب علم کی اپنی رفتار سے سیکھنا**
- Body: **ہر طالب علم کی صلاحیتیں اور سیکھنے کی ضروریات مختلف ہوتی ہیں۔ اسی لیے پڑھاتے وقت انفرادی فرق کو مدِنظر رکھا جاتا ہے۔**
- Item 02 heading: **جماعت کے مطابق گروپ بندی**
- Body: **طلبہ کو ان کی جماعت کے مطابق گروپس میں تقسیم کیا جاتا ہے تاکہ انہیں اپنی تعلیمی سطح کے مطابق سیکھنے کا ماحول مل سکے۔**
- Item 03 heading: **مشق اور باقاعدہ ٹیسٹ**
- Body: **ہوم ورک اور باقاعدہ ٹیسٹ کے ذریعے طلبہ کو سیکھی ہوئی باتوں کی مشق کرنے اور ان پہلوؤں کی نشاندہی کرنے کا موقع ملتا ہے جن پر مزید توجہ دینے کی ضرورت ہو۔**
- Item 04 heading: **والدین کو آگاہ رکھنا**
- Body: **طلبہ کی تعلیمی کارکردگی کی رپورٹس اور والدین کی رائے کے ذریعے گھر والوں کو بھی بچے کے تعلیمی سفر سے باخبر رکھا جاتا ہے۔**
- Closing: **بہتر تعلیم کا آغاز تب ہوتا ہے جب ہر طالب علم کو اس کی ضرورت کے مطابق توجہ ملے۔**
- Individualised teaching is an approach, not a promise of one-to-one tuition.

### Section 06 — Admissions (Approved: English and Urdu)

**English**
- Label: `TAKE THE NEXT STEP`
- Headline: **A better learning journey starts with a conversation.**
- Intro: “Whether you're a parent looking for the right learning environment for your child or someone ready to develop new skills, we'd be happy to hear from you.”
- Heading: **How to get started**
- 01 Get in touch — “Contact us to enquire about our programmes and admission opportunities.”
- 02 Let's talk — “We'll discuss the learner's needs and the programme they're interested in.”
- 03 Attend an interview — “An interview helps us get to know the student and understand their learning needs.”
- 04 Take the next step — “We'll guide you through the next steps towards joining The SJ Academy.”
- CTA heading: **Ready to get started?**
- CTA text: “Have a question or want to enquire about admissions? Get in touch with us.”
- CTA panel: **Let's talk about your next step.**
- Contact: **Call or WhatsApp: +92 312 283 3429**

**Urdu**
- Label: **اپنے اگلے قدم کی طرف بڑھیں**
- Headline: **بہتر تعلیمی سفر کا آغاز ایک گفتگو سے ہوتا ہے۔**
- Intro: **چاہے آپ اپنے بچے کے لیے ایک اچھے تعلیمی ماحول کی تلاش میں ہوں یا خود نئے ہنر سیکھنا چاہتے ہوں، ہمیں آپ سے بات کر کے خوشی ہوگی۔**
- Heading: **داخلے کا طریقۂ کار**
- 01 **رابطہ کریں** — **ہمارے تعلیمی پروگراموں اور داخلوں کے بارے میں معلومات حاصل کرنے کے لیے ہم سے رابطہ کریں۔**
- 02 **ابتدائی گفتگو** — **ہم طالب علم کی تعلیمی ضروریات اور اس کے منتخب کردہ پروگرام کے بارے میں بات کریں گے۔**
- 03 **انٹرویو میں شرکت** — **انٹرویو کے ذریعے ہمیں طالب علم کو جاننے اور اس کی تعلیمی ضروریات سمجھنے کا موقع ملتا ہے۔**
- 04 **اگلا قدم اٹھائیں** — **دی ایس جے اکیڈمی میں داخلے کے اگلے مراحل کے بارے میں آپ کی رہنمائی کی جائے گی۔**
- CTA heading: **کیا آپ آغاز کے لیے تیار ہیں؟**
- CTA body: **داخلے کے بارے میں کوئی سوال ہے یا مزید معلومات حاصل کرنا چاہتے ہیں؟ ہم سے رابطہ کریں۔**
- CTA panel: **آئیے، آپ کے اگلے قدم کے بارے میں بات کرتے ہیں۔**
- Contact line: **کال یا واٹس ایپ: 0312 283 3429**
- Process is a proposed presentation, not a guarantee that every enquiry follows a fixed sequence. Interview is an interview, not a traditional assessment.
- Approved preview: white background, burnt-orange accents, right-aligned Urdu, four numbered process rows with numbers on the right and vertically centred against the complete text block; orange CTA panel. Preserve this layout.

### Section 07 — Contact (Approved: English and Urdu on 14 December 2026)

**English**
- Label: `GET IN TOUCH`
- Headline: **Every next step starts with a conversation.**
- Intro: “Whether you're looking for the right learning environment for your child or ready to develop new skills yourself, we're here to help. Get in touch with The SJ Academy and let's talk about how we can help you move forward.”
- Contact details:
  - **Call or WhatsApp:** `0312 283 3429`
  - **Opening Hours:** Monday – Friday: 3:00 PM – 9:00 PM; Saturday – Sunday: Closed
  - **Our Location:** House F 199 A, Bihar Colony, Near Yadgar Fish, Behind Bilal Autos, Jamshed Road 3, Karachi.
- Location heading: **Come and find us.**
- Location copy: “We're based in Bihar Colony, Karachi. Visit us during our opening hours or get in touch before coming by.”
- Question heading: **Have a question?**
- Question copy: “Whether it's about tuition, English language classes, MS Office or digital skills, we'd be happy to hear from you.”
- Closing: **Let's start a conversation.**
- Form heading: **Send us an enquiry.**
- Form intro: “Tell us a little about what you're looking for, and we'll get back to you.”
- Fields: Full name; Phone number; Programme of interest; Your message.
- Placeholders: Enter your name; Enter your phone number; Select a programme; How can we help?
- CTA: **Send enquiry**
- Form note: “Form shown as a content preview. Submission functionality and destination will be configured during development.”

**Urdu**
- Label: **ہم سے رابطہ کریں**
- Headline: **ہر نئے قدم کا آغاز ایک گفتگو سے ہوتا ہے۔**
- Intro: **چاہے آپ اپنے بچے کے لیے ایک اچھے تعلیمی ماحول کی تلاش میں ہوں یا خود نئے ہنر سیکھنا چاہتے ہوں، ہم آپ کی رہنمائی کے لیے موجود ہیں۔ دی ایس جے اکیڈمی سے رابطہ کریں اور آئیے بات کرتے ہیں کہ ہم آپ کو آگے بڑھنے میں کیسے مدد دے سکتے ہیں۔**
- Contact heading: **رابطے کی تفصیلات**
- Phone label: **کال یا واٹس ایپ** — `0312 283 3429`
- Hours label: **اوقاتِ کار**
  - **پیر تا جمعہ: سہ پہر 3 بجے سے رات 9 بجے تک**
  - **ہفتہ اور اتوار: بند**
- Address label: **ہمارا پتہ**
- Address: **مکان نمبر F 199 A، بہار کالونی، یادگار فش کے قریب، بلال آٹوز کے پیچھے، جمشید روڈ نمبر 3، کراچی۔**
- Location heading: **ہم تک پہنچیں**
- Location copy: **ہم کراچی کی بہار کالونی میں واقع ہیں۔ اکیڈمی کے اوقاتِ کار میں تشریف لائیں یا آنے سے پہلے ہم سے رابطہ کر لیں۔**
- Question heading: **کوئی سوال ہے؟**
- Question copy: **چاہے آپ ٹیوشن، انگریزی زبان، ایم ایس آفس یا ڈیجیٹل ہنر کے بارے میں معلومات چاہتے ہوں، ہمیں آپ سے بات کر کے خوشی ہوگی۔**
- Closing: **آئیے، بات کا آغاز کرتے ہیں۔**
- Form heading: **اپنی معلومات بھیجیں**
- Form intro: **ہمیں بتائیں کہ آپ کیا جاننا چاہتے ہیں، تاکہ ہم آپ کی بہتر رہنمائی کر سکیں۔**
- Fields and placeholders:
  - **پورا نام** — **اپنا نام لکھیں**
  - **موبائل نمبر** — **اپنا موبائل نمبر لکھیں**
  - **دلچسپی کا پروگرام** — **اپنا مطلوبہ پروگرام منتخب کریں**
  - **آپ کا پیغام** — **ہم آپ کی کیا مدد کر سکتے ہیں؟**
- CTA: **پیغام بھیجیں**
- Form note: **یہ فارم فی الحال صرف ڈیزائن اور مواد کا پیش نظارہ ہے۔ اسے عملی طور پر فعال کرنے کا طریقہ ویب سائٹ کی تیاری کے دوران طے کیا جائے گا۔**
- Final approved preview corrections: form field headings must be larger and right-aligned. Urdu contact detail icons must be on the RIGHT of their text rows; text block is to the left of each icon, with all Urdu text right-aligned. The phone, clock and map-pin icons are retained from the English layout but the row direction is mirrored for RTL.

## 7. Current page approval tracker

| Page | English | Urdu | Dedicated page content status |
|---|---|---|---|
| Home | Approved | Approved | Approved sections 01–06 |
| About | Approved | Approved | Approved |
| Academics | Approved | Approved | Approved |
| Skills & Training | Approved | Approved | Approved |
| Admissions | Approved | Approved | Approved |
| Contact | Approved | Approved | Approved |

**Content approval count:** All six page groups approved in English and Urdu (6 of 6). The dedicated About, Academics and Skills & Training pages were approved by the user on 14 December 2026 after final Urdu RTL numbered-subheading correction.

## 8. SEO decisions and implementation requirements — status corrected 14 December 2026

### 8.1 Approved SEO metadata (all 12 entries approved as written)

**English**

| Page | SEO title | Meta description |
|---|---|---|
| Home | The SJ Academy Karachi \| Tuition & Skills Training | Discover The SJ Academy in Bihar Colony, Karachi. O Level and Sindh Board tuition, English language, MS Office and digital skills learning. |
| About | About The SJ Academy \| Bihar Colony, Karachi | Learn about The SJ Academy in Bihar Colony, Karachi, and our belief in making quality education and practical learning opportunities more accessible. |
| Academics | O Level & Sindh Board Tuition \| The SJ Academy | Explore O Level and Sindh Board tuition at The SJ Academy, Bihar Colony, Karachi. Find out about our teaching approach and student support. |
| Skills & Training | English, MS Office & Digital Skills \| The SJ Academy | Develop your English, MS Office and digital skills at The SJ Academy in Karachi. Explore practical learning opportunities and get in touch. |
| Admissions | Admissions \| The SJ Academy Karachi | Thinking about joining The SJ Academy? Find out how to enquire about O Level, Sindh Board tuition and skills programmes in Karachi. |
| Contact | Contact The SJ Academy \| Bihar Colony, Karachi | Contact The SJ Academy by call or WhatsApp. Find our Bihar Colony address, opening hours and enquiry details. |

**Urdu**

| Page | SEO title | Meta description |
|---|---|---|
| Home | دی ایس جے اکیڈمی کراچی \| ٹیوشن اور ہنر کی تربیت | کراچی کی بہار کالونی میں دی ایس جے اکیڈمی۔ او لیولز، سندھ بورڈ کی ٹیوشن، انگریزی زبان، ایم ایس آفس اور ڈیجیٹل ہنر سیکھنے کے مواقع۔ |
| About | دی ایس جے اکیڈمی کے بارے میں \| کراچی | دی ایس جے اکیڈمی کے قیام کا مقصد، بانی ایم بلال کی سوچ اور معیاری تعلیم کو زیادہ سے زیادہ لوگوں کی پہنچ میں لانے کا ہمارا عزم جانیے۔ |
| Academics | او لیولز اور سندھ بورڈ کی ٹیوشن \| دی ایس جے اکیڈمی کراچی | دی ایس جے اکیڈمی بہار کالونی کراچی میں او لیولز اور سندھ بورڈ کے طلبہ کے لیے ٹیوشن، تعلیمی رہنمائی اور سیکھنے کے منظم ماحول کے بارے میں جانیے۔ |
| Skills & Training | انگریزی، ایم ایس آفس اور ڈیجیٹل ہنر \| دی ایس جے اکیڈمی | دی ایس جے اکیڈمی کراچی میں انگریزی زبان، ایم ایس آفس اور ڈیجیٹل ہنر سیکھنے کے مواقع دریافت کریں اور اپنے اگلے قدم کے لیے رابطہ کریں۔ |
| Admissions | داخلے \| دی ایس جے اکیڈمی کراچی | دی ایس جے اکیڈمی میں داخلے کے طریقۂ کار، تعلیمی پروگراموں اور ہنر سیکھنے کے مواقع کے بارے میں معلومات حاصل کریں۔ |
| Contact | رابطہ کریں \| دی ایس جے اکیڈمی بہار کالونی کراچی | دی ایس جے اکیڈمی سے کال یا واٹس ایپ پر رابطہ کریں۔ بہار کالونی کراچی میں ہمارا مکمل پتہ، اوقاتِ کار اور معلومات حاصل کرنے کا طریقہ دیکھیں۔ |

### 8.2 Approved bilingual URL architecture

- English root: `/en/`; Urdu root: `/ur/`.
- Six equivalent pages in each language: `/about/`, `/academics/`, `/skills-training/`, `/admissions/`, `/contact/`, plus each language homepage.
- Approved matching paths: `/en/about/` ↔ `/ur/about/`; `/en/academics/` ↔ `/ur/academics/`; `/en/skills-training/` ↔ `/ur/skills-training/`; same pattern for admissions and contact.
- Every page needs its own self-referencing canonical and reciprocal `hreflang` alternates for English and Urdu (and `x-default` only if the final root/language-selection behaviour warrants it).
- XML sitemap must include all 12 indexable page URLs and their language alternates. `robots.txt` should permit normal crawling and reference the sitemap.
- Root `/` should route visitors appropriately without preventing crawlers from discovering both language versions. Do not force a crawler-only or user-hostile redirect.
- Keep page titles/descriptions unique and aligned with the approved metadata above. Do not rewrite the approved entries without permission.

### 8.3 Keyword research — targets, not measured search-volume claims

No measured keyword volumes were supplied. These are approved target phrases/semantic themes, not claims of search volume or ranking demand.

- Home: The SJ Academy Karachi; tuition in Bihar Colony; education and skills training Karachi.
- About: The SJ Academy Bihar Colony; affordable education Karachi; learning academy Karachi.
- Academics: O Level and Sindh Board tuition Karachi; O Level tuition; Sindh Board tuition; school tuition Karachi.
- Skills & Training: English and computer courses Karachi; English language course; MS Office course; digital skills training.
- Admissions: Admissions at The SJ Academy Karachi; tuition admission; academy admission Karachi.
- Contact: The SJ Academy contact Karachi; academy near Bihar Colony; Jamshed Road Karachi.
- Local English phrase set: O Level tuition Karachi; Sindh Board tuition Karachi; tuition academy Karachi; tuition in Bihar Colony; tuition Jamshed Road; academy near Bihar Colony; English language course Karachi; spoken English classes Karachi; MS Office course Karachi; computer courses Karachi; computer skills training; digital skills training Karachi; IT skills courses Karachi.
- Urdu phrase set: او لیولز ٹیوشن کراچی، او لیولز کی ٹیوشن، سندھ بورڈ ٹیوشن کراچی، اسکول ٹیوشن کراچی، انگریزی زبان کا کورس، انگلش بولنے کی کلاسز، ایم ایس آفس کورس، کمپیوٹر کورس کراچی، ڈیجیٹل ہنر، آئی ٹی کورس کراچی.
- Urdu searches may use English programme names; retain familiar programme names where natural.
- Differentiate from the unrelated SJ Academy in DHA by using the real Bihar Colony/Jamshed Road location and actual programme mix. Do not imply A Levels or create doorway pages/branches.
- Martin Quarter and Clayton Quarters may be included naturally where relevant, but do not imply a branch or create neighbourhood doorway pages.

### 8.4 Technical SEO and content requirements

- Semantic HTML, one clear page-level H1, logical heading hierarchy, descriptive page titles/meta descriptions, crawlable internal links and meaningful image alt text.
- Use descriptive alt text for informative photos; empty alt for decorative imagery. Do not stuff keywords or claim stock people are SJ Academy students/staff.
- Add appropriate `EducationalOrganization` or `LocalBusiness` structured data only for facts that are verified and visible on the page. Do not invent ratings, price, opening exceptions, email, social profiles beyond supplied links, or credentials. Use exact address, phone and hours consistently.
- Add Open Graph/social sharing metadata where useful, favicons, 404 handling and sitemap. Validate structured data and canonical/hreflang consistency after implementation.
- Internal-link plan: Home → Academics, Skills & Training, Admissions; About → Academics and Skills & Training; Academics → Admissions; Skills & Training → Admissions; Admissions → Contact; every page → Contact.
- Implementation status: the website has foundational on-page technical SEO in place, including page-specific metadata, canonical/hreflang, sitemap, robots.txt and structured data. Automated QA has exercised these generated outputs. Google indexing, search impressions/clicks, ranking performance and live Search Console validation have not yet been measured.

### 8.5 Local SEO boundaries

- Google Business Profile creation/claiming/management is deferred by the user. Do not create, claim, edit or duplicate a profile.
- Use the exact authoritative address recorded in §3. Do not use superseded address wording.
- Historical note from the 14 December 2026 planning record: no public email address had been approved at that time. This was superseded on 15 December 2026 when the owner approved `thesjacademy@gmail.com`.
- Use only the supplied phone, hours, address and social links. No fabricated testimonials, reviews, student counts or service claims.

## 9. Development and acceptance gates

After planning is complete:
1. Prepare and review final handover package.
2. User explicitly authorises implementation; Claude becomes sole code owner.
3. Build six-page bilingual website with English/Urdu direction and persistent language selection.
4. Implement White/Dark themes, automatic schedule and persistent manual override.
5. Implement contact actions, map and form only with a configured destination/backend; never imply an unconfigured form submits.
6. Test English/Urdu × light/dark on desktop, tablet and mobile.
7. Test typography, RTL alignment, mixed-direction strings, navigation, menus, maps, form behaviour, accessibility, SEO, overflow and console/network errors.
8. Independently review evidence; distinguish Claude-reported tests from independent verification.
9. User performs final acceptance.

## 10. Change history — 14 December 2026

- Established this SJ Academy-specific Master Development Log because no existing SJ Academy master log could be retrieved in the accessible Project/Library search at the time of creation. This does not prove older files were deleted; the earlier handover package/folder retrieval returned no items.
- Consolidated approved homepage Sections 01–06, Admissions and Contact content from available project context.
- Recorded the user's corrected authoritative address and explicitly superseded older address wording.
- Recorded Contact Urdu layout refinements: larger right-aligned form labels; phone/clock/map-pin icons positioned on the right of the Urdu text rows.
- This document is a new v1.0 baseline, not an update to a verified pre-existing SJ Academy log.

## 11. Verification, source limitations and unresolved items

### Confirmed from current project records

- The saved Master Development Log v1.1 contains the full approved homepage Sections 01–06, Admissions page and Contact page copy in English and Urdu.
- It records approval of all six bilingual page groups, including dedicated About, Academics and Skills & Training, but does not reproduce the complete dedicated-page copy in the body of the log. The approval record is therefore not, by itself, a complete verbatim copy source for those three dedicated pages.
- All 12 SEO title/meta-description entries and bilingual URL decisions were approved later than the old v1.1/v1.2 documents. They are now recorded in this v1.2 update.
- Social links confirmed: Instagram `https://www.instagram.com/thesjacademy/`; Facebook `https://www.facebook.com/p/The-SJ-Academy-61592103922502/`.
- Final image placement recorded 14 December 2026: Home `home.jpg`; About `founder.jpeg` (this supersedes the earlier `founder.jpg` instruction and replaces the logo placeholder); Academics `academics.jpg` and `academics1.jpg`; Skills & Training `skills-training.jpg` and `skills-training1.jpg`; Admissions `admissions.jpg`; Contact has no photo and uses the embedded Google Map plus contact details.
- The exact Google Maps iframe `src` is not present in the accessible saved documents or retrievable project context used for this update. It remains **Blocked — exact source URL required**. Do not substitute a generic Maps link or invent/reconstruct an embed URL.
- The actual six stock-photo files are expected to be supplied by the user to Claude; the image filenames above are the approved website asset filenames. Preserve source/creator/licence notes. Do not represent stock people or locations as Academy students, staff or facilities.
- The four inspected logo files have unresolved transparency/contrast concerns; the dark-background variant (white lettering with burnt-orange accents) is not confirmed as produced. Do not claim transparent exports or a final dark variant are verified.
- AA Sameer Qamri is the approved primary Urdu font. Actual package/licence inspection and browser rendering remain to be verified. Gulzar is optional decorative use only; Curia is a candidate, not selected/licensed.

### Explicit limits of this audit

- The complete original first-chat transcript/archive is not available for line-by-line comparison. This update reconciles the accessible project records, saved documents and retrieved conversation context; it does **not** certify that no decision from any inaccessible earlier message has been omitted.
- Exact verbatim copy for the dedicated About, Academics and Skills & Training pages is not reproduced in v1.1 and was not recoverable from the accessible saved-file search. The pages are marked Approved, but their final approved copy must be preserved from the original approved page drafts before Claude is asked to implement those pages. Claude must not recreate or rewrite that copy from summaries.
- Exact Google Maps iframe `src` remains unavailable; this is a blocker for embedding the intended map.
- No coding, browser rendering, implementation test, deployment or independent live-site verification has started.

### Status vocabulary

Use Proposed / Approved / Implemented (reported) / Tested (reported) / Independently verified / Accepted / Closed / Deferred / Blocked / Not started. Approval is not implementation; a Claude report is not independent verification.

## 12. Approval record — 14 December 2026, 21:05 PKT

**Dedicated About page — Approved (English and Urdu)**
- English and Urdu page copy approved.
- Content covers the academy's purpose, access to quality education, founder M. Bilal's teaching background and personal motivation, and the academy's guiding principles.

**Dedicated Academics page — Approved (English and Urdu)**
- English and Urdu page copy approved.
- Covers O Levels and Sindh Board tuition, plus the established student-support approach: learning at an individual pace, grade-based grouping, homework and regular tests, and keeping parents informed.

**Dedicated Skills & Training page — Approved (English and Urdu)**
- English and Urdu page copy approved.
- Covers English Language, MS Office, and Digital & IT Skills, with adult and lifelong-learning positioning.

**Urdu layout acceptance for all three pages**
- All Urdu headings, subheadings and paragraphs are right-aligned and follow right-to-left reading order.
- Where numbered subheadings are used, the number is on the far right and the Urdu heading follows immediately to its left. Do not reverse this order.
- Approved page visual presentation: white background, near-black typography and burnt-orange accent `#B7410E`.

**Approval boundary**
- These are content and presentation approvals only. They do not authorise coding, asset modification, implementation or deployment.
- The English versions remain approved and unchanged.


## 13. Reconciliation update — 14 December 2026 (PKT; exact time not recorded)

- Version 1.2 supersedes v1.1 as the current working log while preserving the original approved bilingual copy already recorded in v1.1.
- Added the 12 approved bilingual SEO title/meta-description entries, approved bilingual URL structure, keyword target sets, local SEO boundaries, technical SEO requirements and internal-link plan.
- Added the latest social URLs and final image placements; corrected founder asset to `founder.jpeg`, superseding `founder.jpg`.
- Explicitly corrected the obsolete v1.1 status that SEO remained uncompleted: SEO planning/metadata is approved; code implementation and validation are not started.
- Identified two material source gaps rather than guessing: (1) exact verbatim copy of the dedicated About, Academics and Skills & Training pages is not reproduced in the accessible master log; (2) exact Google Maps iframe `src` could not be recovered.
- Retained unresolved logo export and Qamri font verification status.
- This is a documentation reconciliation only. It does not authorise coding, asset modification, implementation or deployment.


14. Change record — 15 December 2026 (v1.3)

Website built (reported): all six pages in English and Urdu, generated by build.py from this log and the final About/Academics/Skills copy. Headless-Chromium QA run by the build author on 15 December 2026 (see QA-REPORT.md and qa-evidence/); defects found and fixed: images stretched by fixed height attributes, Urdu programme strip blank in RTL, Urdu body text too small, missing gap under page titles. Not independently verified; no Safari/Firefox/real-device/screen-reader testing.

Founder photograph replaced: the owner's newly uploaded founder.jpeg is the authoritative image on both About pages (src/assets/img/founder.jpeg). Alt text names M. Bilal as founder.

Build made self-contained: build.py uses package-relative paths only; fonts, logos, images, CSS, JS and both content files live under src/. Generated output goes to dist/.

Logo links now have an accessible name in both themes. Header logo shows the full logo; its tagline is too small to read at header size (owner decision pending). Footer logo enlarged.

Google Maps embed: exact URL supplied by owner on 14 December 2026 is used on the Contact pages. Contact form remains preview-only (no destination configured). Domain placeholder https://YOUR-DOMAIN is intentional.

Historical open-item snapshot from 15 December 2026: header-logo decision, cross-browser/real-device/screen-reader testing, font documentation, form handling, domain and owner acceptance were still being tracked. Later entries record the approved header lockup, WhatsApp enquiry flow, successful GitHub Pages deployment and owner closeout. Cross-browser, real-device and screen-reader testing were not claimed.

15. Header logo change — 15 December 2026

Owner instruction: make the approved header-logo change. The instruction did not name the variant; it was implemented as the tagline-free header lockup offered in the earlier hand-back. Owner to confirm this is the variant approved.

Implemented (reported): the header shows the full-colour logo lockup without the "LEARNING EXCELLENCE" tagline, cropped from the same artwork (no redesign; Dark Edition keeps white lettering with orange book and accents). The full logo with tagline remains in the footer, root language page, social-sharing image and structured data. The footer logo was enlarged so its tagline is readable (measured cap height at least 7 px). Build option HEADER_LOGO=full restores the full logo in the header. The earlier open item about the unreadable header tagline is resolved by this change.

Also fixed: the larger lockup made the mobile header controls overflow at 390 px (8 px English, 73 px Urdu); the mobile header was compacted before release.

Tested (reported): automated checks by the build author, 68 passing (QA-REPORT.md), including logo transparency, white lettering on dark, accessible name of the logo link, header fit, tagline size and element-level overflow on all pages. Note: the earlier page-level overflow check could not see content clipped by the page's overflow rule; the element-level check was added and passes.

Independently verified: NO. Accepted: NO.

Historical open-item snapshot from 15 December 2026. The owner later confirmed the header lockup and approved the final release. The remaining independent cross-browser, real-device and screen-reader checks are not claimed as completed; see the final release and QA notes.



16. GitHub Pages project-site compatibility — 15 December 2026

Owner confirmed the approved header-logo interpretation: the tagline-free header lockup is the approved option, derived from the original artwork; the full logo remains in the footer and elsewhere. This confirms the variant only; it does not constitute final website acceptance.

Deployment issue found during package inspection: the generated site used root-relative asset and navigation URLs, which would resolve incorrectly under the repository path `/the-sj-academy/` on GitHub Pages.

Prepared fix: build.py now supports an optional BASE_PATH. When set to `/the-sj-academy`, generated navigation, images, fonts, scripts, CSS font URLs, language redirect, root language links and 404 links include the repository path. Canonical URLs, hreflang, structured data, sitemap and robots sitemap reference the site origin plus the repository path. With BASE_PATH empty, normal root-host/local behaviour is preserved.

Added `.github/workflows/pages.yml` to build from source on pushes to `main` and deploy `dist/` using GitHub Actions. The workflow sets BASE_PATH to `/the-sj-academy` and SITE to the GitHub Pages origin.

Verification performed in this environment: Python syntax check and clean build passed; generated GitHub Pages output passed custom checks for all 12 language pages, asset/page URL prefixes, canonical URL, sitemap and robots sitemap. The original Playwright QA suite could not be rerun here because the Chromium browser executable is not installed. No GitHub deployment or live URL has yet been tested.

Status: compatibility change prepared and locally checked; GitHub upload, Actions run, live-site testing, independent verification and owner acceptance remain outstanding.

17. Header navigation visibility defect — 15 December 2026

Owner report: navigation/menu missing on both desktop and mobile.

Root cause identified from source CSS: the sticky header used `backdrop-filter: blur(12px)`. A backdrop filter establishes a containing block for fixed-position descendants. The mobile navigation panel was positioned with `inset: 4.6rem 0 0`, so its available height was calculated against the short header rather than the viewport; the opened panel could collapse to zero height. The previous automated QA only exercised menu state changes and navigation; it did not assert that the opened panel occupied a visible viewport area. The desktop check also did not assert that all six links had visible dimensions.

Implemented on feature branch `fix/header-menu-visibility` (reported): removed the containing-block backdrop filter from the sticky header; made the mobile panel explicitly viewport-sized, layered above page content, and vertically scrollable; strengthened Playwright checks for six visible desktop links, visible tablet/mobile menu button, and a full-height opened mobile panel before checking Escape and link navigation.

Changed files: `src/css/style.css`, `qa.py`. No content, brand, approved page layout or deployment configuration changed.

Status: Implemented (reported) on feature branch; pull request #2 opened. Automated checks have not yet run for this branch; no successful new QA evidence, merge, deployment, independent live verification or owner acceptance is claimed. Deployment remains on hold pending passing checks and explicit owner approval.


## Change record — 15 December 2026

### Contact email and WhatsApp enquiry form (review pending)

- Added the public contact email **thesjacademy@gmail.com** to the English and Urdu Contact pages, with a working `mailto:` link.
- Added the same email address to the shared site footer and the organisation's structured metadata.
- Added a language-appropriate email label and envelope icon to the Contact details section.
- The free WhatsApp enquiry hand-off is being reviewed in pull request #4. It opens a prefilled message to the Academy's existing WhatsApp number; visitors must press Send themselves.
- Automated checks and manual device verification are pending. These changes are not approved for publication, merged, or deployed. Explicit owner approval remains required before merge/deployment.


## 18. Gulzar Urdu typography release — 18 December 2026

Owner reviewed the latest local preview and confirmed: “perfect. make all these changes live and update the logs.” This is approval to publish the complete PR #10 scope, including the final Admissions callout adjustment.

Approved scope implemented and merged:
- Adopted Gulzar as the Urdu site typeface, retaining the existing fallback.
- Refined Urdu typography hierarchy, sizing, weight and line spacing across the site.
- Retained the previously reviewed Urdu mobile-menu and pill spacing refinements.
- Added an Admissions-only `admissions-cta` scope. In that third-panel QA callout, the Urdu `h2` and `p.big` are reduced; the middle `p.lead` is intentionally unchanged. Homepage callouts and other pages are not targeted by this Admissions-specific rule.
- No hero imagery or unrelated page content was changed in this final adjustment.

Implementation: PR #10, “Adopt Gulzar with a clear Urdu typography hierarchy”, merged into `main` on 18 December 2026 using squash merge. Merge commit: `6de34becaa5eefcf81a199d18513a6640d84ec1ba5ff425c864586cd8bc17940`. PR: https://github.com/DarkPrince94/the-sj-academy/pull/10

Automated verification: GitHub Actions quality-check run #60 completed successfully (conclusion: success) against the PR head commit `464bf003e85b2b1a94537fb09e7714bb960097d9a57991ef8ba248345b08d2df`.

Publication status at time of this log entry: merge completed; GitHub Pages deployment workflow run #9 was in progress. Live deployment completion, post-deployment URL verification and independent cross-browser/device verification are not claimed by this entry. Owner has approved the design and publication scope; final live-site verification remains a separate status.


## 19. Homepage closing callout typography — 18 December 2026

Owner requested the same third-panel typography treatment used on Admissions for the matching closing callout on the Home page.

Implemented on feature branch `feat/homepage-callout-typography`:
- Added a dedicated `home-cta` class to the Home page closing callout only.
- Mirrored the Admissions Urdu sizing for the `h2` and `p.big`, including the mobile breakpoint.
- Kept the middle explanatory `p.lead` unchanged.
- Admissions styling remains separately scoped; no other homepage sections or pages are targeted.

Owner reviewed the local preview and approved publication on 18 December 2026. PR #11, “Match homepage closing callout typography to Admissions”, was squash-merged into `main` on 18 December 2026. Merge commit: `c98f7d607305d8d7a66ee0538f9c6d173d2683440d90d95912c59f9e4d37c068`. PR: https://github.com/DarkPrince94/the-sj-academy/pull/11

Automated verification: PR quality-check run #64 completed successfully before merge. Post-merge quality-check run #65 also completed successfully (conclusion: success), including the bilingual site build and responsive/content QA. GitHub Pages deployment workflow run #12 completed successfully (conclusion: success), including the site build, artifact upload and deployment job. Deployment record: https://github.com/DarkPrince94/the-sj-academy/actions/runs/50334674287.

Final status: implemented, locally previewed and approved by the owner, pre-merge and post-merge QA passed, merged into `main`, and deployed successfully to GitHub Pages. PR #11 is closed as merged; no open pull requests remain. No further release actions are outstanding. Independent visual inspection of the public live page is not claimed in this record.


## 20. Final release and documentation closeout — 18 December 2026

Post-merge verification was rechecked after the initial section 19 entry: GitHub Actions quality-check run #65 completed successfully, including the bilingual build and responsive/content QA. GitHub Pages deployment run #12 completed successfully, with both build and deploy jobs successful. PR #11 is merged; the repository has no open pull requests. The owner approved the local preview and confirmed project completion. Section 19 and the change report were reconciled with these final results. Project release and documentation closeout: **Closed**. No further release actions are outstanding. Independent live visual inspection is not claimed.


## 21. QA-gated deployment and development safeguards — 28 December 2026

Owner authorised the next project-improvement phase after the website review. This entry records the documentation baseline and the already completed PR #13 release; it does not authorise unrelated website redesign or content changes.

Pull request [#13](https://github.com/DarkPrince94/the-sj-academy/pull/13), “Gate deployment on QA and add AI development guidance”, was squash-merged into `main` on 28 December 2026. Merge commit: `405867a25d161ed40da530835c2cfe6fba8b0baa858b14e6c77437a2618965cd`.

Implemented in PR #13:
- Reusable full-site QA workflow for pull requests and deployment.
- Deployment workflow that waits for QA, builds the site using `BASE_PATH=/the-sj-academy`, verifies the actual Pages path and publishes the tested artifact.
- A Playwright Pages-path smoke test covering all 12 English/Urdu pages, canonical URLs, stylesheet paths and browser request failures.
- Weekly Dependabot checks for Python dependencies and GitHub Actions.
- Shared `AGENTS.md` instructions, Claude and Copilot guidance, and a pull-request checklist.
- The active `Protect main — require QA` ruleset, requiring a pull request and the `build-and-test` status check, while blocking force pushes and branch deletion.

Verification:
- Pre-merge quality-check run [#74](https://github.com/DarkPrince94/the-sj-academy/actions/runs/52165640861): **74 passed, 0 failed**.
- Post-merge deployment run [#17](https://github.com/DarkPrince94/the-sj-academy/actions/runs/52166505407): full website QA **74 passed, 0 failed**; actual Pages-path QA **86 passed, 0 failed**; publish job successful.
- The successful deployment used the merge commit above.
- These are automated headless Chromium checks. They do not claim independent Safari/Firefox, physical-device, screen-reader or real WhatsApp-delivery verification.

Scope protection: PR #13 changed development and deployment infrastructure/documentation only. Approved website copy, design, imagery, fonts, navigation, behaviour and public contact details were not changed.

Project status after this release: website is live and its publishing process is QA-gated. The next phase is measurement and maintenance: Search Console and Bing Webmaster Tools setup, a performance/accessibility baseline, and a deliberate decision on local business profile management. These are follow-up tasks, not completed work. Google Business Profile management remains deferred unless the owner explicitly changes that decision.
