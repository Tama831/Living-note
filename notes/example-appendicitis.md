---
topic: 虫垂炎 / appendicitis
slug: appendicitis
updated: 2026-11-25
lang: en
---

# 🌱 Living note: Appendicitis (live translated mirror)

> **Live translated mirror** — the author's working note is the Japanese
> [example-appendicitis.ja.md](example-appendicitis.ja.md); each weekly collection & re-weave is
> machine-translated into English here by the weaver AI. **Last check: 2026-11-25 JST.**
> **The content is an AI-woven summary of the literature — do not take it at face value.**
> Clinical decisions must follow the original papers and the judgment of treating
> clinicians. ⏳ = collected, awaiting weave / ✅ = woven into the body.
> (This note began as a frozen one-shot sample on 2026-08-07 and became a live
> translated mirror on 2026-09-07.)

## 📌 Five-line summary
<!-- LN:SUMMARY:START -->
- Appendicitis is the most common surgical acute abdomen. Lifetime risk is 6-9%, peaking at ages 10-19. Its pathophysiology can be framed as a "nutrition-microbiome-genetic axis", and uncomplicated and complicated disease, which show different cytokine profiles, may be "two different diseases" (Ryoo / Han 2026). Microbes are discussed on three layers: cultured organisms (E. coli most common in pediatric complicated disease, low certainty, Almeida-Gomes 2026), the bacterial microbiota, and viruses. **Both viral involvement and the mechanism of spontaneous resolution remain hypotheses** (Berikkhanov 2026)
- Diagnosis is converging on "**don't decide on one test, don't decide at one time point**": Alvarado must not be used alone, continuous pARC outperforms fixed-point scoring, and early equivocal cases should be **observed and re-scored** (single AAS AUROC 0.629 → ∆AAS 0.932). Moreover, **scores do not transfer across populations**: AIR, strong on specificity in children, reaches only AUC 0.752 in pregnant women (Tchouala Tchakoute / Lastunen / Tavakoli 2026)
- On imaging, in-hospital CT is strongest, MRI serves pregnant women (sensitivity 0.95 / specificity 0.97), and POCUS is for rule-in only. The high AUCs of AI/ML are **"a reflection of methodological fragility rather than clinical readiness"**, with calibration, external validation, and clinical utility going unreported (Bašković & Pogorelić 2026). The arena is shifting from an accuracy race to triage in primary care (Hogervorst 2026, NCT06762275)
- Surgery vs antibiotics for non-perforated disease is a shared decision-making matter, but **the picture changes over time**: beyond 2 years of follow-up, NOM failure is 38.9% and 36.3% go on to appendectomy, while the cost advantage of €1535 holds even long term (Kahana 2026). Viral symptoms or a positive viral test are no reason to withhold indicated antibiotics or surgery (Berikkhanov 2026). On the surgical side, laparoscopy is the gold standard (per WSES 2025, Štefanová 2026). In children too it beats open surgery on wound infection, bowel obstruction, reoperation, and length of stay, with **equivalent intra-abdominal abscess rates** (Bardisi 2026, 25 studies, mostly observational)
- Complicated disease calls for an **individualized step-up approach** (IV antibiotics + percutaneous drainage → resection). For postoperative antibiotics, **3 days oral is non-inferior to IV** (abscess 6.8% vs 4.9%, stay -41 hours, readmission +4.7%, Abdirahman Mohamud 2026). The decision axis for interval appendectomy is moving toward age-linked neoplasm risk: appendiceal neoplasms in 12.2% of IA cases, **15.2% at age ≥40 vs 2.1% below** (Wu 2026, threshold not established). The library grew from 3 to 47 papers, a pace that calls for a "living review" of the same kind as the living evidence map (Kleindienst 2026)
<!-- LN:SUMMARY:END -->

## 🧵 Cross-cutting synthesis
<!-- LN:SYNTHESIS:START -->
### Diagnosis
The conclusion of the AHRQ systematic review covering diagnostic accuracy for right lower quadrant pain (Dahabreh 2015, more than 1000 studies),
**"symptoms, physical signs, and blood tests are insufficient on their own; confirmation is by imaging"**, remains the backbone. CT has sensitivity
0.96-1.0 and specificity 0.91-1.0, and it is the strongest test in every population. In pregnant women MRI is the main alternative (Danawar 2026). This
position received **quantitative support from an updated meta-analysis of 34 studies (Habiro Alves 2026): sensitivity 0.95, specificity 0.97 (AUC 0.961)**,
and MRI is now recommended as "the standard second-line test after an inconclusive ultrasound".
The point that "US is operator-dependent" has been quantified in the POCUS era: POCUS by emergency physicians has sensitivity 0.78 and
specificity 0.89, so **a positive result can be used to rule in but a negative result cannot rule out**, and
accuracy varies with fellowship training (Kamal 2026, meta-analysis of 15 studies).

The role of clinical scores has also been sharpened, from "adjunct" to **"never to be used alone; one component of a stepwise multimodal approach"**.
A review comparing Alvarado with alternative tools in children (Tchouala Tchakoute 2026, literature from 2016-2026)
finds that Alvarado has good sensitivity but **only 57-76% specificity at a cutoff of ≥7**, so it cannot be used alone.
Among pediatric-specific scores, **PAS wins on sensitivity and AIR on specificity, and AIR is also better at distinguishing
complicated disease such as gangrene, phlegmon, and perforation**. Furthermore, **a continuous risk model (pARC) outperforms fixed-point scoring in pediatric cohorts**.
This moves the score from "adding up points" toward "estimating a probability". The review concludes that the best approach layers CRP, the neutrophil-to-lymphocyte ratio (NLR),
and selective ultrasound on top of this, and reserves CT for indeterminate cases.

However, **score performance does not transfer across populations**. The first diagnostic accuracy meta-analysis applying AIR, which had been praised for its specificity in children,
to pregnant women (Tavakoli 2026, 5 studies, bivariate random-effects model) found **pooled sensitivity
66.7% (95%CI 44.2-83.5), specificity 75.5% (40.0-93.5), AUC 0.752**. That is only moderate, with a false-positive rate as high as
24.5%. Heterogeneity was large (I² 75.6%), and one of its sources was **the choice of cutoff**: the cutoff significantly shifted
specificity but not sensitivity. Even within a single study, raising the cutoff from ≥4 to ≥9 dropped sensitivity
from 99.1% to 36.8% and raised specificity from 42.4% to 97.0%. Given the physiological changes in white cell count and CRP during pregnancy, it is natural
that scores based on inflammatory response would wobble. The authors likewise conclude that AIR is **an adjunct to clinical assessment, not a stand-alone diagnostic**,
and call for prospective multicenter studies to set pregnancy-specific cutoffs. For pregnant women, the front-end scheme of "narrow down with a score, decide with MRI"
is now backed by the numbers. That said, there are only 5 studies and the confidence intervals are wide.

The September 2026 arrival added **the dimension of "time"** to this move away from stand-alone scores. A secondary analysis of the observational arm of the DIAMOND trial,
restricted to adult early, hard-to-call (early equivocal) cases (Lastunen 2026, 83 patients), found that
**a single Adult Appendicitis Score (AAS) at presentation has an AUROC of 0.629 (95%CI 0.498-0.760), which is barely usable**.
By contrast, the **final AAS, re-scored after a short period of observation, reaches 0.936
(0.886-0.987), and the change in score during observation, ∆AAS, reaches 0.932 (0.868-0.996)** (∆CRP lies in between at
0.796). Using the thresholds given in the abstract (low ≤ -2 / intermediate -1 to 0 / high ≥ 1), **the negative predictive value in the low-probability group is 97% and
the positive predictive value in the high-probability group is 94%**. In other words, for early equivocal abdominal pain there are situations where **"measuring again and looking at the difference"**
works better than adding tests. It is also a strategy for **reducing overdiagnosis and radiation exposure** from early CT.
However, this is a secondary analysis of a single trial with n=83, the thresholds were derived from ROC curves on the same data (no external validation),
and the optimal observation time is not given. This two-step move of the score, from "adding up points" to "estimating a probability" to "**a function of time**",
is another face of the same design philosophy as "don't decide on one test", the principle of the primary care strategy described below.

New biomarkers are also arriving: IL-6, considered promising in children (Tan & Bo 2026), is now supported by prospective adult data.
In an analysis of 48 cytokines, complicated appendicitis had significantly higher IL-6, HGF, and MCP-1, and IL-6 alone predicted
complicated disease with AUC 0.785 (Han 2026). AI models follow (AUC 0.85-0.96; CT deep learning is the most accurate, but studies are mostly retrospective and
single-center, with insufficient external validation, Ismayilzada 2026). A critical methodological review that questions these "high AUCs" themselves has also appeared
(Bašković & Pogorelić 2026). It surveys clinical scores, machine learning, deep learning, and large language models for pediatric appendicitis
across **the whole care pathway, not just binary diagnosis: severity stratification, prediction of NOM response, imaging stewardship,
and the postoperative course**. Appraised against TRIPOD+AI / PROBAST+AI, **reported performance is skewed toward
discrimination, while calibration, clinical utility, external validation, fairness, and reproducibility are reported
inconsistently or not at all**. The authors state that "the recurring pattern of very high accuracy reflects **methodological fragility**
more than clinical readiness", and they supply a checklist for reading prediction studies critically.
The more scores move toward "estimating a probability", the more what matters is **whether the probabilities they output are right (calibration)**
rather than how well they rank patients (AUC), and that is exactly where the gap lies. External validation of pARC and ∆AAS needs the same yardstick.
The same caution applies to a new candidate variable, "viral prodromal symptoms". Whether cold-like preceding symptoms or
a positive viral test add independent information to the diagnosis or prognosis of appendicitis is **not established**, and the authors
keep them as candidate research variables (Berikkhanov 2026, see below).

However, this accuracy debate has consistently **assumed "patients who have already reached the hospital or ER"**. The August 2026 arrival
moves the arena to the stage before that: **the entry point of primary care**. A hybrid
type 1 (effectiveness × implementation) cluster RCT has begun in Dutch general practice, comparing usual care with a diagnostic strategy that bundles an externally validated seven-item prediction
rule, CRP POCT, and risk-based management advice (Hogervorst 2026, NCT06762275). Children aged 4-18 with acute abdominal pain
(onset within 7 days) are stratified into low, intermediate, and high risk. Low risk gets safety netting, high risk gets immediate referral, and
only intermediate risk is triaged by CRP POCT (CRP <10 mg/L: safety netting; 10-50 mg/L: re-assessment or immediate referral,
chosen by the GP's clinical judgment and the child's and parents' wishes; ≥50 mg/L: immediate referral). What is new is that the primary outcome is neither sensitivity nor specificity but
**"referral efficiency": the proportion of children without appendicitis who were spared referral over 30 days (target 88%→95% in
566 children without appendicitis)**. Rather than competing on imaging accuracy, it asks a primary-care question:
**can over-referral be reduced without raising the threshold for missed cases?** Running an implementation evaluation (reach / adoption / implementation / maintenance) in parallel
also anticipates the problem of "accuracy achieved but never reaching the front line". Results are not yet reported (protocol stage).
This structure, **placing low risk under safety netting, letting time work in our favor, and triaging on re-assessment**, is continuous with
Lastunen 2026's "observe and re-score", even though the settings differ (primary care vs ER). Both give the same answer:
**trim the excess (referrals, imaging) with time**.

Differentials and pitfalls have also accumulated: pinworm (Enterobius vermicularis) mimicking appendicitis in children
(Jaffry 2026); a misdiagnosed case of idiopathic encapsulating peritoneal sclerosis (abdominal cocoon) (Martzivanou 2026);
and **stump appendicitis can occur even after appendectomy** (Gupta 2026,
25-year review), so "appendix already out = appendicitis excluded" does not hold. In the context of viral illness, too, one must distinguish
a different condition that merely looks like appendicitis (**clinical phenocopy**) and not misread it as "the virus caused appendicitis"
(Berikkhanov 2026). There is also the reverse pitfall, **appendicitis arriving
in the guise of another disease**. In one case report, a 2-day-old neonate (36 weeks' gestation, 2500 g) presented with abdominal distension, poor feeding, and
**fresh rectal bleeding**; necrotizing enterocolitis (NEC) was suspected, and laparotomy revealed acute appendicitis
(Kılıç 2026). Neonatal appendicitis is extremely rare, with a high risk of delayed diagnosis and perforation. The authors urge that it be **included in the differential for neonates
with bloody stools accompanied by abdominal distension or signs of bowel obstruction/ileus** (a single case report, so nothing can be said about frequency).

### Treatment
**Non-perforated (uncomplicated)**: Both appendectomy and antibiotics-first are options, and the standard is
shared decision-making after checking for an appendicolith (Talan & Di Saverio 2021). This framework is unchanged, but the 2026 arrivals
deepened the debate in three directions. (1) An RCT meta-analysis of antibiotics vs surgery has appeared for **children and adolescents** too
(Allocati 2026), though it has drawn the criticism that, once prediction intervals are considered, the robustness of the conclusion is in doubt (Nasri & Dziri
2026). (2) Going a step further, **a meta-analysis of antibiotics vs observation without antibiotics, asking "are antibiotics themselves needed?"**
(Lin 2026) has appeared, followed by a comparison of optimal regimens in children (Kakar 2026). Why do some cases resolve even without antibiotics?
The biology is still unexplained, and the story that they resolve on their own because they are viral has not been
proven (Berikkhanov 2026, see below). (3) On **cost-effectiveness**, conservative
treatment comes out ahead (surgery is 16.5-83% more costly, Farhad 2026). Patient selection and algorithms are being organized in a group of narrative
reviews (Rincon Mora / Baana / Lehovsky & Hall / Hong for children, all 2026), and in children
**endoscopic retrograde appendicitis therapy (ERAT) has begun to be discussed as a third option after surgery and antibiotics** (Hong 2026).
Evidence is growing so fast that an evidence map tracking the whole field with a living systematic review
(Kleindienst 2026) has even appeared. Surgery still holds first-line status, with laparoscopy as the standard (Vidarsdottir 2025).
That "standard" has been re-checked with numbers in children too. A systematic review and meta-analysis comparing laparoscopic appendectomy (LA) and open appendectomy (OA) in patients aged 18 or under
(Bardisi 2026, PROSPERO-registered, 25 studies, 166,755 patients, of which 7 RCTs and
18 observational studies) found that LA **reduced wound infection (OR 0.68), bowel obstruction (OR 0.24), and reoperation (OR 0.53), shortened stay by
1.16 days, and shortened time to resumption of oral intake** (MD -1.14, unit not given in the abstract), while **operative time,
intra-abdominal abscess, and overall complications showed no significant difference**. Choosing laparoscopy does not change the abscess risk compared with open surgery.
Put the other way, **abscesses are not reduced by the choice of operative approach**. Since postoperative intra-abdominal abscess
remains the main complication in pediatric perforated appendicitis (Borca 2026), the countermeasures lie not in the approach but in the design of antibiotic therapy, discussed below. However, most cases
come from observational studies, which cannot escape selection bias such as more severe cases being sent to open surgery. The abstract gives no confidence intervals, no results for the stated aims of
pain, cosmesis, and cost, and no stratification by uncomplicated/complicated disease, and the search ran to November 2024. The authors themselves
call for multicenter RCTs to confirm long-term outcomes.
A review summarizing the history of treatment and current standards in line with the WSES 2025 guidelines and the ACS guidance (Štefanová & Sákra 2026)
confirms the trajectory from **conservative treatment → open appendectomy through a McBurney incision → laparoscopic
appendectomy, today's gold standard**, and then places the points of contention in the **technical details** of laparoscopy: port selection, handling of
the mesoappendix, stump closure methods, and use of retrieval bags to prevent wound and intra-abdominal infection. Considering that the era
before surgery began with conservative treatment, today's antibiotics-first debate can be read as **a conditional return to "conservative" care**,
now armed with antibiotics and imaging. That return has its brakes too: **viral symptoms or
a positive viral test are no grounds for withholding indicated antibiotics or surgery** (Berikkhanov 2026).

And **a fourth axis, time,** has been added to this debate. Most earlier RCTs reported non-inferiority at 1 year,
but **a meta-analysis restricted to studies with at least 2 years of follow-up** (Kahana 2026, 1635 studies screened, 9 studies,
3883 patients, of which 3 RCTs and 5 pediatric; median follow-up 33.6 months, maximum 312 months) returns a different picture:
**long-term NOM failure 38.9% (95%CI 31.1-46.7), 44.4% (41.4-47.4) in RCTs only, and 36.3% (28.9-43.7) going on
to appendectomy after NOM**. In other words, the "80% success at 1 year" story is **replaced, over a span of years, by "around 40% end up
having surgery after all"**. The very numbers handed to patients in SDM change. The review above
(Štefanová & Sákra 2026) also accepts primary antibiotic treatment as "a reasonable alternative in selected patients" while stating plainly that **the long-term recurrence rate is
considerably high**, so guideline-based reviews are beginning to take this figure as a premise. Meanwhile, cost
remains in NOM's favor even long term (**difference €1535, 95%CI -1892 to -1178**), extending one step past Farhad 2026's limitation of
"only up to 12 months". Appendiceal neoplasms found during NOM are about 0.3%, which connects to the neoplasm-risk axis discussed below.
However, 6 non-RCT studies are mixed in and the definition of "failure" varies between studies, so this 40% figure must be read as **a crude indicator
without information on the severity of recurrence, QOL, or satisfaction**.

**Complicated**: For perforation, phlegmon, and abscess, **an individualized step-up strategy** is recommended,
ranging from conservative treatment with IV antibiotics and percutaneous drainage to appendectomy, and further to cecal base resection or ileocecal resection
(Štefanová & Sákra 2026, per WSES 2025). In children, laparoscopy is safe even with abscess
(Wang 2026, prospective cohort; for the overall pediatric LA vs OA comparison see Bardisi 2026 above). The decision axis for
**interval appendectomy after conservative treatment is shifting from "preventing recurrence" to
"selection based on age-linked neoplasm risk plus imaging findings"** (Gosavi 2026; for children, the APSA systematic
review Sulkowski 2026). A letter to the editor has already been submitted about this APSA review
(Bašković 2026), but it has no abstract, and which points it disputes has not been checked in the full text.

That "neoplasm risk" has now, for the first time in adults, been given **age-specific numbers**. A systematic review and meta-analysis of adults who underwent interval
appendectomy (IA) after complicated appendicitis (Wu 2026, 12 studies, 1340 patients, 162 neoplasms,
random-effects model, GRADE assessment) found a pathologically confirmed appendiceal neoplasm detection rate of **12.2% pooled, nearly 1 in
8**, with mucinous neoplasms the most common histology. In the 3 studies/subsets with age-specific data, **2.1% under age 40 vs
15.2% at 40 or over** (Q = 32.53, p < 0.0001), a clear difference, giving the shift in decision axis described by Gosavi 2026 a quantitative
footing. However, the denominator is "people selected for IA whose pathology was examined", **not the true prevalence across everyone who received
conservative treatment** (as the authors themselves state). If cases with suspected neoplasm are more likely to go to IA, the figure is biased upward. The age stratification
rests on only 3 studies with inconsistent age cutoffs, and the authors themselves **refrain from blanket age-based recommendations, offering the data as material for individual patient selection**.
The order-of-magnitude difference from the roughly 0.3% of neoplasms found during NOM for uncomplicated disease (Kahana 2026) should also be read
as reflecting differences in disease type (uncomplicated vs complicated) and population (all NOM vs selected IA cases).
This neoplasm-risk axis also extends beyond the appendix to the colon: **at age 40 or over, colorectal neoplasm detection rates after
appendicitis of 0.5-34.6% and risk increases of 1.2-38.5-fold** have been reported (Spota 2026, scoping review of
17 studies), but all were retrospective, so no recommendation on standard follow-up could be made, and the review stops at proposing a framework for prospective studies.
As it happens, both place the boundary at "age 40", so **after conservative treatment of complicated appendicitis at age 40 or over**
is becoming an age band where the reasons to look for neoplasm in both the appendix itself (IA) and the colon (endoscopy) overlap.

In perioperative management, "after the cut" is being optimized: a single dose of antibiotics may be equivalent to continued postoperative dosing in non-perforated gangrenous appendicitis
(Ozen 2026, antibiotic stewardship); postoperative intra-abdominal abscess remains the main complication in pediatric perforated disease (Borca 2026),
and switching to laparoscopy does not reduce it (Bardisi 2026); and an RCT of a modified ERAS protocol shortened length of stay
(Calderón-Alvarado 2026). **Evidence-based integration of nursing care**, covering pain management, infection prevention, and discharge support (Stansell
2026), has joined this list as well. Postoperative antibiotic stewardship has gained a **"route"** axis
following the "duration" axis (Ozen 2026). A pragmatic open-label cluster-randomized crossover non-inferiority trial in 12 Danish hospitals
(Abdirahman Mohamud 2026, NCT04803422) of 1021 adults with complicated appendicitis undergoing laparoscopic appendectomy
(567 oral, 454 IV) showed that **3 days of oral antibiotics was non-inferior to IV for 30-day intra-abdominal abscess**
(ITT 6.8% vs 4.9%, absolute difference 1.9%, 90%CI -0.4 to 4.2, non-inferiority margin 5 points; per-protocol also
4.9% vs 3.0%). The oral group had **a 41.1-hour shorter stay**, while **readmission rose by 4.7%** (95%CI 0.5-8.9).
The authors endorse it as a routine option for clinically stable patients, but the abscess point estimate was consistently a little higher on the oral side,
and the trade-off of "home sooner, but slightly more people come back" is worth adding as a figure in what we tell patients.
The abstract does not reveal the drugs used or what the readmissions were for (abscess or other reasons).

Before the question of "how short" and "by which route" antibiotics should be used comes the question of "what to target". A systematic review collecting the causative organisms
of pediatric complicated appendicitis (Almeida-Gomes 2026, 12 years, 23 observational cohort studies) finds that **the most common is
Escherichia coli**, followed by Streptococcus, Bacteroides, Pseudomonas, Enterococcus, and
Klebsiella species. This re-lays, for pediatric complicated disease specifically, the premise of empirical therapy centered on Enterobacteriaceae and anaerobes,
with Pseudomonas and Enterococcus also in view. The stewardship question of whether a single dose suffices
(Ozen 2026), the trial asking whether oral treatment suffices (Abdirahman Mohamud 2026, in adults), and prevention of postoperative abscess
(Borca 2026) all rest on this microbial picture. However, the authors themselves
rate **the certainty of evidence as low**, and heterogeneity in specimen collection, microbiological methods, and outcome reporting is large,
making comparison across studies and generalization difficult. Susceptibility patterns cannot be read from the abstract either, so it is best read
not as a finding that directly changes regimen choice but as "a rough catalogue of what we are aiming at".

### Epidemiology and pathophysiology
Lifetime risk varies across sources, from 6-7% (Vidarsdottir 2025) to 7-9% (Kleindienst 2026), with a peak at
ages 10-19. Regional variation, diet, and socioeconomic status have long been suggested as factors, and a review has now appeared that takes this dietary hypothesis into mechanism,
**formulating it as a "nutrition-microbiome-genetic axis"** (Ryoo 2026), a pathophysiological model that complements rather than replaces
the luminal obstruction theory. Resonating with this outline, it has been shown that **uncomplicated and
complicated disease have clearly different cytokine profiles** (IL-6, HGF, and MCP-1 elevated in complicated disease, Han 2026,
prospective, 113 patients), immunologically reinforcing the view that "complicated disease is not simply an advanced form of uncomplicated disease but a different illness",
which is the theoretical basis for NOM working in uncomplicated disease. An attempt to check the microbiome axis at the level of "which organisms
are there" has also appeared (Almeida-Gomes 2026, E. coli predominant in pediatric complicated disease), but what was
quantitatively pooled was **limited to studies reporting patient-level prevalence by culture**. Culture shows a catalogue of "organisms that grow",
and it does not measure the same thing as the change in the community structure of the gut microbiota that Ryoo 2026 describes.
No bridge yet spans the "microbiome" of the pathophysiological model and the "causative organisms" of clinical specimens.

A framework for interpreting findings has also been proposed for **viruses**, which sit before or alongside bacteria. A structured
narrative synthesis of 82 papers (Berikkhanov 2026) takes issue with the fact that viral findings in appendicitis have been interpreted without distinguishing four things:
(1) **direct infection** of appendiceal tissue, (2) **host response** to systemic infection, (3) a different condition that looks like appendicitis (**clinical
phenocopy**), and (4) effects of the gut **virome**. Read separately,
direct viral injury has been documented **only in rare clinicopathological situations**, and tissue studies are
**rather against** the view that direct adenovirus infection is frequent. The scenario in which systemic infection causes lymphoid tissue
activation, edema, and early microvascular injury leading to appendicitis is plausible, but **it has not been shown as a causal chain
in humans**. And while clinical studies document that some uncomplicated cases resolve without antibiotics
(cf. Lin 2026), **there is no evidence that they resolved because they were viral**.
The authors keep viral prodromal symptoms as "candidate research variables whose independent diagnostic and prognostic value is not established", and call for prospective studies
linking the timeline of infection to local inflammation and outcomes. It is not a paper producing new data, and the abstract
does not show the search or quality appraisal methods. Its value lies in **an outline that separates observed findings from competing causal hypotheses**.
Combined with the discussion of causative organisms, the "microbes" of pathophysiology are discussed on three layers: **organisms that grow in culture, the community structure of the bacterial microbiota,
and viruses (and the virome)**, and none of these layers is yet linked to local inflammation over time.
"Appendicitis that resolves on its own" is taking shape as a property of the uncomplicated side, as the two-diseases hypothesis (Han 2026) suggests,
but its biology remains a blank.

In children, the relationship between nutritional status and perforation risk
has also been examined: **obesity or BMI alone does not predict perforation, whereas underweight and albumin/prealbumin indices
are consistently associated with complicated disease** (Borca 2026, 14 studies). The clinical essential is unchanged: because the disease can progress to perforation and abscess formation,
prompt diagnosis decides the prognosis. This bites hardest at both ends of the age range: **in neonates,
it is so rare that it is hard to think of, and the risk of delay and perforation is high** (Kılıç 2026). At the opposite end, middle and older age,
appendicitis can appear as **a gateway to neoplasm** (appendiceal neoplasm in IA cases 15.2% at age ≥40, Wu 2026; colorectal neoplasm, Spota 2026).
Given the primary-care baseline that "most children with acute abdominal pain have benign, self-limiting
conditions" (Hogervorst 2026 assumes referral efficiency of 88% under usual care),
the gap between the prevalence described in hospital populations and that seen in primary care itself becomes a design variable for diagnostic strategy.
The fact that findings shift with the time from onset to presentation (which is exactly why ∆AAS works, Lastunen 2026)
is also evidence that we are looking not at "a single fixed picture of appendicitis" but at **a process that moves as a function of time**.
The same logic applies to the population: the physiological state of pregnancy changes the performance of inflammation-based scores
(Tavakoli 2026), showing that **how findings are read also depends on whom the disease occurs in**.

### Open questions
- Recurrence rate, QOL, and satisfaction **beyond 5 years** in the antibiotics-first group. Beyond 2 years has been filled by Kahana 2026 (failure 38.9%, median 33.6 months), but
  the definition of "failure" varies between studies, and the severity of recurrence and the patient experience remain a black box
- A large RCT of antibiotics vs observation without antibiotics (raised by Lin 2026): re-examining what "antibiotics-first" actually consists of
- **The biology of spontaneous resolution and the place of viruses**: what is different about uncomplicated cases that resolve without antibiotics? Do viral prodromal symptoms and positive tests
  have independent diagnostic or prognostic value? Prospective studies linking the timeline of infection to local inflammation and outcomes are needed (framework proposed by Berikkhanov 2026)
- Robustness of the pediatric NOM recommendation: replication that clears the prediction-interval problem (Nasri & Dziri 2026). It also needs to be integrated with the 40% long-term failure rate (Kahana 2026, 5 of 9 studies pediatric)
- **Long-term outcomes of laparoscopic vs open surgery in children, and comparison by disease type**: most of the 166,755 patients come from observational studies, with only 7 RCTs (Bardisi 2026). The long-term picture of adhesive bowel obstruction,
  cosmesis, and cost; effects by uncomplicated/complicated disease; and, if the approach does not reduce abscesses, what does (link to antibiotic design)
- External validation of the continuous risk model pARC and transfer to other populations: whether the finding that it outperforms fixed-point scoring (Tchouala Tchakoute 2026)
  holds outside Europe and North America and in adults, and whether it can actually be used once built into the EHR (on the adult side, repeated AAS measurement is filling the same gap by another route)
- **External validation of ∆AAS (observe and re-score)**: the optimal observation time, the validity of the thresholds (Lastunen 2026 is a secondary analysis of a single trial with n=83, and
  the thresholds come from internal data), transfer to children and pregnant women, and whether the "time difference" can be built into a pARC-type continuous model
- **Pregnancy-specific AIR cutoffs**: with 5 studies and I² 75.6%, the cutoff moves specificity substantially (Tavakoli 2026). Prospective multicenter studies
  should set gestational-age-specific thresholds, and the question is how to build them into the triage step before going to MRI
- The place of ERAT (endoscopic retrograde appendicitis therapy) in children: comparative trials against surgery and antibiotics (raised by Hong 2026)
- **Age threshold for interval appendectomy**: appendiceal neoplasm in IA cases is 15.2% at age ≥40 vs 2.1% below (Wu 2026), a clear difference, but the age stratification
  rests on only 3 studies, age cutoffs are inconsistent, and the denominator is limited to selected IA cases. The true prevalence across all conservatively treated cases, and quantified stratification combined with imaging findings, are needed
- Colonoscopic follow-up after appendicitis at age 40 or over: prospective validation of indications and timing (framework proposed by Spota 2026). Can it be unified with the IA decision (Wu 2026) in the same age band?
- **Boundaries of indication for postoperative oral antibiotics**: 3 days oral is non-inferior to IV, but readmission is +4.7% (Abdirahman Mohamud 2026). What the readmissions consist of,
  extrapolation to children and severe cases such as generalized peritonitis, and the combination "oral × short course (single dose to 3 days, cf. Ozen 2026)" remain untested
- Predictors of failure other than appendicolith: preoperative discrimination of complicated disease using biomarkers such as IL-6 (+HGF/MCP-1) × imaging × AI
- Standardization of causative-organism research: multicenter studies with harmonized specimen collection and culture/sequencing methods (called for by Almeida-Gomes 2026).
  Can these be linked to susceptibility data to ground empirical regimens for pediatric complicated disease, and can the organisms in clinical specimens be connected to changes in the gut microbiota (Ryoo 2026) and the virome (Berikkhanov 2026)?
- Multicenter, prospective external validation and implementation of AI diagnostic models (EHR/PACS integration): can they report not only discrimination (AUC) but also **calibration, clinical utility by decision curves,
  fairness, and reproducibility** in line with TRIPOD+AI / PROBAST+AI (Bašković & Pogorelić 2026 offer a checklist and research agenda)?
  The yardstick for evaluating large language models used for clinical decision support is also not established
- Whether the primary-care prediction rule + CRP POCT actually reduces over-referral without increasing delayed diagnosis: awaiting the results of Hogervorst 2026 (NCT06762275). Extrapolation to free-access health systems without gatekeeping (including Japan) has not been examined
<!-- LN:SYNTHESIS:END -->

## 📚 Bibliography (library)
<!-- LN:BIB:START -->
1. **Talan DA, Di Saverio S.** Treatment of Acute Uncomplicated Appendicitis. *N Engl J Med* 2021;385(12):1116-1123. PMID [34525287](https://pubmed.ncbi.nlm.nih.gov/34525287/) / [DOI](https://doi.org/10.1056/NEJMcp2107675) — library key `Talan2021-hm`
2. **Dahabreh IJ, et al.** Diagnosis of Right Lower Quadrant Pain and Suspected Acute Appendicitis. AHRQ Comparative Effectiveness Review No.157, 2015. [Full text (NCBI Bookshelf)](https://www.ncbi.nlm.nih.gov/books/NBK355441/) — library key `Dahabreh2015-cr`
3. **Vidarsdottir GM, Vidarsdottir H, Moller PH.** Appendicitis – review. *Laeknabladid* 2025;111(9):366-373. PMID [40853752](https://pubmed.ncbi.nlm.nih.gov/40853752/) / [DOI](https://doi.org/10.17992/lbl.2025.09.853) — from the 8/7 team citation import
4. **Jaffry K, Tran A, Hyune MA et al.** Enterobius vermicularis as a Mimic of Acute Appendicitis: A Case Report and Updated Systematic Review. *Cureus* 2026. PMID [42559549](https://pubmed.ncbi.nlm.nih.gov/42559549/) / [DOI](https://doi.org/10.7759/cureus.112171)
5. **Kakar M, Kulibaba G, Merchant Z et al.** Comparison of Two Antibiotic Combinations for Conservative Treatment of Non-Complicated Appendicitis in Children. *Medicina (Kaunas)* 2026. PMID [42512941](https://pubmed.ncbi.nlm.nih.gov/42512941/) / [DOI](https://doi.org/10.3390/medicina62071399)
6. **Nasri S, Dziri C.** Comment to: Nonoperative Management of Uncomplicated Acute Appendicitis — "Importance of Prediction Interval". *World J Surg* 2026. PMID [42489860](https://pubmed.ncbi.nlm.nih.gov/42489860/) / [DOI](https://doi.org/10.1002/wjs.70510)
7. **Ryoo MC, Hwang DL, Roura E.** Nutritional and dietary drivers in the pathogenesis of acute appendicitis: the nutrition-microbiome-genetic axis. *Proc Nutr Soc* 2026. PMID [42396694](https://pubmed.ncbi.nlm.nih.gov/42396694/) / [DOI](https://doi.org/10.1017/S0029665126105047)
8. **Ozen C, Yalcinkaya A, Eberhard MC et al.** Antibiotic stewardship in non-perforated gangrenous appendicitis: single-dose versus postoperative therapy. *Langenbecks Arch Surg* 2026. PMID [42393469](https://pubmed.ncbi.nlm.nih.gov/42393469/) / [DOI](https://doi.org/10.1007/s00423-026-04129-9)
9. **Kleindienst D, Mohr J, Maurer K et al.** Evidence map of appendicitis — a living systematic review with meta-analyses. *Langenbecks Arch Surg* 2026. PMID [42384223](https://pubmed.ncbi.nlm.nih.gov/42384223/) / [DOI](https://doi.org/10.1007/s00423-026-04113-3)
10. **Allocati E, Gerardi C, Ceresoli M et al.** Nonoperative Management of Uncomplicated Acute Appendicitis in Children and Adolescents: Systematic Review and Meta-Analysis of RCTs. *World J Surg* 2026. PMID [42251641](https://pubmed.ncbi.nlm.nih.gov/42251641/) / [DOI](https://doi.org/10.1002/wjs.70439)
11. **Wang B, Liu M, Li Z et al.** Laparoscopic appendectomy for complicated appendicitis with periappendiceal abscess versus without abscess in children: a prospective cohort study. *Surg Endosc* 2026. PMID [42209857](https://pubmed.ncbi.nlm.nih.gov/42209857/) / [DOI](https://doi.org/10.1007/s00464-026-12891-6)
12. **Danawar NA, Almohamad MM, Alkhoms KA et al.** Assessment of Acute Appendicitis in Pregnant Women: A Systematic Review of Current Evidence. *Cureus* 2026. PMID [42170145](https://pubmed.ncbi.nlm.nih.gov/42170145/) / [DOI](https://doi.org/10.7759/cureus.107410)
13. **Gupta A.** Stump Appendicitis: A 25-Year Review of Pathophysiology, Diagnosis, and Management (2000-2025). *Cureus* 2026. PMID [42158785](https://pubmed.ncbi.nlm.nih.gov/42158785/) / [DOI](https://doi.org/10.7759/cureus.107297)
14. **Stetson A, Orlas C, Li R et al.** Corrigendum to "Surgery or no surgery for pediatric uncomplicated appendicitis?" *Surgery* 2026. PMID [42115105](https://pubmed.ncbi.nlm.nih.gov/42115105/) / [DOI](https://doi.org/10.1016/j.surg.2026.110226)
15. **Lin WT, Huang YN, Wang JH et al.** Effect of antibiotic therapy versus no antibiotics on nonoperative management outcomes in uncomplicated appendicitis: systematic review and meta-analysis. *Int J Colorectal Dis* 2026. PMID [42105101](https://pubmed.ncbi.nlm.nih.gov/42105101/) / [DOI](https://doi.org/10.1007/s00384-026-05147-1)
16. **Tan L, Bo C.** The value of interleukin-6 in predicting acute appendicitis in children and distinguishing complicated appendicitis: systematic review and meta-analysis. *Front Immunol* 2026. PMID [42079617](https://pubmed.ncbi.nlm.nih.gov/42079617/) / [DOI](https://doi.org/10.3389/fimmu.2026.1790229)
17. **Borca CI, Cindrea AC, Margan MM et al.** Post-Appendectomy Intra-Abdominal Abscess in Children with Perforated Appendicitis: A Narrative Review. *Medicina (Kaunas)* 2026. PMID [42075558](https://pubmed.ncbi.nlm.nih.gov/42075558/) / [DOI](https://doi.org/10.3390/medicina62040686)
18. **Rincon Mora SA.** Current Management of Uncomplicated Acute Appendicitis: A Narrative Review of Nonoperative and Surgical Strategies. *Cureus* 2026. PMID [42064497](https://pubmed.ncbi.nlm.nih.gov/42064497/) / [DOI](https://doi.org/10.7759/cureus.106086)
19. **Lehovsky K, Hall NJ.** Is Appendicectomy Outdated in the Management of Paediatric Appendicitis? *Br J Hosp Med (Lond)* 2026. PMID [42053000](https://pubmed.ncbi.nlm.nih.gov/42053000/) / [DOI](https://doi.org/10.31083/BJHM53108)
20. **Gosavi R, McMurrick P, Teoh W et al.** Interval Appendicectomy after Conservative Management of Complicated Appendicitis: Balancing Recurrence, Neoplasm Risk, and Surveillance Strategies. *Dig Surg* 2026. PMID [42048268](https://pubmed.ncbi.nlm.nih.gov/42048268/) / [DOI](https://doi.org/10.1159/000552093)
21. **Sulkowski JP, Huerta CT, Tashiro J et al.** Interval appendectomy practices for complicated appendicitis in children: systematic review (APSA Outcomes and Evidence-Based Practice Committee). *Pediatr Surg Int* 2026. PMID [42043565](https://pubmed.ncbi.nlm.nih.gov/42043565/) / [DOI](https://doi.org/10.1007/s00383-026-06445-z)
22. **Baana M, Singh M, Banfa M et al.** Non-operative Management of Uncomplicated Appendicitis: A Review of Indications, Safety, and Clinical Algorithms. *Cureus* 2026. PMID [41994787](https://pubmed.ncbi.nlm.nih.gov/41994787/) / [DOI](https://doi.org/10.7759/cureus.105154)
23. **Calderón-Alvarado AB, Ambriz-González G, Fuentes-Orozco C et al.** Modified ERAS protocol for pediatric complicated appendicitis: a randomized clinical trial. *Pediatr Surg Int* 2026. PMID [41984227](https://pubmed.ncbi.nlm.nih.gov/41984227/) / [DOI](https://doi.org/10.1007/s00383-026-06422-6)
24. **Borca CI, Ivan CS, Fira-Mladinescu C et al.** Nutritional Status as a Risk Factor for Appendiceal Perforation in Pediatric Acute Appendicitis: Systematic Review. *Children (Basel)* 2026. PMID [41897039](https://pubmed.ncbi.nlm.nih.gov/41897039/) / [DOI](https://doi.org/10.3390/children13030326)
25. **Martzivanou EC, Atmatzidis S, Voloudakis N et al.** Idiopathic Encapsulating Peritoneal Sclerosis Mimicking Acute Appendicitis: A Case Report and Systematic Literature Review. *Am J Case Rep* 2026. PMID [41894320](https://pubmed.ncbi.nlm.nih.gov/41894320/) / [DOI](https://doi.org/10.12659/AJCR.951103)
26. **Farhad I, Khan MA, Kler A et al.** The Cost-Effectiveness of Conservatively Managed Acute Appendicitis Versus Appendicectomy: A Systematic Review. *Surg Laparosc Endosc Percutan Tech* 2026. PMID [41880556](https://pubmed.ncbi.nlm.nih.gov/41880556/) / [DOI](https://doi.org/10.1097/SLE.0000000000001454)
27. **Ismayilzada K.** Artificial intelligence for acute appendicitis diagnosis: A systematic review of current evidence, challenges, and future directions. *Medicine (Baltimore)* 2026. PMID [41861187](https://pubmed.ncbi.nlm.nih.gov/41861187/) / [DOI](https://doi.org/10.1097/MD.0000000000048094)
28. **Kamal MM, Al Reshidi BM, Bedier HM et al.** Diagnostic Accuracy of Point-of-Care Ultrasound (POCUS) for Suspected Acute Appendicitis in Pediatric and Adult Emergency Departments: A Systematic Review and Meta-Analysis. *Cureus* 2026. PMID [41841098](https://pubmed.ncbi.nlm.nih.gov/41841098/) / [DOI](https://doi.org/10.7759/cureus.103503)
29. **Habiro Alves L, Machado GF, Martin GCC et al.** Accuracy of magnetic resonance imaging for acute appendicitis in pregnant women: an updated diagnostic systematic review and meta-analysis. *Abdom Radiol (NY)* 2026. PMID [41801387](https://pubmed.ncbi.nlm.nih.gov/41801387/) / [DOI](https://doi.org/10.1007/s00261-026-05416-1)
30. **Hong B, Zhao K, Zhu G.** Operative and non-operative management of acute appendicitis in children: a narrative review. *Pediatr Surg Int* 2026. PMID [41746383](https://pubmed.ncbi.nlm.nih.gov/41746383/) / [DOI](https://doi.org/10.1007/s00383-026-06358-x)
31. **Stansell P, Francis-Johnson P.** Appendicitis: Integrating evidence-based nursing care into clinical practice. *Nursing* 2026;56(3):29-36. PMID [41725098](https://pubmed.ncbi.nlm.nih.gov/41725098/) / [DOI](https://doi.org/10.1097/NSG.0000000000000356)
32. **Han T, Borman T, Vanhatalo S et al.** Uncomplicated and Complicated Acute Appendicitis Induce Different Cytokine Patterns. *APMIS* 2026;134(2):e70168. PMID [41711118](https://pubmed.ncbi.nlm.nih.gov/41711118/) / [DOI](https://doi.org/10.1111/apm.70168)
33. **Spota A, Englesakis M, Chadi S et al.** Acute Appendicitis as a Harbinger of Colorectal Neoplasms in Patients Aged 40 or Older: A Scoping Review. *Surg Laparosc Endosc Percutan Tech* 2026. PMID [41707661](https://pubmed.ncbi.nlm.nih.gov/41707661/) / [DOI](https://doi.org/10.1097/SLE.0000000000001451)
34. **Hogervorst EM, Venekamp RP, Knol-de Vries GE et al.** Impact of a diagnostic strategy for appendicitis in children with acute abdominal pain in primary care: study protocol for a hybrid type 1 cluster randomised controlled trial. *Diagn Progn Res* 2026;10(1). PMID [42596001](https://pubmed.ncbi.nlm.nih.gov/42596001/) / [DOI](https://doi.org/10.1186/s41512-026-00234-x) — ClinicalTrials.gov [NCT06762275](https://clinicaltrials.gov/study/NCT06762275)
35. **Tchouala Tchakoute P, Iuhas A, Nechita VI et al.** Comparison of the Alvarado Score with Alternative Diagnostic Tools in Pediatric Acute Appendicitis: A Literature Review. *Pediatr Rep* 2026;18(4):115. PMID [42646659](https://pubmed.ncbi.nlm.nih.gov/42646659/) / [DOI](https://doi.org/10.3390/pediatric18040115) — [PMC13516179](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13516179/) (free full text)
36. **Kahana N, Boaz E, Emile SH et al.** Long-term outcomes of non-operative compared to operative management of acute uncomplicated appendicitis — a systematic review and meta-analysis. *Am J Surg* 2026;261:117203. PMID [42636733](https://pubmed.ncbi.nlm.nih.gov/42636733/) / [DOI](https://doi.org/10.1016/j.amjsurg.2026.117203)
37. **Lastunen KS, Leppäniemi AK, Mentula PJ.** Repeated scoring with the adult appendicitis score improves the sensitivity and the specificity of appendicitis diagnosis in patients with early equivocal signs of appendicitis: a secondary analysis. *Eur J Trauma Emerg Surg* 2026;52(1). PMID [42690425](https://pubmed.ncbi.nlm.nih.gov/42690425/) / [DOI](https://doi.org/10.1007/s00068-026-03326-x) — [PMC13541895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13541895/) (free full text); secondary analysis of the observational arm of the DIAMOND trial [NCT02742402](https://clinicaltrials.gov/study/NCT02742402)
38. **Almeida-Gomes RF, Massini RB, Bronzato JD, Gomes BPFA, Garcia IGO.** Microbial profiles in pediatric complicated appendicitis: a systematic review and meta-analysis. *Eur J Clin Microbiol Infect Dis* 2026 (published online 2026-10-08). PMID [42848117](https://pubmed.ncbi.nlm.nih.gov/42848117/) / [DOI](https://doi.org/10.1007/s10096-026-05662-7)
39. **Tavakoli Y, Ghanami B, Alimohammadi A, Motaharnia A.** Diagnostic accuracy of the appendicitis inflammatory response (AIR) score for acute appendicitis during pregnancy: A systematic review and diagnostic meta-analysis. *Surg Pract Sci* 2026;27:100367. PMID [42892885](https://pubmed.ncbi.nlm.nih.gov/42892885/) / [DOI](https://doi.org/10.1016/j.sipas.2026.100367) — [PMC13675802](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675802/) (free full text)
40. **Štefanová H, Sákra L.** Acute appendicitis - history and current management standards. *Rozhl Chir* 2026;105(9):386-390. PMID [42885638](https://pubmed.ncbi.nlm.nih.gov/42885638/) / [DOI](https://doi.org/10.48095/ccrvch2026386)
41. **Bašković M, Pogorelić Z.** A Critical Methodological Review of Clinical Scores, Machine Learning, and Large Language Models for the Diagnosis and Management of Pediatric Appendicitis. *Healthcare (Basel)* 2026;14(19). PMID [42881708](https://pubmed.ncbi.nlm.nih.gov/42881708/) / [DOI](https://doi.org/10.3390/healthcare14193269)
42. **Kılıç S, Bozdağ Ş, Aşıcıoğlu MC, Güvenç BH.** Neonatal appendicitis with rectal bleeding: an unusual presentation. *Ir J Med Sci* 2026 (published online 2026-10-12). PMID [42862451](https://pubmed.ncbi.nlm.nih.gov/42862451/) / [DOI](https://doi.org/10.1007/s11845-026-04678-4)
43. **Bašković M, Dujić B, Vuković S.** Letter to the Editor in reference to 'Interval appendectomy practices for complicated appendicitis in children: a systematic review from the APSA Outcomes and Evidence-Based Practice Committee'. *Pediatr Surg Int* 2026;42(1). PMID [42862381](https://pubmed.ncbi.nlm.nih.gov/42862381/) / [DOI](https://doi.org/10.1007/s00383-026-06679-x) — letter on No.21; no abstract (points of contention not checked in the full text)
44. **Berikkhanov Z, Resnina K, Akulov Z et al.** Viral Signals in Acute Appendicitis: Direct Tissue Infection, Systemic Triggers, and the Unresolved Biology of Spontaneous Resolution. *Diseases* 2026;14(10). PMID [42929988](https://pubmed.ncbi.nlm.nih.gov/42929988/) / [DOI](https://doi.org/10.3390/diseases14100361) — [PMC13703122](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13703122/); structured narrative synthesis of 82 papers
45. **Abdirahman Mohamud A, Kleif J, Al-Rahimi HI et al.** Oral versus intravenous postoperative antibiotics after laparoscopic appendectomy following complicated appendicitis: an open-label cluster-randomized cluster-crossover multiperiod non-inferiority study. *Br J Surg* 2026;113(11). PMID [43021726](https://pubmed.ncbi.nlm.nih.gov/43021726/) / [DOI](https://doi.org/10.1093/bjs/znag141) — ClinicalTrials.gov [NCT04803422](https://clinicaltrials.gov/study/NCT04803422); pragmatic non-inferiority trial in 12 Danish hospitals
46. **Wu ZJ, Wu MB, Ye YQ, Wang B.** Appendiceal neoplasm detection after interval appendectomy for complicated appendicitis in adults: a systematic review and age-stratified meta-analysis. *Int J Colorectal Dis* 2026;41(1). PMID [43020910](https://pubmed.ncbi.nlm.nih.gov/43020910/) / [DOI](https://doi.org/10.1007/s00384-026-05218-3)
47. **Bardisi ES, Bin Saddiq BW, Morad AS et al.** Laparoscopic versus open appendectomy for appendicitis in children: a systematic review and meta-analysis. *BMC Surg* 2026;26(1):793. PMID [43064974](https://pubmed.ncbi.nlm.nih.gov/43064974/) / [DOI](https://doi.org/10.1186/s12893-026-04155-w) — [PMC13786915](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13786915/); PROSPERO CRD42025620445; 25 studies (7 RCTs, 18 observational)

> ※ No.4-28 were woven in from the first batch of 2026-08-07, No.29-33 from the second batch the same day, No.34 from the 2026-08-14 batch, No.35-36 from the 2026-08-29 batch,
> No.37 from the 2026-09-13 batch, No.38 from the 2026-10-11 batch, No.39-43 from the 2026-10-19 batch, No.44 from the 2026-11-03 batch, No.45-46 from the 2026-11-18 batch, and No.47 from the 2026-11-25 batch. All bibliographic details have been checked against PubMed metadata (get_article_metadata / efetch).
> In the collection log, DOIs belonging to other papers had crept into 9 entries in the first batch (corresponding to No.5, 10, 11, 15, 16, 17, 21, 23, 24) and 2 in the second batch (corresponding to No.29, 30),
> so this list uses the PubMed-verified values instead. For the 2026-08-14 batch (No.34), the 2026-08-29 batch
> (No.35-36), the 2026-09-13 batch (No.37), the 2026-10-11 batch (No.38), the 2026-10-19 batch (No.39-43), the 2026-11-03 batch (No.44), the 2026-11-18 batch (No.45-46), and the 2026-11-25 batch (No.47), both PMIDs and DOIs in the collection log
> matched the PubMed-verified values: **no contamination for 8 consecutive batches**. Contamination was limited to the first and second batches (2026-08-07), and we judged it to have resolved on its own through changes in the collection logic or the source,
> so DOI extraction in `living_notes_update.py` has been **downgraded to "no repair needed, monitor only"**
> (PubMed verification at weaving time continues, and repair resumes if the problem recurs).

<!-- LN:BIB:END -->

## 🆕 Arrivals log
<!-- LN:LOG:START -->

### ✅ Collected 2026-11-25 (1 item, woven in)

- **Laparoscopic versus open appendectomy for appendicitis in children: a systematic review and meta-analysis.** — Bardisi ES, Bin Saddiq BW, Morad AS et al. *BMC Surg* (2026). PMID [43064974](https://pubmed.ncbi.nlm.nih.gov/43064974/) / [DOI](https://doi.org/10.1186/s12893-026-04155-w)
  - Abstract: Acute appendicitis is among the most common pediatric surgical emergencies worldwide. Laparoscopic appendectomy (LA) has gained wide acceptance in recent years ; however, its superiority over the traditional open appendectomy (OA) is still a topic of debate, particularly regarding postoperative outc…

### ✅ Collected 2026-11-18 (2 items, woven in)

- **Oral versus intravenous postoperative antibiotics after laparoscopic appendectomy following complicated appendicitis: an open-label cluster-randomized cluster-crossover multiperiod non-inferiority study.** — Abdirahman Mohamud A, Kleif J, Al-Rahimi HI et al. *Br J Surg* (2026). PMID [43021726](https://pubmed.ncbi.nlm.nih.gov/43021726/) / [DOI](https://doi.org/10.1093/bjs/znag141)
  - Abstract: The optimal administration route and duration of postoperative antibiotics for complicated appendicitis after source control remain debated. The aim of this non-inferiority cluster-randomized trial was to compare oral versus intravenous antibiotics following laparoscopic appendectomy. In this pragma…
- **Appendiceal neoplasm detection after interval appendectomy for complicated appendicitis in adults: a systematic review and age-stratified meta-analysis.** — Wu ZJ, Wu MB, Ye YQ et al. *Int J Colorectal Dis* (2026). PMID [43020910](https://pubmed.ncbi.nlm.nih.gov/43020910/) / [DOI](https://doi.org/10.1007/s00384-026-05218-3)
  - Abstract: Non-operative management is often used for complicated appendicitis, but the role of routine interval appendectomy (IA) remains debated. This systematic review and meta-analysis estimated the IA-based detection rate of appendiceal neoplasm in adults with complicated appendicitis and assessed age-str…

### ✅ Collected 2026-11-03 (1 item, woven in)

- **Viral Signals in Acute Appendicitis: Direct Tissue Infection, Systemic Triggers, and the Unresolved Biology of Spontaneous Resolution.** — Berikkhanov Z, Resnina K, Akulov Z et al. *Diseases* (2026). PMID [42929988](https://pubmed.ncbi.nlm.nih.gov/42929988/) / [DOI](https://doi.org/10.3390/diseases14100361)
  - Abstract: Acute appendicitis is readily recognised, but its initiating mechanisms remain uncertain. Viral findings are often interpreted without separating direct appendiceal infection, systemic host responses, clinical phenocopies, and virome effects. We examined the evidence for these scenarios and their po…

### ✅ Collected 2026-10-19 (5 items, woven in)

- **Diagnostic accuracy of the appendicitis inflammatory response (AIR) score for acute appendicitis during pregnancy: A systematic review and diagnostic meta-analysis.** — Tavakoli Y, Ghanami B, Alimohammadi A et al. *Surg Pract Sci* (2026). PMID [42892885](https://pubmed.ncbi.nlm.nih.gov/42892885/) / [DOI](https://doi.org/10.1016/j.sipas.2026.100367)
  - Abstract: This diagnostic test accuracy meta-analysis evaluated the accuracy of the Appendicitis Inflammatory Response (AIR) score for acute appendicitis (AA) in pregnant women. Following PRISMA guidance, PubMed, Embase, Scopus, and Web of Science were searched from inception through March 2026 for studies pr…
- **Acute appendicitis - history and current management standards.** — Štefanová H, Sákra L *Rozhl Chir* (2026). PMID [42885638](https://pubmed.ncbi.nlm.nih.gov/42885638/) / [DOI](https://doi.org/10.48095/ccrvch2026386)
  - Abstract: Acute appendicitis is still the most common cause of acute abdomen requiring emergency surgical intervention. This review aims to summarize the historical evolution of therapeutic strategies and present current standard management methods for acute appendicitis based on the latest international evid…
- **A Critical Methodological Review of Clinical Scores, Machine Learning, and Large Language Models for the Diagnosis and Management of Pediatric Appendicitis.** — Bašković M, Pogorelić Z *Healthcare (Basel)* (2026). PMID [42881708](https://pubmed.ncbi.nlm.nih.gov/42881708/) / [DOI](https://doi.org/10.3390/healthcare14193269)
  - Abstract: Background/Objectives: Acute appendicitis is the most common surgical emergency of childhood, yet its diagnosis remains difficult because presentations are atypical, inflammatory markers are nonspecific, and the consequences of error run in both directions, from negative appendectomy to missed perfo…
- **Neonatal appendicitis with rectal bleeding: an unusual presentation.** — Kılıç S, Bozdağ Ş, Aşıcıoğlu MC et al. *Ir J Med Sci* (2026). PMID [42862451](https://pubmed.ncbi.nlm.nih.gov/42862451/) / [DOI](https://doi.org/10.1007/s11845-026-04678-4)
  - Abstract: Neonatal appendicitis is an exceptionally rare condition with a high risk of delayed diagnosis and perforation. Its nonspecific clinical presentation may mimic other causes of acute abdomen and gastrointestinal bleeding in newborns, particularly necrotizing enterocolitis. A 36-week, 2500-g male neon…
- **Letter to the Editor in reference to the article entitled 'Interval appendectomy practices for complicated appendicitis in children: a systematic review from the APSA Outcomes and Evidence-Based Practice Committee'.** — Bašković M, Dujić B, Vuković S *Pediatr Surg Int* (2026). PMID [42862381](https://pubmed.ncbi.nlm.nih.gov/42862381/) / [DOI](https://doi.org/10.1007/s00383-026-06679-x)

### ✅ Collected 2026-10-11 (1 item, woven in)

- **Microbial profiles in pediatric complicated appendicitis: a systematic review and meta-analysis.** — Almeida-Gomes RF, Massini RB, Bronzato JD et al. *Eur J Clin Microbiol Infect Dis* (2026). PMID [42848117](https://pubmed.ncbi.nlm.nih.gov/42848117/) / [DOI](https://doi.org/10.1007/s10096-026-05662-7)
  - Abstract: Appendicitis, characterized by inflammation of the vermiform appendix, remains the leading cause of acute abdomen worldwide. Emerging evidence suggests that alterations in the intestinal microbiota may play a role in its pathogenesis. This study aimed to analyze the prevalence and microbiological pr…

### ✅ Collected 2026-09-13 (1 item, woven in)

- **Repeated scoring with the adult appendicitis score improves the sensitivity and the specificity of appendicitis diagnosis in patients with early equivocal signs of appendicitis: a secondary analysis.** — Lastunen KS, Leppäniemi AK, Mentula PJ *Eur J Trauma Emerg Surg* (2026). PMID [42690425](https://pubmed.ncbi.nlm.nih.gov/42690425/) / [DOI](https://doi.org/10.1007/s00068-026-03326-x)
  - Abstract: The utilization of computed tomography in the early stage of acute appendicitis may result in overdiagnosis and unnecessarily expose patients to ionising radiation. The Adult Appendicitis Score (AAS) can be used to select patients for imaging. Observation and re-scoring in the DIAMOND trial reduced …

### ✅ Collected 2026-08-29 (2 items, woven in)

- **Comparison of the Alvarado Score with Alternative Diagnostic Tools in Pediatric Acute Appendicitis: A Literature Review.** — Tchouala Tchakoute P, Iuhas A, Nechita VI et al. *Pediatr Rep* (2026). PMID [42646659](https://pubmed.ncbi.nlm.nih.gov/42646659/) / [DOI](https://doi.org/10.3390/pediatric18040115)
  - Abstract: Acute appendicitis is a leading pediatric surgical emergency. Timely diagnosis remains challenging, particularly in young children with atypical presentations. Clinical evaluation alone yields variable diagnostic performance, prompting the use of risk stratification tools. To evaluate and compare th…
- **Long-term outcomes of non-operative compared to operative management of acute uncomplicated appendicitis - a systematic review and meta-analysis.** — Kahana N, Boaz E, Emile SH et al. *Am J Surg* (2026). PMID [42636733](https://pubmed.ncbi.nlm.nih.gov/42636733/) / [DOI](https://doi.org/10.1016/j.amjsurg.2026.117203)
  - Abstract: We evaluated long-term outcomes of non-operative management (NOM) versus surgical management of acute uncomplicated appendicitis. Systematic review of studies comparing NOM versus surgery with ≥2 years follow-up. Primary outcome was long-term failure rate. 9/1635 studies were included (3 RCTs; 6 non…

### ✅ Collected 2026-08-14 (1 item, woven in)

- **Impact of a diagnostic strategy for appendicitis in children with acute abdominal pain in primary care: study protocol for a hybrid type 1 cluster randomised controlled trial.** — Hogervorst EM, Venekamp RP, Knol-de Vries GE et al. *Diagn Progn Res* (2026). PMID [42596001](https://pubmed.ncbi.nlm.nih.gov/42596001/) / [DOI](https://doi.org/10.1186/s41512-026-00234-x)
  - Abstract: Children with acute abdominal pain pose a diagnostic challenge for general practitioners (GPs), as it can be difficult to distinguish appendicitis from self-limiting conditions due to overlapping symptoms. To support GPs, a diagnostic strategy for appendicitis was developed that integrates an extern…

<!-- LN:LOG:END -->
