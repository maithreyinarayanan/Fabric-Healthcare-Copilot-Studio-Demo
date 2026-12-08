> **Inherited Fabric presentation, not clinical advice.** Expected numbers,
> timings, patient narratives, and source claims below are from the upstream
> synthetic fixture, not new live tests. Dispensed supply does not establish
> ingestion, unsafe dosing, causation, or a clinical conclusion. Do not present
> source marketing claims as measured outcomes for this fork.
> Use [the two-data-agent runbook](TWO_SPECIALIST_DEMO_RUNBOOK.md) for the
> Studio route; follow the [curated Studio agents](../../solutions/FabricMCSDemos/README.md)
> and [Cowork roles](../../cowork/README.md) for leadership outputs.
> The policy-orchestration handoff and unsupported ROI promises are excluded.

# Executive Demo Runbook — The Nancy & Sarah Story

**Audience:** Healthcare executives (CMO, COO, CFO, CIO, VP Quality) — provider-side or mixed payer/provider
**Length:** ~12 minutes
**Tools:** Fabric data agent `HealthcareHLSAgent` (Steps 0–5, returns recorded evidence)
**Two patients:** Nancy White (the setup) → Sarah Johnson (the close)
**Goal:** Show how Microsoft Fabric data and a plain-English agent can surface
recorded care-coordination patterns for qualified human review.

For the broader business workflow, capability status, evidence boundaries, and
future closed-loop design, see
[POST_DISCHARGE_READMISSION_PREVENTION.md](POST_DISCHARGE_READMISSION_PREVENTION.md).
This retains the upstream presentation script and baseline expectations for
Nancy White and Sarah Johnson. Recheck all results in your workspace; the source
presentation is not independent validation of this fork or your current data.

---

## The arc at a glance

1. **Warm-up** — prime the agent silently
2. **Q1** — size the problem (aggregate cohort count)
3. **Q2** — Nancy's adherence by drug class (the triple whammy)
4. **Q3** — Nancy's prescribers (no cardiologist managing)
5. **Q4** — find more patients like Nancy (the pattern scales)
6. **Q5** — Sarah Johnson's full story (benzo-in-COPD contraindication close)
7. **Continue** — use the Studio and Cowork walkthroughs for leadership outputs
8. **Final line** — close with the recorded evidence and its limits

Total: ~7 minutes narration + ~5 minutes agent runtime = **~12 minutes**.

> **Framing:** Fabric retrieves recorded evidence; qualified people interpret it.
> The later Studio/Cowork experiences do not add a clinical-policy decision engine.

---

## STEP 0 — Warm-up (silent, ~30 sec)

Type these one at a time. Don't narrate them in detail.

1. `List 5 providers`
2. `Show me 5 patients`

If asked what you're doing:

> "Priming the agent — these run on a shared model thread, the first couple of queries warm it up."

Move on.

---

## STEP 1 — Size of the problem

### Set the stage (45 sec — look at the room, not the screen)

> "Every healthcare executive I've sat across from in the last year — provider or payer — has the same number on their scorecard: hospital readmissions. CMS withholds up to three percent of Medicare revenue from hospitals under the HRRP program. Plans see those same readmissions hit their MLR and their Star Ratings. Each avoidable readmission costs the system roughly fifteen thousand dollars in care nobody gets reimbursed for. **Same patient. Different scorecards. One root cause — the data is fragmented.**
>
> A discharge planner today logs into four systems to assemble one patient's full picture. By the time she does, that patient is back in your ED.
>
> What I'm about to show you is what happens when all of that is connected through **one ontology** and you can ask it questions in plain English. Let's start with the size of the problem."

### Type

> **"How many patients are at high readmission risk and non-adherent to their medications?"**

**Expected clean-baseline result:** **30 patients**

This runbook assumes the default seed and reference date and should be presented
before running incremental batches. If the dataset contract was customized or
incremental batches already ran, use the returned count rather than rebuilding a working
workspace to match this script.

> **Evidence boundary:** This response is an aggregate count only. It does not
> identify the 30 patients, show their medications, or establish that Nancy
> White belongs to this cohort.

### While it runs (~10 sec)

> "The agent is joining readmission risk from the encounter data with adherence from the pharmacy data. Two systems your team would normally query separately."

### After it lands (30 sec)

> "Thirty patients meet both criteria in this synthetic dataset.
>
> This result tells us the size of the cohort, but it does not tell us who those
> patients are or why they are at risk. To understand an individual story, we
> need to ask patient-level questions."

---

## STEP 2 — Nancy White: the triple whammy

### Pivot (15 sec)

> "That result is a cohort count. Now let's move to a separate patient-level example:
> Nancy White, sixty-three years old. We will build her story one verified
> question at a time."

### Type

> **"Show me each unique medication prescribed to Nancy White age 63, with its drug class"**

> **Why “unique”?** The prescription fact table stores one row for every fill
> and refill, so the same medication can appear many times. This question is
> asking for Nancy's medication regimen, not her dispensing history. The agent
> therefore collapses repeated fills into one row per medication. To inspect
> refill behavior instead, ask: *"Show me every prescription fill for Nancy
> White age 63, including fill date and days supply."*
>
> 🚨 **Ask for medications here, not adherence.** Adherence is only computed for *chronic*
> maintenance drugs, and her ibuprofen is an acute script — so an adherence question silently
> drops the NSAID and you lose the triple whammy. Expect **10 drug classes**.

### While it runs

> "Patient → prescriptions → medication details, including drug class. A three-table join in SQL. One sentence in English."

### After it lands (30 sec)

> "Look at these three drug classes — **NSAID, ACE inhibitor, loop diuretic.** In pharmacy this combination has a name. It's called the **triple whammy.** Each drug alone is safe. Together, they cause kidney failure in older patients. It's one of the most preventable causes of hospital admissions over age sixty.
>
> Nancy is sixty-three. She's prescribed all three. And no dashboard in your hospital today shows you this — because the prescriptions live in three different systems.
>
> **That's the mechanism behind her readmission risk.** Now — who prescribed all of this to her?"

### Optional follow-up — if someone asks whether she's actually taking them

> **"Now show me her medication adherence by drug class"**

Expect **9 rows, 8 of them Non-Adherent** at a PDC of 0.43. The only class she takes properly is
her thyroid hormone. The NSAID does not appear here — see the note above.

---

## STEP 3 — Nancy's prescribers: no cardiologist

### Type

> **"Which providers prescribed Nancy White age 63 medications, and what is each provider's specialty?"**

### While it runs

> "The lakehouse agent joins Nancy's prescription records to the current
> patient and provider dimensions, then returns each distinct provider and
> recorded specialty."

### After it lands (25 sec)

> "Nine providers across eight recorded specialties, including two psychiatry
> prescribers. **No Cardiology specialist appears among the recorded
> prescribers, even though several medications are cardiovascular.**
>
> That pattern warrants a care-coordination review. The data does not establish
> whether these providers communicated or whether any prescription was
> clinically inappropriate.
>
> So — who else in our population looks like Nancy?"

---

## STEP 4 — Find the pattern, not the patient

### Type

> **"Show me 5 more patients who, like Nancy White, have prescriptions from many different providers across multiple specialties"**

### While it runs

> "I'm asking the agent to find the **pattern**, not the patient. Every person in your network whose care looks like Nancy's."

### After it lands (45 sec)

> "The clean baseline returns five patients with even broader recorded
> prescribing networks than Nancy:
>
> - John Gonzalez, age 83 — 16 providers across 12 specialties
> - Barbara Johnson, age 81 — 16 providers across 11 specialties
> - Ashley Jackson, age 64 — 16 providers across 9 specialties
> - Thomas Thompson, age 47 — 15 providers across 13 specialties
> - Jessica Johnson, age 65 — 15 providers across 11 specialties
>
> This provider and specialty dispersion is a useful signal for
> care-coordination review. It does not, by itself, establish that a patient
> will be readmitted or that their care is inappropriate. I asked for the
> **pattern**. The agent returned the **people** to investigate.
>
> But I want to show you one more patient. Not from this list. **Younger.** And the story is worse."

These expected names and counts assume the deterministic clean baseline. If
incremental batches have been processed, present the returned ranking instead.

---

## STEP 5 — Sarah Johnson: the close

> ⚠️ **Ask by name AND age — not by patient ID.**
> At the default 10,000-patient volume there are 11 Sarah Johnsons in `dim_patient`, but the
> generator guarantees only **one is 39**, so name + age is unique.
>
> Do **not** type `PAT006030` into the agent. `patient_id` exists only on `dim_patient`; every fact
> table keys on `patient_key`. Filtering facts by patient ID returns zero rows and the agent will
> correctly tell you it has no data for her. `PAT006030` is for *your* reference and for SQL — not for the agent.

> 🚨 **Do not ask for medications and adherence in the same question.**
> "...and her medication adherence" anchors the agent on `agg_medication_adherence`, which holds
> **only 4 chronic drug classes** — ACE inhibitor, statin, anticoagulant, inhaled corticosteroid.
> **Lorazepam has no adherence row.** Ask them together and the benzodiazepine never appears —
> and you lose the close. Two questions, in this order.

### Type — question 1 of 2

> **"Show me Sarah Johnson, age 39 — all her diagnoses, and every medication she has been prescribed with the prescribing provider and their specialty"**

Expect **9 drug classes**, Lorazepam among them. If you see fewer, re-ask with
*"list every medication she has ever filled, including ones she is no longer taking."*

### Type — question 2 of 2 (after you have narrated the medications)

> **"Now show me her medication adherence by drug class"**

Expect **4 rows, all Adherent**: ACE inhibitor 1.00, inhaled corticosteroid 1.00,
statin 0.98, anticoagulant 0.96.

### While it runs

> "Same agent. Same ontology. Different patient. Watch what comes back."

### After it lands (45 sec — stand still, don't click)

> "Sarah Johnson. **Thirty-nine.** Working-age. Tricare — so she's not in a single CMS program you're measured on. Nobody's dashboard is watching her.
>
> Twelve providers. Seven facilities. **Zero** primary care physicians.
>
> Now look at her adherence. This is the part that surprised me. She is **adherent to everything.** ACE inhibitor, one-point-zero-zero. Inhaled corticosteroid, one-point-zero-zero. Statin, ninety-eight. Anticoagulant, ninety-six. **This patient does everything right.**
>
> So watch what the ontology does with that.
>
> Line one — **COPD.** Diagnosed about seventeen months ago, by an orthopedist, at a community clinic.
>
> Line two — **Lorazepam.** A benzodiazepine. Started three hundred and ninety-six days later by an **anesthesiologist**, at a different hospital, who saw her **exactly once** — and then refilled it eight more times without ever seeing her again.
>
> **The synthetic formulary example flags benzodiazepines in COPD for review.** This is demo policy content, not a patient-specific clinical conclusion.
>
> And here's the line that ends the conversation. **Five days ago**, a *second* anesthesiologist started her on a COPD inhaler — while that Lorazepam was still active. Two doctors. Same specialty. Same patient. Pulling in opposite directions. Neither one knew the other existed.
>
> **Nobody made a mistake.** Every single prescription was reasonable in isolation. That's what makes this invisible — and that's exactly what an ontology is for."

Pause. Three full seconds.

### If you have time — the second finding

> "One more, quickly. Her blood pressure medication — lisinopril. Twenty-one fills. **Six hundred and thirty days of medication dispensed into a four-hundred-and-six-day window.** Two prescribers, a surgeon and an orthopedist, at two different facilities, filling two to three days apart, eight separate times. The dispensing windows overlap; this does not establish that she took a double dose. She has heart failure. She's on a blood thinner.
>
> No dashboard shows you this, because to every individual system, she looks perfectly adherent."

---

## ⛔ DO NOT SAY — disproven for PAT006030

These claims were in earlier versions of the source script and were identified
as **false for its patient fixture**. Recheck both the corrections and the
remaining story against your generated data; this guide does not establish
that every build or every clinical assertion has been verified.

| Do not say | Why it's false |
|---|---|
| "Concurrent opioid + benzodiazepine" / "FDA black-box combination" | Her opioid and her benzo are **362 days apart**. No overlap. Dataset-wide, **no provider ever prescribes both** to the same patient. |
| "She's non-adherent" / "PDC under 50%" / "she only fills the opioid" | She is **Adherent on every measured class**: ACE-I 1.00, Inhaled Corticosteroid 1.00, Statin 0.978, Anticoagulant 0.957. |
| "Warfarin + NSAID interaction" | No overlap — her warfarin coverage ends **9 days before** the ibuprofen starts. Frame as a coordination near-miss only. |
| "Three psychiatrists" | She has **one** (Dr. Sarah Smith). |
| "A pediatrician prescribing to an adult" | Fictional. The real anomaly is an **ophthalmologist** who wrote her opioid, and a **psychiatrist** who wrote her statin. |
| "Age 41" / "Commercial insurance" / "13 providers" | She is **39**, **Tricare**, **12 providers**, 7 facilities. |

**The verified close is:** benzodiazepine started 396 days after a documented COPD diagnosis, by a
one-visit prescriber at a different facility, still active — plus a duplicated ACE inhibitor
(630 days dispensed into a 406-day window) from two prescribers filling days apart.

---

## Q&A prep — the lines they'll challenge

**"Is this real patient data?"**
> "No. These are synthetic patients and scripted investigation examples.
> They are not validated clinical findings, evidence of outcomes in your
> population, or proof of compliance for a future real-data implementation."

**"Where does the $15K come from?"**
> "AHRQ's HCUP brief on 30-day readmissions puts the all-payer average around fifteen-two. Medicare-specific is slightly higher. Premier's analyses range ten to twenty depending on DRG. Fifteen is the round midpoint."

**"Where does the 3% HRRP penalty come from?"**
> "ACA Section 3025, codified at 42 USC 1395ww(q). Started at 1% in FY2013, has been capped at 3% since FY2015. Six conditions: heart failure, COPD, pneumonia, AMI, CABG, elective hip and knee."

**"Don't I already have this in my Power BI semantic model?"**
> "A semantic model **counts**. An ontology **connects**. Your semantic model tells you Nancy has nine prescriptions and a 73% non-adherence score. The ontology tells you those nine prescriptions came from eight specialties with no cardiologist coordinating. Same data. Different question. You need both — the semantic model runs your dashboards, the ontology answers the questions that start with *why* and *who else*."

**"How long to stand this up on our data?"**
> "This deployment demonstrates a synthetic Fabric foundation. Real-data
> integration needs its own assessment of data quality, mapping, access,
> governance, clinical validation, and operational requirements. This script
> does not establish a production delivery estimate."

**"What about hallucinations?"**
> "Every answer is a query against your data, not a generated guess. Inspect the underlying query and returned evidence; grounding does not eliminate hallucinations or query errors. We can show you the underlying GQL traversal for any answer."

**"Do you do real-time / streaming?"**
> "Yes — and it closes the loop on what we just showed you. **Batch finds the patient. Streaming catches the moment.** What we just demoed identifies who's at risk. Streaming — Fabric Real-Time Intelligence — tells you the moment Nancy's vitals shift, or the moment she finally fills her ACE inhibitor, or the moment she shows up at another hospital's ED via your HIE feed. Happy to do a separate session on that."

---

## Deliverability checklist (data is real?)

| Claim | Source | Confidence |
|---|---|---|
| 30 high-risk + non-adherent patients on clean baseline | Agent screen | Source baseline; recheck |
| Nancy: 9 prescribers, 8 specialties | Agent screen | Source baseline; recheck |
| Two psychiatrists on Nancy's chart | Agent screen | Source baseline; recheck |
| No cardiologist on Nancy's chart | Agent screen | Source baseline; recheck |
| Sarah (`PAT006030`): 12 providers, 7 facilities, 0 PCP | Agent screen | Source baseline; recheck |
| Sarah: adherent on every measured class (ACE-I 1.00, ICS 1.00, statin 0.978, anticoagulant 0.957) | Agent screen | Source baseline; recheck |
| Sarah: Lorazepam started 396 days after COPD (J44.9), by a one-visit anesthesiologist | Agent screen | Source baseline; recheck |
| Sarah: lisinopril 630 days dispensed into a 406-day window, two prescribers | Agent screen | Source baseline; recheck |
| Triple-whammy clinical mechanism | Source script's literature reference | Requires qualified clinical review; not validated here |
| Benzodiazepine/COPD policy example | Synthetic `Drug_Formulary_Guide.md` and `COPD_Management_Guidelines.md` | Demo content, not the customer's policy or clinical authority |
| Lorazepam prior-auth/consult example | Synthetic `Prior_Authorization_Requirements.md` | Demo rule, not a verified requirement for a real patient |
| HRRP 3% cap, six conditions | ACA Section 3025, CMS rule | Source baseline; recheck (Nancy only — Sarah is Tricare) |
| ~$15K per readmission | Source script's AHRQ HCUP attribution | Historical source claim; independently verify before presenting |

---

## Delivery rules

1. **Don't read what's on the screen.** Narrate the *meaning*, not the data.
2. **Three beats per question:** what pattern is on screen, why it matters clinically, why no human could have seen it.
3. **Pause after the punchlines.** Don't fill silence. Let it land.
4. **Soften where it's not bulletproof:** "roughly," "if she's filling that NSAID," "working-age."
5. **The close earns the time.** Step 5 is the only place you go long. Everything else is tight.
6. **End with the question. Then sit down.**

---

## What changed across drafts (lessons banked)

- Cut the BMJ citation and the PharmD checklist line — citation flex, slows the room.
- Cut the "pediatrician on a 63-year-old" headline — likely synthetic-data randomness, not bulletproof. Lead with "two psychiatrists" and "no cardiologist" instead.
- Cut the ontology-vs-semantic-model pivot from the live demo — hold for Q&A. Two pivots is one too many.
- Keep Nancy's low-adherence example separate from Sarah's reported adherence;
  show the actual returned values rather than reusing a line from another draft.
- Don't claim Sarah's insurance type — say "working-age, not Medicare" instead.
- Don't say "no PCP managing" Nancy — Family Medicine *is* on her list. Say "no cardiologist managing her heart medications" instead.
- Always run two warm-up queries first — the agent fails on cold start.
- Never ask the graph agent for `COUNT(DISTINCT)` aggregations — it can't reliably do them. Stick to list and traversal queries.
