---
topic: 虫垂炎 / appendicitis
slug: appendicitis
updated: 2026-12-02
lang: en
---

# 🌱 Living note: Appendicitis (live translated mirror)

> **Live translated mirror** — the author's working note is the Japanese
> [example-appendicitis.ja.md](example-appendicitis.ja.md); each weekly collection & re-weave is
> machine-translated into English here by the weaver AI. **Last check: 2026-12-02 JST.**
> **The content is an AI-woven summary of the literature — do not take it at face value.**
> Clinical decisions must follow the original papers and the judgment of treating
> clinicians. ⏳ = collected, awaiting weave / ✅ = woven into the body.
> (This note began as a frozen one-shot sample on 2026-08-07 and became a live
> translated mirror on 2026-09-07.)

## 📌 Five-line summary
<!-- LN:SUMMARY:START -->
- Appendicitis is the most common cause of surgical acute abdomen. Lifetime risk is 6-9%, peaking at 10-19 years. Its pathogenesis can be framed as a "nutrition-microbiome-genetic axis," and uncomplicated and complicated disease, which have distinct cytokine profiles, may be "two different diseases" (Ryoo / Han 2026). Microbes are discussed in three layers: cultured organisms (E. coli is most common in pediatric complicated disease; low certainty, Almeida-Gomes 2026), the bacterial microbiota, and viruses. However, **both viral involvement and the mechanism of spontaneous resolution remain hypotheses** (Berikkhanov 2026)
- Diagnosis is converging on "**don't decide with a single test, and don't decide at a single time point**." Alvarado must not be used alone, the continuous pARC outperforms fixed-point scores, and early equivocal cases should be **observed and re-scored** (single AAS AUROC 0.629 → ∆AAS 0.932). **Scores do not carry over from one population to another** (AIR in pregnancy AUC 0.752, Tavakoli 2026). A pitfall in the opposite direction: **if fever and abdominal pain persist after the appendix is removed, reopen the diagnosis** (Behçet's disease, Shi 2026)
- For imaging, in-hospital CT is strongest. In pregnancy, **ultrasound comes first and MRI next** (MRI sensitivity 0.95/specificity 0.97; no reported misses after a negative MRI, Habiro Alves / Khalaji 2026). POCUS is for rule-in only. The high AUCs of AI/ML are **"a sign of methodological fragility rather than clinical readiness"**, since calibration, external validation and clinical utility go unreported (Bašković & Pogorelić 2026). The focus is shifting from an accuracy race to triage in primary care (Hogervorst 2026, NCT06762275)
- Surgery vs antibiotics for non-perforated disease calls for shared decision-making, but **the picture changes over time**. Beyond 2 years, NOM failure is 38.9%, while the cost advantage holds in the long term (Kahana 2026). Across 8 pediatric RCTs, surgery was avoided at 1 year in 62.5-70.0%, and **definitive cure lies with surgery** (Hamodat 2026). ERAT has >95% technical success but frequent recurrence and **remains investigational** (Rehné Jensen 2026). In children too, laparoscopy beats open surgery on wound infection, bowel obstruction, reoperation and length of stay, **with equivalent rates of intra-abdominal abscess** (Bardisi 2026, mostly observational studies)
- Perioperatively, the approach is "buy time with antibiotics and operate within 24 hours," and **postoperative antibiotics for uncomplicated disease are becoming unnecessary** (Feltracco 2026). Complicated disease calls for an **individualized step-up**, and postoperatively **3 days of oral antibiotics is non-inferior to IV** (abscess 6.8% vs 4.9%, LOS -41 h, readmission +4.7%, Abdirahman Mohamud 2026). The decision on interval appendectomy is shifting toward age-linked neoplasm risk (**≥40 years 15.2% vs <40 years 2.1%**, Wu 2026). Library: 3 → 52 papers
<!-- LN:SUMMARY:END -->

## 🧵 Cross-cutting synthesis
<!-- LN:SYNTHESIS:START -->
### Diagnosis
The AHRQ systematic review covering diagnostic accuracy for right lower quadrant pain (Dahabreh 2015, >1000 studies) concluded that
**"symptoms, physical signs and blood tests are inadequate on their own; confirmation comes from imaging."** This is still the backbone. CT has sensitivity
0.96-1.0 and specificity 0.91-1.0 and is the strongest test in every population studied. In pregnancy, MRI is the main alternative (Danawar 2026).
An updated meta-analysis of 34 studies (Habiro Alves 2026) gave this role **quantitative support: sensitivity 0.95 and specificity 0.97 (AUC 0.961)**,
and MRI is now recommended as "the standard second-line test after an inconclusive ultrasound."
A systematic review that re-read only studies from 2020-2025 (Khalaji 2026, 12 studies, 1610 pregnant women, QUADAS-2 appraisal)
gives the same picture. Sensitivity was mostly 80-100% and specificity mostly above 90%, and **no study reported a negative MRI that was later
found to be a miss**. The authors support an **"ultrasound first, MRI next"** pathway (MRI when ultrasound is non-diagnostic or
conflicts with clinical suspicion), and state plainly that **there is no basis for using MRI as the first-line test**.
However, they did not pool the data quantitatively. Heterogeneity in imaging protocols and diagnostic criteria remains, and
there is no analysis by gestational age.
The claim that "US is operator-dependent" has been quantified in the POCUS era. POCUS by emergency physicians has sensitivity 0.78 and
specificity 0.89: **a positive result can be used for rule-in, but a negative result cannot exclude appendicitis**. Accuracy also varies with
fellowship training (Kamal 2026, meta-analysis of 15 studies).

The role of clinical scores has also been clarified. They have moved from "adjunct" to **"never used alone; one component of a stepwise multimodal approach."**
A review comparing Alvarado with alternative tools in children (Tchouala Tchakoute 2026, literature from 2016-2026)
found that Alvarado has good sensitivity but **specificity of only 57-76% at a cutoff ≥7**, so it cannot be used alone.
Among pediatric-specific scores, **PAS is better on sensitivity and AIR on specificity, and AIR is also better at distinguishing
complicated disease such as gangrene, phlegmon and perforation**. In addition, **continuous risk models (pARC) outperform fixed-point
scores in pediatric cohorts**. Scores are moving from "adding up points" to "estimating probability." The review concludes that the best approach
layers CRP, the neutrophil-to-lymphocyte ratio (NLR) and selective ultrasound on top of the score, and reserves CT for indeterminate cases.

However, **score performance does not carry over from one population to another**. The first diagnostic accuracy meta-analysis of AIR in pregnant women
(Tavakoli 2026, 5 studies, bivariate random-effects model) tested a score praised for its specificity in children. It found **pooled sensitivity
66.7% (95% CI 44.2-83.5), specificity 75.5% (40.0-93.5) and AUC 0.752**, only moderate, with a false-positive rate of
24.5%. Heterogeneity was large (I² 75.6%), and one source of it is **the choice of cutoff**. The cutoff significantly changes
specificity but not sensitivity. Even within one study, raising the cutoff from ≥4 to ≥9 lowered sensitivity
from 99.1% to 36.8% and raised specificity from 42.4% to 97.0%. White cell count and CRP change physiologically in pregnancy,
so it is not surprising that inflammation-based scores become less reliable. The authors conclude the score is **an adjunct to clinical assessment, not a standalone diagnostic test**,
and call for prospective multicenter studies to set pregnancy-specific cutoffs. For pregnancy, the first half of the pathway,
"narrow down with a score, decide with MRI," now has numerical support (Khalaji 2026 reconfirmed the second half, "US first, MRI next").
Still, there are only 5 studies and the confidence intervals are wide.

The 2026-09 arrival added **time** as a new dimension to this move away from relying on scores alone. Lastunen 2026 is a secondary analysis
of the DIAMOND trial observation arm, limited to early, difficult-to-judge (early equivocal) adult cases (83 patients).
**A single Adult Appendicitis Score (AAS) at presentation had an AUROC of 0.629 (95% CI 0.498-0.760), which is of little practical use.**
In contrast, **the final AAS re-scored after a short observation period rose to 0.936
(0.886-0.987), and the change in score during observation, ∆AAS, to 0.932 (0.868-0.996)** (∆CRP was
intermediate at 0.796). Using the thresholds given in the abstract (low ≤ -2 / intermediate -1 to 0 / high ≥ 1),
**the low-probability group had a negative predictive value of 97% and the high-probability group a positive predictive value of 94%**.
So in early, equivocal abdominal pain, **"measure again and look at the difference"** can work better than adding tests.
It is also a strategy to **reduce overdiagnosis and radiation exposure** from early CT.
However, this is a secondary analysis of a single trial with n=83. The thresholds were drawn from an ROC analysis of the same data (no external validation),
and the optimal observation time is not stated. Scores have moved in two steps: "adding up points" → "estimating probability" → "**a function of time**."
This reflects the same design idea as "don't decide with a single test," the principle of the primary-care strategy described below.

New biomarkers are also emerging. IL-6, considered promising in children (Tan & Bo 2026), is now supported by prospective adult data:
in a 48-cytokine analysis, complicated appendicitis had significantly higher IL-6, HGF and MCP-1, and IL-6 alone predicted
complicated disease with an AUC of 0.785 (Han 2026). AI models have followed (AUC 0.85-0.96; CT deep learning is most accurate but mostly
retrospective and single-center, with too little external validation, Ismayilzada 2026). A critical methodological
review now questions these "high AUCs" themselves (Bašković & Pogorelić 2026). It examines clinical scores, machine learning, deep learning and large
language models for pediatric appendicitis across **the whole care pathway: binary diagnosis, but also severity stratification, prediction of NOM response,
imaging stewardship and the postoperative course**. Appraised against the TRIPOD+AI / PROBAST+AI criteria, **reported performance
focuses on discrimination, while calibration, clinical utility, external validation, fairness and reproducibility are
reported inconsistently or not at all**. The authors write that "the recurring pattern of very high accuracy reflects
**methodological fragility** more than clinical readiness," and they add a checklist for reading prediction studies critically.
As scores move toward "estimating probability," the key question is no longer how well they rank patients (AUC) but **whether the probabilities they give
are accurate (calibration)**, and that is exactly what is missing. External validation of pARC and ∆AAS needs the same yardstick.
The same caution applies to a new candidate variable, the "viral prodrome." Whether preceding cold-like symptoms or
a positive viral test add independent information to the diagnosis or prognosis of appendicitis is **not established**, and the authors
treat it only as a candidate research variable (Berikkhanov 2026, see below).

However, this accuracy debate has always **assumed patients who have already reached the hospital or ER**. The 2026-08 arrival
shifts the focus to the step before that: **the primary-care entry point**. A hybrid type 1 (effectiveness × implementation)
cluster RCT has begun in Dutch general practice (Hogervorst 2026, NCT06762275). It compares usual care with a diagnostic strategy that combines an externally validated 7-item prediction
rule, CRP POCT and risk-specific management advice. Acute abdominal pain in 4-18-year-olds
(onset within 7 days) is stratified into low, intermediate and high risk. Low risk gets safety netting, high risk gets immediate referral,
and only intermediate risk is triaged by CRP POCT (CRP <10 mg/L: safety netting; 10-50 mg/L: re-evaluation or immediate referral,
chosen by the GP's clinical judgment and the patient's or parents' preference; ≥50 mg/L: immediate referral). What is new is the primary outcome: not sensitivity or specificity but
**"referral efficiency," the proportion of children without appendicitis who were not referred within 30 days (target 88% → 95%
among 566 children without appendicitis)**. The question is not about imaging accuracy but one from primary care:
**can over-referral be reduced without increasing missed cases?** The trial also evaluates implementation (reach / adoption / implementation / maintenance)
in parallel, which anticipates the problem of "accurate, but never adopted in practice." Results are not yet reported (protocol stage).
This structure, **putting low risk on safety netting, letting time do some of the work, and triaging at re-evaluation**, connects
directly with Lastunen 2026's "observe and re-measure," even though one is set in primary care and the other in the ER. Both take the same approach of
**cutting excess referrals and imaging by using time**.

Differentials and pitfalls have also accumulated. Pinworm (Enterobius vermicularis) can mimic appendicitis in children
(Jaffry 2026). A case of idiopathic encapsulating peritoneal sclerosis (abdominal cocoon) was misdiagnosed (Martzivanou 2026).
And **stump appendicitis can occur even after appendectomy** (Gupta 2026,
25-year review), so "appendix already removed = appendicitis ruled out" does not hold. With viral illness, too,
a different condition that looks just like appendicitis (**clinical phenocopy**) must not be misread as "a virus caused appendicitis"
(Berikkhanov 2026). There are also pitfalls in the opposite direction, where **appendicitis
looks like another disease**. In one case report, a 2-day-old neonate (36 weeks' gestation, 2500 g) presented with abdominal distension, poor feeding and
**bright red blood in the stool**. Necrotizing enterocolitis (NEC) was suspected, and laparotomy revealed acute appendicitis
(Kılıç 2026). Neonatal appendicitis is extremely rare, and the risks of delayed diagnosis and perforation are high. The authors urge clinicians to
**include it in the differential for neonates with bloody stool together with abdominal distension and signs of bowel
obstruction/ileus** (a single case report, so it says nothing about frequency).
Another reverse pitfall is that **a diagnosis of appendicitis can itself hide another disease**. In a case report, a 12-year-old girl underwent
appendectomy for acute suppurative appendicitis. She then had recurrent fever and abdominal pain after surgery, and was finally diagnosed with
**Behçet's disease** based on recurrent oral ulcers, genital ulcers, rash and a positive pathergy test (Shi 2026).
Behçet's disease involving the gastrointestinal tract causes abdominal pain, diarrhea and bloody stool that can be mistaken for appendicitis or inflammatory bowel disease.
In children the early picture is incomplete, so recognition is often delayed. **If symptoms continue even after surgery seems to have
"given the answer," reopen the diagnosis.** Findings outside the abdomen, such as oral or genital ulcers and rash,
are the clues (single case report).

### Treatment
**Non-perforated (uncomplicated)**: both appendectomy and an antibiotics-first approach are options. The standard is
shared decision-making after checking for an appendicolith (Talan & Di Saverio 2021). This backbone is unchanged, but the 2026 arrivals
have taken the debate further in three directions. (1) RCT meta-analyses of antibiotics vs surgery have now appeared for **children and adolescents** too
(Allocati 2026), although a comment questioned how robust the conclusion is once prediction intervals are considered (Nasri & Dziri
2026). A later updated meta-analysis (Hamodat 2026, PROSPERO-registered, 8 RCTs, 1920 children, RoB 2/GRADE appraisal,
searches through July-October 2026) is careful not to pool numbers that cannot be pooled. It reports that **the two trials comparing outcomes at 1 year
both favored surgery** (not pooled because their composite endpoints differed), and that **NOM avoided surgery at 1 year
in 62.5-70.0%** (3 trials). Complications are uncertain (RR 1.61, 95% CI 0.63-4.13; I² 54.9%), and there were
no significant differences in length of stay or return to normal activities. Its conclusion: "**definitive cure lies with surgery; NOM can avoid surgery in selected children but carries risks of failure and
recurrence**." It asks clinicians to explain this trade-off, and the limits of the pooled evidence, to families.
(2) Going a step further, **a meta-analysis of antibiotics vs observation without antibiotics asks "are antibiotics needed at all?"**
(Lin 2026), and a comparison of the best regimens for children has followed (Kakar 2026). Why some cases settle even without antibiotics
is still unexplained biologically, and the idea that they resolve on their own because they are viral is also
unproven (Berikkhanov 2026, see below). (3) On **cost-effectiveness**, conservative
treatment comes out ahead (surgery costs 16.5-83% more, Farhad 2026). Patient selection and algorithms are being worked out in a group of narrative
reviews (Rincon Mora / Baana / Lehovsky & Hall / Hong for children, all 2026). In children,
**endoscopic retrograde appendicitis therapy (ERAT) has started to be discussed as a third option after surgery and antibiotics** (Hong 2026).
However, a critical review of ERAT (Rehné Jensen & Penninga 2026, not limited by age) finds that, although
technical success exceeds 95% in selected patients, **technical success does not necessarily mean lasting clinical success**.
Recurrence was 14.5% at 3 years in an RCT and 24% at 1 year in comparative observational studies. A meta-analysis against laparoscopic appendectomy (its citation
could not be identified from the abstract; unverified) found lower treatment success (OR 0.15, 95% CI 0.04-0.57) and more recurrence (OR 7.68, 2.32-25.46).
Moreover, **because the appendix is left in place, no pathology is obtained, so appendiceal neoplasms may be missed** (which conflicts with the neoplasm-risk concerns discussed below).
The evidence comes mainly from specialist centers in Asia, and ERAT requires specialized endoscopic skill, equipment and procedure time, so the authors classify it as
**an investigational treatment, not an established alternative**.
The evidence is growing so fast that an evidence map now tracks the whole field as a living systematic review
(Kleindienst 2026). Surgery is still first line, and laparoscopy is the standard (Vidarsdottir 2025).
That "standard" has now been re-confirmed with numbers in children too. A systematic review and meta-analysis comparing laparoscopic appendectomy (LA) and open appendectomy (OA)
in patients aged ≤18 (Bardisi 2026, PROSPERO-registered, 25 studies, 166,755 patients, 7 RCTs and
18 observational studies) found that LA **reduced wound infection (OR 0.68), bowel obstruction (OR 0.24) and reoperation (OR 0.53), shortened length of stay
by 1.16 days, and shortened the time to resuming oral intake** (MD -1.14; units not stated in the abstract). However,
**operative time, intra-abdominal abscess and overall complications did not differ significantly**. Choosing laparoscopy does not change
the abscess risk compared with open surgery. In other words, **the choice of operative approach does not reduce abscesses**. Postoperative intra-abdominal abscess
remains the main complication in pediatric perforated disease (Borca 2026), so the way to prevent it lies not in the approach
but in how antibiotics are used, discussed below. However, most patients come from
observational studies, which are open to selection bias (for example, sicker patients being sent to open surgery). The abstract gives no confidence intervals,
no results for the stated aims of pain, cosmesis and cost, and no breakdown by uncomplicated/complicated disease, and the search was as of
November 2024. The authors themselves call for multicenter RCTs to confirm long-term outcomes.
A review of treatment history and current standards based on the WSES 2025 guidelines and ACS guidance (Štefanová & Sákra 2026)
traces how treatment moved from **conservative management → open appendectomy through a McBurney incision → laparoscopic
appendectomy, the current gold standard**. It then locates the open questions in the **technical details** of laparoscopy:
port selection, handling of the mesoappendix, stump closure methods, and the use of retrieval bags to prevent wound and intra-abdominal infection.
Since treatment before the surgical era began with conservative management, today's antibiotics-first debate can also be read as
**a conditional return to conservative management**, this time with antibiotics and imaging available. This return also has a limit:
**viral symptoms or a positive viral test are not grounds for withholding indicated antibiotics or surgery** (Berikkhanov 2026).

The debate now also has **a fourth axis: time**. Most earlier RCTs reported non-inferiority at 1 year,
but **a meta-analysis that included only studies with ≥2 years of follow-up** (Kahana 2026, 1635 studies screened, 9 studies,
3883 patients, including 3 RCTs and 5 pediatric studies; median follow-up 33.6 months, maximum 312 months) gives a different picture:
**long-term NOM failure was 38.9% (95% CI 31.1-46.7), 44.4% (41.4-47.4) in RCTs only, and 36.3% (28.9-43.7) of patients
went on to appendectomy after NOM**. So the message "80% success at 1 year" becomes,
**over several years, "around 40% end up having surgery anyway."** This changes the numbers given to patients in SDM.
The 62.5-70.0% surgery avoidance at 1 year in pediatric RCTs (Hamodat 2026) is an early figure consistent with this
long-term picture.
The review mentioned above (Štefanová & Sákra 2026) accepts primary antibiotic therapy as "a reasonable alternative in selected patients" but
also states that **the long-term recurrence rate is considerable**, so guideline-based reviews are beginning to take these numbers for granted as well.
Meanwhile, NOM keeps its cost advantage in the long term (**difference €1535, 95% CI -1892 to -1178**), extending beyond the 12-month limit
of Farhad 2026. Appendiceal neoplasms found during NOM are about 0.3%, which links to the neoplasm-risk question below.
However, the analysis includes 6 non-RCTs and "failure" is defined differently across studies, so this ~40% figure is
**a crude measure that does not capture the severity of recurrence, QOL or satisfaction**.

**Complicated**: for perforation, phlegmon or abscess, an **individualized step-up strategy** is
recommended, moving from conservative management with IV antibiotics and percutaneous drainage to appendectomy, and if needed to cecal base resection or ileocecal resection
(Štefanová & Sákra 2026, based on WSES 2025). In children, laparoscopy is safe even when an abscess is present
(Wang 2026, prospective cohort; for LA vs OA in children overall, see Bardisi 2026 above). The decision on
**interval appendectomy after conservative management is shifting from "preventing recurrence" to
"selection based on age-linked neoplasm risk and imaging findings"** (Gosavi 2026; in children, the APSA systematic
review Sulkowski 2026). A letter to the editor on this APSA review has already appeared
(Bašković 2026), but it has no abstract, and we have not checked the full text to see what it disputes.

For the first time in adults, this "neoplasm risk" now has **age-specific numbers**. Wu 2026 is a systematic review and meta-analysis of adults who
underwent interval appendectomy (IA) after complicated appendicitis (12 studies, 1340 patients, 162 neoplasms,
random-effects model, GRADE appraisal). The detection rate of pathologically confirmed appendiceal neoplasms was **12.2% pooled, nearly
1 in 8**, and mucinous neoplasms were the most common type. In the 3 studies/subsets with age-specific data, the difference was clear:
**2.1% under 40 vs 15.2% at 40 and over** (Q = 32.53, p < 0.0001). This gives the shift in decision-making
described by Gosavi 2026 a quantitative basis. However, the denominator is "patients selected for IA whose pathology was examined," which **is not
the true prevalence among all conservatively managed patients** (as the authors themselves note). If patients suspected of having a neoplasm are more likely to be sent for IA,
the figure will be pushed upward. The age breakdown comes from only 3 studies, which used different age cut-points, and the authors
**avoid blanket age-based recommendations, offering the data as input for individual patient selection** instead.
The roughly 0.3% neoplasm rate found during NOM for uncomplicated disease (Kahana 2026) differs by an order of magnitude. This should be read as reflecting
differences in disease type (uncomplicated vs complicated) and population (all NOM patients vs selected IA patients).
Conversely, treatments that leave the appendix in place, such as antibiotic NOM or ERAT, **lose the chance to detect a neoplasm
on pathology** (Rehné Jensen 2026 makes this point about ERAT).
This neoplasm risk also extends beyond the appendix to the colon. In patients **aged 40 and over, colorectal neoplasms are found after
appendicitis in 0.5-34.6%, with a 1.2-38.5-fold increase in risk** (Spota 2026, scoping review
of 17 studies). However, all the studies are retrospective, so the review does not recommend standard follow-up and only
proposes a framework for prospective studies. Both reviews happen to use age 40 as the dividing line, so **after conservative
management of complicated appendicitis at age 40 or over**, there are now overlapping reasons to look for neoplasms in both the appendix itself (IA)
and the colon (endoscopy).

Perioperative care after the operation is also being optimized. In non-perforated gangrenous appendicitis, a single antibiotic dose may be as effective as continued postoperative therapy
(Ozen 2026, antibiotic stewardship). Postoperative intra-abdominal abscess remains the main complication in pediatric perforated disease (Borca 2026),
and switching to laparoscopy does not reduce it (Bardisi 2026). An RCT of a modified ERAS protocol shortened length of stay
(Calderón-Alvarado 2026). **Evidence-based integration of nursing care** covering pain management, infection prevention and discharge support (Stansell
2026) has also joined this list. A review of how surgery and perioperative care have evolved for pediatric uncomplicated disease (Feltracco &
Bence 2026) shows how far this optimization has come. Laparoscopy became standard by outperforming
open surgery on pain, length of stay, recovery and wound infection (the wound infection and length of stay results match Bardisi 2026).
Single-incision (SILS), endoscopic and robotic variants are even less invasive and leave smaller scars, but cost and resources limit them.
Perioperatively, **delayed appendectomy within 24 hours of diagnosis is considered safe once antibiotics have been started**.
Appendicitis has thus moved from "an emergency that needs immediate surgery" to "an urgent condition where antibiotics buy time before surgery."
Preoperative antibiotics remain standard, but **postoperative antibiotics are no longer recommended for uncomplicated disease**,
and ERAS and outpatient pathways now allow **same-day discharge**. This is a narrative, chapter-format review, and the abstract does not
show how strong the evidence is behind each claim.
Postoperative antibiotic stewardship has already asked "are they needed?" (no longer for uncomplicated disease, Feltracco 2026) and "for how long?" (Ozen 2026).
Now **"by what route?"** has been added. A pragmatic, open-label, cluster-randomized crossover non-inferiority trial across 12 Danish hospitals
(Abdirahman Mohamud 2026, NCT04803422) enrolled 1021 adults with complicated
appendicitis undergoing laparoscopic appendectomy (567 oral, 454 IV). It showed that **3 days of oral antibiotics was non-inferior to IV for intra-abdominal abscess at 30 days**
(ITT 6.8% vs 4.9%, absolute difference 1.9%, 90% CI -0.4 to 4.2, non-inferiority margin 5 points;
per-protocol also 4.9% vs 3.0%). The oral group had a **41.1-hour shorter length of stay**, but **readmissions were 4.7% higher**
(95% CI 0.5-8.9). The authors recommend oral therapy as a routine option for clinically stable patients. However, the point estimate for abscess was consistently
slightly higher in the oral group. The trade-off, "patients go home sooner, but slightly more come back," is worth including as a figure
when explaining options to patients. The abstract does not say which drugs were used or why patients were readmitted (abscess or other reasons).

Before asking "how short" a course and "by what route," there is the question of "what to target." A systematic review of
causative organisms in pediatric complicated appendicitis (Almeida-Gomes 2026, 12 years, 23 observational cohort studies) found that **the most common is
Escherichia coli**, followed by Streptococcus, Bacteroides, Pseudomonas, Enterococcus and
Klebsiella species. This restates, specifically for pediatric complicated disease, the basis of
empirical therapy: covering Enterobacteriaceae and anaerobes, with Pseudomonas and Enterococcus also in view. The stewardship question of whether a single dose is enough
(Ozen 2026), the trial asking whether oral therapy is enough (Abdirahman Mohamud 2026, in adults), and the question of how to prevent postoperative abscess
(Borca 2026) all rest on this picture of the organisms involved. However, the authors themselves rate
**the certainty of the evidence as low**. Specimen collection, microbiological methods and outcome reporting vary widely, which makes
comparison across studies and generalization difficult. The abstract also gives no susceptibility patterns, so the finding should not
directly change regimen choice. It is best read as "a rough list of the organisms to target."

### Epidemiology and pathophysiology
Lifetime risk varies across sources from 6-7% (Vidarsdottir 2025) to 7-9% (Kleindienst 2026), with a peak at
10-19 years. Regional differences, diet and socioeconomic status have long been suggested as factors. A new review now explores the mechanisms behind
the dietary hypothesis and **formulates it as a "nutrition-microbiome-genetic axis"** (Ryoo 2026). This pathophysiological
model complements the luminal obstruction theory rather than replacing it. In line with this model,
**uncomplicated and complicated disease have clearly different cytokine profiles** (IL-6, HGF and MCP-1 are raised in complicated disease, Han 2026,
prospective, 113 patients). This supports, from an immunological angle, the view that "complicated disease is not simply a later stage of
uncomplicated disease but a different disease," which is the theoretical basis for why NOM works in uncomplicated disease. Studies have also begun to test the microbiome axis by asking
"which bacteria are present" (Almeida-Gomes 2026, E. coli predominates in pediatric complicated disease). However, quantitative
pooling was **limited to studies that reported patient-level prevalence by culture**. Culture shows a list of "bacteria that grow," which
is not the same as the shifts in gut microbial community structure that Ryoo 2026 describes. The link between
the "microbiome" of the disease model and the "causative organisms" in clinical specimens has not yet been made.

A framework has also been proposed for interpreting findings about **viruses**, which may act before or alongside bacteria. A
structured narrative synthesis of 82 papers (Berikkhanov 2026) points out that viral findings in appendicitis have been interpreted without separating four possibilities:
① **direct infection** of appendiceal tissue, ② the **host response** to systemic infection, ③ a different condition that looks like
appendicitis (**clinical phenocopy**), and ④ effects of the gut **virome**. When these are separated,
direct viral injury has been documented **only in rare clinicopathological situations**, and tissue studies
**tend to argue against** the view that direct adenovirus infection is common. The idea that systemic infection activates lymphoid tissue
and causes edema and early microvascular injury that lead to appendicitis is plausible, but
**it has not been shown as a causal chain in humans**. Clinical studies have documented that some uncomplicated cases resolve without antibiotics
(cf. Lin 2026), but **there is no evidence that they resolved because they were viral**.
The authors treat the viral prodrome only as "a candidate research variable without established independent diagnostic or prognostic value," and call for
prospective studies that link the timing of infection to local inflammation and outcomes. The paper presents no new data, and the abstract
does not describe the search or quality-appraisal methods. Its value is **a framework that separates what has been observed from
competing causal hypotheses**. Taken together with the work on causative organisms, the "microbes" of the disease process are discussed in three
layers: **bacteria that grow in culture, the community structure of the bacterial microbiota, and viruses (and the virome)**. None of these layers
has yet been linked over time to local inflammation.
"Appendicitis that resolves on its own" is beginning to look like a feature of the uncomplicated type suggested by the two-diseases idea (Han 2026),
but its biology is still unknown.

In children, the link between nutritional status and perforation risk has also been studied.
**Obesity or BMI alone does not predict perforation, whereas underweight and low albumin/prealbumin are
more consistently associated with complicated disease** (Borca 2026, 14 studies). The core clinical principle is unchanged: because the disease can
progress to perforation and abscess, prompt diagnosis determines the outcome. This matters most at the two ends of the age range.
**In neonates, appendicitis is so rare that it is easily overlooked, so the risks of delay and perforation are high** (Kılıç 2026). At the other end, in middle and older age,
appendicitis can be **the first sign of a neoplasm** (appendiceal neoplasm in 15.2% of IA cases aged ≥40, Wu 2026; colorectal neoplasms, Spota 2026).
In primary care, "most children with acute abdominal pain have benign,
self-limiting conditions" (Hogervorst 2026 assumes a usual-care referral efficiency of 88%). Given this,
the gap between prevalence in hospital populations and prevalence in primary care has itself become a factor in designing
diagnostic strategies. Findings also change depending on how long after onset the patient presents (which is exactly why ∆AAS works, Lastunen 2026).
This shows that appendicitis is not one fixed clinical picture but **a process that changes over time**.
The same logic applies to different populations. Pregnancy changes the performance of inflammation-based scores
(Tavakoli 2026), which shows that **how findings should be read also depends on who the patient is**.

### Open questions
- Recurrence, QOL and satisfaction **beyond 5 years** in antibiotics-first groups. Kahana 2026 has covered the period beyond 2 years (failure 38.9%, median 33.6 months), but
  "failure" is defined differently across studies, and little is known about the severity of recurrence or the patient experience
- A large RCT of antibiotics vs observation without antibiotics (raised by Lin 2026), to re-examine what "antibiotics-first" should actually involve
- **The biology of spontaneous resolution and the role of viruses**: what is different about uncomplicated cases that resolve without antibiotics? Does a viral prodrome or a positive test
  have independent diagnostic or prognostic value? Prospective studies linking the timing of infection to local inflammation and outcomes are needed (Berikkhanov 2026 proposes a framework)
- Robustness of pediatric NOM recommendations: further studies that overcome the prediction-interval problem (Nasri & Dziri 2026). Even in the 8-RCT update (Hamodat 2026), only 2 trials compared outcomes at 1 year,
  and their composite endpoints differed, so they could not be pooled; complications remain uncertain. These results also need to be combined with the ~40% long-term failure rate (Kahana 2026, 5 of 9 studies pediatric)
- **Long-term outcomes of laparoscopic vs open surgery in children, by disease type**: most of the 166,755 patients come from observational studies, with only 7 RCTs (Bardisi 2026). The long-term picture for adhesive bowel obstruction,
  cosmesis and cost, effects in uncomplicated vs complicated disease, and, if the operative approach does not reduce abscesses, what does (the link to antibiotic strategy)
- External validation of the continuous risk model pARC and testing in other populations: does the finding that it outperforms fixed-point scores (Tchouala Tchakoute 2026)
  hold outside Europe and North America and in adults, and can it actually be used once built into the EHR? (In adults, repeated AAS measurement is starting to address the same gap by another route)
- **External validation of ∆AAS (observe and re-measure)**: the best observation time, whether the thresholds are valid (Lastunen 2026 is a secondary analysis of a single trial with n=83,
  with thresholds derived from its own data), whether it works in children and pregnant women, and whether the change over time can be built into continuous models like pARC
- **Pregnancy-specific AIR cutoffs**: with 5 studies and I² 75.6%, the cutoff strongly affects specificity (Tavakoli 2026). Prospective multicenter studies are needed to set
  thresholds by gestational age and to decide how to use them for triage before MRI. MRI also needs standardized imaging protocols and analysis by gestational age (Khalaji 2026)
- **The role of ERAT (endoscopic retrograde appendicitis therapy)**: proposed as a third option in children (Hong 2026), but classed as investigational in a review not limited by age
  (Rehné Jensen 2026). Prospective multicenter studies are needed on long-term recurrence-free survival, later appendectomy, oncological safety (no pathology is obtained), cost, and feasibility in health systems outside Asia
- **Age threshold for interval appendectomy**: appendiceal neoplasms in IA cases were 15.2% at ≥40 vs 2.1% under 40 (Wu 2026), but the age data
  come from only 3 studies with different age cut-points, and the denominator includes only selected IA cases. We need the true prevalence among all conservatively managed patients, and quantified risk groups that combine age with imaging findings
- Colonoscopy follow-up after appendicitis at age ≥40: prospective validation of who should have it and when (Spota 2026 proposes a framework). Can it be combined with the IA decision (Wu 2026), which uses the same age cut-off?
- **Who can safely receive postoperative oral antibiotics**: 3 days of oral therapy is non-inferior to IV, but readmissions are 4.7% higher (Abdirahman Mohamud 2026). Why patients were readmitted,
  whether the results apply to children and to severe cases such as generalized peritonitis, and whether oral and short-course therapy (single dose to 3 days, cf. Ozen 2026) can be combined are all untested
- Predictors of failure other than an appendicolith: identifying complicated disease before surgery by combining biomarkers such as IL-6 (+HGF/MCP-1) with imaging and AI
- Standardized research on causative organisms: multicenter studies using the same specimen collection and culture/sequencing methods (called for by Almeida-Gomes 2026).
  Can empirical regimens for pediatric complicated disease be based on susceptibility data, and can changes in the gut microbiota (Ryoo 2026) and virome (Berikkhanov 2026) be linked to the organisms found in clinical specimens?
- Multicenter, prospective external validation of AI diagnostic models and their implementation (EHR/PACS integration): can they report not only discrimination (AUC) but also **calibration, clinical utility on decision curves,
  fairness and reproducibility** in line with TRIPOD+AI / PROBAST+AI? (Bašković & Pogorelić 2026 offers a checklist and research agenda.)
  How to evaluate large language models used for clinical decision support is also not yet established
- Whether a primary-care prediction rule plus CRP POCT actually reduces over-referral without increasing delayed diagnosis: awaiting the results of Hogervorst 2026 (NCT06762275). Whether the findings apply to free-access health systems without gatekeeping (including Japan) has not been examined
<!-- LN:SYNTHESIS:END -->

## 📚 Bibliography (library)
<!-- LN:BIB:START -->
1. **Talan DA, Di Saverio S.** Treatment of Acute Uncomplicated Appendicitis. *N Engl J Med* 2021;385(12):1116-1123. PMID [34525287](https://pubmed.ncbi.nlm.nih.gov/34525287/) / [DOI](https://doi.org/10.1056/NEJMcp2107675) — library key `Talan2021-hm`
2. **Dahabreh IJ, et al.** Diagnosis of Right Lower Quadrant Pain and Suspected Acute Appendicitis. AHRQ Comparative Effectiveness Review No.157, 2015. [Full text (NCBI Bookshelf)](https://www.ncbi.nlm.nih.gov/books/NBK355441/) — library key `Dahabreh2015-cr`
3. **Vidarsdottir GM, Vidarsdottir H, Moller PH.** Appendicitis – review. *Laeknabladid* 2025;111(9):366-373. PMID [40853752](https://pubmed.ncbi.nlm.nih.gov/40853752/) / [DOI](https://doi.org/10.17992/lbl.2025.09.853) — imported from team citations on 8/7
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
37. **Lastunen KS, Leppäniemi AK, Mentula PJ.** Repeated scoring with the adult appendicitis score improves the sensitivity and the specificity of appendicitis diagnosis in patients with early equivocal signs of appendicitis: a secondary analysis. *Eur J Trauma Emerg Surg* 2026;52(1). PMID [42690425](https://pubmed.ncbi.nlm.nih.gov/42690425/) / [DOI](https://doi.org/10.1007/s00068-026-03326-x) — [PMC13541895](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13541895/) (free full text); secondary analysis of the observation arm of the DIAMOND trial [NCT02742402](https://clinicaltrials.gov/study/NCT02742402)
38. **Almeida-Gomes RF, Massini RB, Bronzato JD, Gomes BPFA, Garcia IGO.** Microbial profiles in pediatric complicated appendicitis: a systematic review and meta-analysis. *Eur J Clin Microbiol Infect Dis* 2026 (published online 2026-10-08). PMID [42848117](https://pubmed.ncbi.nlm.nih.gov/42848117/) / [DOI](https://doi.org/10.1007/s10096-026-05662-7)
39. **Tavakoli Y, Ghanami B, Alimohammadi A, Motaharnia A.** Diagnostic accuracy of the appendicitis inflammatory response (AIR) score for acute appendicitis during pregnancy: A systematic review and diagnostic meta-analysis. *Surg Pract Sci* 2026;27:100367. PMID [42892885](https://pubmed.ncbi.nlm.nih.gov/42892885/) / [DOI](https://doi.org/10.1016/j.sipas.2026.100367) — [PMC13675802](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13675802/) (free full text)
40. **Štefanová H, Sákra L.** Acute appendicitis - history and current management standards. *Rozhl Chir* 2026;105(9):386-390. PMID [42885638](https://pubmed.ncbi.nlm.nih.gov/42885638/) / [DOI](https://doi.org/10.48095/ccrvch2026386)
41. **Bašković M, Pogorelić Z.** A Critical Methodological Review of Clinical Scores, Machine Learning, and Large Language Models for the Diagnosis and Management of Pediatric Appendicitis. *Healthcare (Basel)* 2026;14(19). PMID [42881708](https://pubmed.ncbi.nlm.nih.gov/42881708/) / [DOI](https://doi.org/10.3390/healthcare14193269)
42. **Kılıç S, Bozdağ Ş, Aşıcıoğlu MC, Güvenç BH.** Neonatal appendicitis with rectal bleeding: an unusual presentation. *Ir J Med Sci* 2026 (published online 2026-10-12). PMID [42862451](https://pubmed.ncbi.nlm.nih.gov/42862451/) / [DOI](https://doi.org/10.1007/s11845-026-04678-4)
43. **Bašković M, Dujić B, Vuković S.** Letter to the Editor in reference to 'Interval appendectomy practices for complicated appendicitis in children: a systematic review from the APSA Outcomes and Evidence-Based Practice Committee'. *Pediatr Surg Int* 2026;42(1). PMID [42862381](https://pubmed.ncbi.nlm.nih.gov/42862381/) / [DOI](https://doi.org/10.1007/s00383-026-06679-x) — letter on No.21; no abstract (points raised not checked against the full text)
44. **Berikkhanov Z, Resnina K, Akulov Z et al.** Viral Signals in Acute Appendicitis: Direct Tissue Infection, Systemic Triggers, and the Unresolved Biology of Spontaneous Resolution. *Diseases* 2026;14(10). PMID [42929988](https://pubmed.ncbi.nlm.nih.gov/42929988/) / [DOI](https://doi.org/10.3390/diseases14100361) — [PMC13703122](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13703122/); structured narrative synthesis of 82 papers
45. **Abdirahman Mohamud A, Kleif J, Al-Rahimi HI et al.** Oral versus intravenous postoperative antibiotics after laparoscopic appendectomy following complicated appendicitis: an open-label cluster-randomized cluster-crossover multiperiod non-inferiority study. *Br J Surg* 2026;113(11). PMID [43021726](https://pubmed.ncbi.nlm.nih.gov/43021726/) / [DOI](https://doi.org/10.1093/bjs/znag141) — ClinicalTrials.gov [NCT04803422](https://clinicaltrials.gov/study/NCT04803422); pragmatic non-inferiority trial across 12 Danish hospitals
46. **Wu ZJ, Wu MB, Ye YQ, Wang B.** Appendiceal neoplasm detection after interval appendectomy for complicated appendicitis in adults: a systematic review and age-stratified meta-analysis. *Int J Colorectal Dis* 2026;41(1). PMID [43020910](https://pubmed.ncbi.nlm.nih.gov/43020910/) / [DOI](https://doi.org/10.1007/s00384-026-05218-3)
47. **Bardisi ES, Bin Saddiq BW, Morad AS et al.** Laparoscopic versus open appendectomy for appendicitis in children: a systematic review and meta-analysis. *BMC Surg* 2026;26(1):793. PMID [43064974](https://pubmed.ncbi.nlm.nih.gov/43064974/) / [DOI](https://doi.org/10.1186/s12893-026-04155-w) — [PMC13786915](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13786915/); PROSPERO CRD42025620445; 25 studies (7 RCTs, 18 observational studies)
48. **Shi Y, Ren YF, Li YD.** Behçet's disease masked by appendicitis: a case report of a 12-year-old child. *BMC Pediatr* 2026;26(1):1281. PMID [43120452](https://pubmed.ncbi.nlm.nih.gov/43120452/) / [DOI](https://doi.org/10.1186/s12887-026-07685-7) — case report + literature review
49. **Rehné Jensen L, Penninga L.** Endoscopic Retrograde Appendicitis Therapy: A Narrative Review of Current Evidence and Challenges for European Implementation. *Cureus* 2026;18(10):e118796. PMID [43107299](https://pubmed.ncbi.nlm.nih.gov/43107299/) / [DOI](https://doi.org/10.7759/cureus.118796) — [PMC13816207](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13816207/)
50. **Khalaji A, Kiani P, Emami A et al.** MRI performance in diagnosing acute appendicitis during pregnancy: a systematic review of contemporary evidence. *Am J Nucl Med Mol Imaging* 2026;16(5):250-262. PMID [43101330](https://pubmed.ncbi.nlm.nih.gov/43101330/) / [DOI](https://doi.org/10.62347/PWSA7291) — [PMC13809679](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13809679/); 12 studies, 1610 patients (2020-2025); no quantitative pooling
51. **Hamodat O, Najjar S, Alnamous A et al.** Antibiotic-Based Nonoperative Management Versus Appendectomy for Uncomplicated Acute Appendicitis in Children: A Systematic Review and Meta-Analysis of Randomized Controlled Trials. *J Clin Med* 2026;15(22):8910. PMID [43090943](https://pubmed.ncbi.nlm.nih.gov/43090943/) / [DOI](https://doi.org/10.3390/jcm15228910) — [PMC13803771](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC13803771/); PROSPERO CRD420261447254; 8 RCTs, 1920 children
52. **Feltracco H, Bence CM.** Advances in appendectomy for uncomplicated appendicitis. *Semin Pediatr Surg* 2026;45:151703. PMID [43067584](https://pubmed.ncbi.nlm.nih.gov/43067584/) / [DOI](https://doi.org/10.1016/j.sempedsurg.2026.151703) — pediatric review (chapter)

> ※ Nos. 4-28 were woven in from the first batch of 2026-08-07, Nos. 29-33 from the second batch the same day, No. 34 from the 2026-08-14 batch, Nos. 35-36 from the 2026-08-29 batch,
> No. 37 from the 2026-09-13 batch, No. 38 from the 2026-10-11 batch, Nos. 39-43 from the 2026-10-19 batch, No. 44 from the 2026-11-03 batch, Nos. 45-46 from the 2026-11-18 batch, No. 47 from the 2026-11-25 batch, and Nos. 48-52 from the 2026-12-02 batch. All citation details have been checked against PubMed metadata (get_article_metadata / efetch).
> In the collection log, DOIs belonging to other papers had been recorded for 9 entries in the first batch (corresponding to Nos. 5, 10, 11, 15, 16, 17, 21, 23, 24) and for 2 entries in the second batch (corresponding to Nos. 29, 30),
> so this list uses the PubMed-checked values instead. For the 2026-08-14 batch (No. 34), the 2026-08-29 batch
> (Nos. 35-36), the 2026-09-13 batch (No. 37), the 2026-10-11 batch (No. 38), the 2026-10-19 batch (Nos. 39-43), the 2026-11-03 batch (No. 44), the 2026-11-18 batch (Nos. 45-46), the 2026-11-25 batch (No. 47) and the 2026-12-02 batch (Nos. 48-52), both the PMIDs and DOIs in the collection log
> match the PubMed-checked values (No. 50's DOI differs only in capitalization): **9 consecutive batches with no wrong DOIs**. The errors occurred only in the first and second batches (2026-08-07). We concluded that they stopped on their own because of changes in the collection logic or at the source,
> so DOI extraction in `living_notes_update.py` has been **downgraded to "no fix needed, monitor only"**
> (PubMed checks at weaving time will continue, and the fix will be reinstated if the problem recurs).

<!-- LN:BIB:END -->

## 🆕 Arrivals log
<!-- LN:LOG:START -->

### ✅ Collected 2026-12-02 (5 items, woven in)

- **Behçet's disease masked by appendicitis: a case report of a 12-year-old child.** — Shi Y, Ren YF, Li YD *BMC Pediatr* (2026). PMID [43120452](https://pubmed.ncbi.nlm.nih.gov/43120452/) / [DOI](https://doi.org/10.1186/s12887-026-07685-7)
  - Abstract: Chronic multisystem vasculitis, Behçet's disease (BD), is characterized by relapsing autoinflammatory episodes that may affect multiple body systems and organs. Despite their heterogeneous clinical manifestations, both clinical features and laboratory findings are frequently nonspecific. However, if…
- **Endoscopic Retrograde Appendicitis Therapy: A Narrative Review of Current Evidence and Challenges for European Implementation.** — Rehné Jensen L, Penninga L *Cureus* (2026). PMID [43107299](https://pubmed.ncbi.nlm.nih.gov/43107299/) / [DOI](https://doi.org/10.7759/cureus.118796)
  - Abstract: Endoscopic retrograde appendicitis therapy (ERAT) is a minimally invasive, appendix-preserving approach to acute uncomplicated appendicitis. This narrative review critically evaluates the ERAT technique, patient selection, clinical outcomes, and challenges associated with potential implementation in…
- **MRI performance in diagnosing acute appendicitis during pregnancy: a systematic review of contemporary evidence.** — Khalaji A, Kiani P, Emami A et al. *Am J Nucl Med Mol Imaging* (2026). PMID [43101330](https://pubmed.ncbi.nlm.nih.gov/43101330/) / [DOI](https://doi.org/10.62347/pwsa7291)
  - Abstract: Acute appendicitis in pregnancy is a common surgical emergency which presents diagnostic challenges because of the limitations of ultrasound and the potential risks of ionizing radiation with computed tomography (CT). Magnetic resonance imaging (MRI) has been shown to be a safe second-line imaging m…
- **Antibiotic-Based Nonoperative Management Versus Appendectomy for Uncomplicated Acute Appendicitis in Children: A Systematic Review and Meta-Analysis of Randomized Controlled Trials.** — Hamodat O, Najjar S, Alnamous A et al. *J Clin Med* (2026). PMID [43090943](https://pubmed.ncbi.nlm.nih.gov/43090943/) / [DOI](https://doi.org/10.3390/jcm15228910)
  - Abstract: Background/Objectives: Acute appendicitis is the leading cause of emergency abdominal surgery in children. Although appendectomy remains the standard treatment, antibiotic-based nonoperative management (NOM) is an alternative for selected patients. We performed an updated systematic review and meta-…
- **Advances in appendectomy for uncomplicated appendicitis.** — Feltracco H, Bence CM *Semin Pediatr Surg* (2026). PMID [43067584](https://pubmed.ncbi.nlm.nih.gov/43067584/) / [DOI](https://doi.org/10.1016/j.sempedsurg.2026.151703)
  - Abstract: Appendicitis is the most common surgical emergency in children and a leading cause of hospitalization among pediatric patients. Over recent decades, considerable advances have transformed both operative and perioperative management of acute uncomplicated appendicitis. This chapter highlights histori…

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

<!-- LN:LOG:END -->
