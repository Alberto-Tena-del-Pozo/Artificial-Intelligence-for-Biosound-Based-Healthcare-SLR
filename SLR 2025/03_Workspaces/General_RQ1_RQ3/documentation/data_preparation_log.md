# Data preparation log

This document records the data-preparation decisions applied to the
final extracted dataset for the General Characteristics and RQ1–RQ3
analyses.

The authoritative data source is the `Data Extraction Check Final`
sheet of the original Excel workbook. The original workbook is treated
as read-only.

Original extracted values are preserved. Standardised, categorised,
structured, or derived analytical variables are created separately and
do not overwrite the original extraction.

Unless otherwise specified, multi-label analyses count each unique
`Study ID × analytical category` combination once. Consequently,
category frequencies for multi-label variables are not necessarily
mutually exclusive and should not be summed to infer the total number
of included studies.


## DP-001 — Targeted disorder / application normalization

Preserve the original `Targeted disorder / application domain` field.

Split multi-label entries only at top-level semicolon delimiters.
Semicolons occurring inside parentheses are preserved.

Normalize superficial textual variants, including capitalization,
typographic apostrophes, trailing punctuation, and whitespace, without
changing semantic meaning.

The resulting analytical variable is stored as
`Targeted disorder standardized`.

The original complete cell and individual RAW component are retained
alongside the standardized value.

Each Study ID is counted once per standardized disorder/application
category.


## DP-002 — Clinical/Healthcare domain derivation

Derive a higher-level `Clinical/Healthcare domain` variable from
`Targeted disorder standardized`.

The analytical domains are:

- Neurological disorders
- Respiratory disorders
- Mental health
- Sleep-related disorders
- Cardiovascular disorders
- Speech/voice and communication disorders
- Other disorders / healthcare applications

Cardiovascular and speech/voice/communication domains are retained
separately to preserve clinically meaningful distinctions.

Attention-Deficit/Hyperactivity Disorder (ADHD) is assigned to
`Other disorders / healthcare applications` rather than creating a
higher-level domain represented by a single study.

`Stroke` is assigned to `Neurological disorders`.

`Cough detection` and `Cough type classification` are assigned to
`Other disorders / healthcare applications`, as these applications
do not necessarily target a specific respiratory disorder.

All standardized disorder/application labels must have an explicit
domain mapping. Unresolved mappings are flagged for review rather than
being silently assigned to a category.


## DP-003 — Clinical or functional purpose categorization

Preserve the original `Clinical or functional purpose` field.

Split only top-level purpose components; semicolons inside parentheses
that enumerate examples or subclasses remain intact.

Standardize extracted purpose descriptions into the following
analytical categories:

- Classification
- Detection
- Screening
- Diagnosis
- Monitoring
- Severity assessment
- Risk prediction
- Prognosis
- Event detection
- Functional assessment
- Intervention

The categorization is based on the functional objective explicitly
expressed by each extracted purpose component.

A study may contribute to more than one category when distinct purposes
are explicitly reported, but each Study ID is counted only once within
the same analytical category.

Purpose components that do not match the predefined categorization
rules are assigned to `REVIEW`, causing the validation procedure to
stop for inspection rather than silently assigning an unsupported
category.


## DP-004 — Clinical Setting normalization

Preserve the original `Clinical Setting` field.

Normalize only superficial textual differences, including
capitalization, whitespace, and trailing punctuation. Semantically
different clinical settings remain separate.

`Remote Screening` is standardized as `Remote screening`.

`Not reported` is retained explicitly.

No broader clinical-setting taxonomy is imposed.

The resulting analytical variable is stored as
`Clinical Setting standardized`.


## DP-005 — Biosound modality normalization and Acquisition task derivation

Preserve the original `Biosound modality` field.

Split multi-biosound entries only at top-level semicolon delimiters.

Separate two analytical dimensions:

1. `Biosound modality standardized`, representing the type of biosound.
2. `Acquisition task standardized`, representing the acquisition task
   or recording context explicitly described in the parenthetical
   information of the extracted biosound descriptor.

For example, an extracted value such as:

`Speech (sentence reading)`

is analytically separated into:

- Biosound modality: `Speech`
- Acquisition task: `Reading / sentence production`

without modifying the original extracted value.

The acquisition-task taxonomy accommodates different recording
protocols, elicitation procedures, acoustic events, and recording
contexts.

The following analytical categories consolidate related acquisition
procedures:

- `Respiratory auscultation` includes lung and tracheal auscultation.
- `Breathing task` includes directed breathing manoeuvres, breathing
  cycles, and natural or spontaneous breathing.
- `Verbal fluency` includes semantic and phonemic verbal fluency,
  including animal-naming tasks.
- `Overnight recording / monitoring` includes overnight recording
  and monitoring protocols.
- `Sleep recording` includes sleep recordings conducted during
  daytime and night-time periods.

These categories replace narrower labels where the original
terminology did not adequately represent the acquisition protocols
reported across the included studies.

Additional explicitly reported acquisition tasks are mapped to
the corresponding analytical categories. Examples include:

- Paragraph reading → Reading / sentence production
- Counting backwards → Counting task
- Picture description → Picture description
- Single-word production → Word repetition / isolated words
- Interview responses → Clinical/conversational interview
- Conversation sounds → Spontaneous/conversational speech
- Elicited cough → Elicited cough
- Crying, laughing, or screaming → Vocalisation recording
- Clapping and daily-activity noise → Environmental sound recording
- Natural breathing → Breathing task

A single biosound component may contribute to more than one acquisition
task when multiple tasks are explicitly described.

`Not reported` is retained when the extraction explicitly indicates
that the acquisition task was not reported.

Unclassified acquisition-task descriptions are assigned to `REVIEW`;
the workflow stops if any unresolved mapping remains.

The original complete biosound cell and its individual RAW components
are retained alongside the standardised biosound modality and
acquisition-task variables.

Frequencies are calculated once per unique
`Study ID × analytical category`.


## DP-006 — Conservative Sample Size structuring

Preserve the original `Sample Size` field.

Participant counts are treated conservatively. Participants are not
automatically combined with recordings, segments/events, observations,
or follow-up duration.

The following participant-reporting statuses may be derived:

- Reported — exact
- Reported — analyzed subset
- Reported — lower bound
- Reported — complex
- Not reported

A numeric `Participant N (conservative)` is extracted only when the
extracted text supports an unambiguous participant count or explicitly
identified lower bound/analyzed subset.

Structured or multiple cohorts are not automatically aggregated into
a single participant count.

Lower bounds remain identified as lower bounds and are not interpreted
as exact sample sizes.

When the extraction explicitly reports `Participants: NR`, the study
is classified as `Not reported` and no numeric participant count is
inferred.


## DP-007 — ML paradigm normalization

Preserve the original `ML paradigm` field.

Split multi-label paradigms at top-level semicolon delimiters.

Normalize the explicit formal variant:

`Traditional ML` → `Traditional Machine Learning`

Other extracted paradigm labels are retained after general text
cleaning and are not inferred or reclassified from the reported
algorithm.

`Not reported` is retained explicitly.

A study may contribute to more than one ML paradigm, but each Study ID
is counted only once per paradigm.


## DP-008 — Algorithmic family and architectural/modelling characteristics

Preserve the original `Proposed ML algoritm` field.

The extracted descriptors contain two conceptually different types of
information and are therefore separated into two analytical dimensions:

1. `Algorithmic family`
2. `Architectural / modelling characteristic`

Algorithmic-family categories include descriptors such as:

- CNN-based
- RNN-based
- Transformer-based
- MLP / DNN-based
- Tree-based
- Tree-based ensemble
- Kernel / SVM-based
- Instance-based
- Linear model
- Graph / GNN-based
- Hybrid architecture
- Ensemble architecture
- Generative architecture
- Probabilistic model
- Similarity-based
- Extreme Learning Machine
- Weighted feature-based model
- Not reported

Architectural or modelling characteristics include, where explicitly
reported:

- Multimodal
- Attention-based
- Residual architecture
- Anchor-free
- Fusion-based
- Benchmarking
- Domain adaptation
- Few-shot learning
- Variable-length input processing
- Knowledge distillation

The original descriptor is retained alongside its analytical
classification.

A study may contribute to multiple algorithmic families and/or multiple
architectural/modelling characteristics.

Any descriptor not covered by the audited mappings causes the workflow
to stop rather than assigning an unsupported category.


## DP-009 — Primary ML task normalization

Preserve the original `Primary ML Task(s)` field.

Normalize superficial textual variants and standardize:

`Multi-class classification` → `Multiclass classification`

The final analytical categories are:

- Binary classification
- Multiclass classification
- Regression
- Detection
- Recognition

`Detection` and `Recognition` remain explicit source categories rather
than being reinterpreted as classification.

No ML task is inferred from the reported algorithm, study objective,
or outcome.

Any task descriptor outside the predefined mappings causes the workflow
to stop for inspection.

A study may contribute to more than one task, but each Study ID is
counted only once per task.


## DP-010 — Explainability normalization and XAI method extraction

Preserve the original `Explainability` field.

Normalize the general explainability dimension into the categories
explicitly represented in the extracted data:

- No explainability
- Intrinsic interpretability mechanisms
- Dedicated XAI methods

When dedicated XAI methods are explicitly reported in parentheses,
extract the individual method names into the separate `XAI method`
analytical variable.

Multiple explicitly reported XAI methods are retained separately.

No XAI method is inferred when it is not explicitly reported.

The parser accommodates the documented source spelling variant
`Dedicated XAI methdods`.

Any explainability descriptor outside the predefined categories causes
the workflow to stop for inspection.


## DP-011 — RQ2 computational-representation variables

Preserve the original values of:

- `Feature sets`
- `Additional data`

Explicit audited mapping dictionaries are used to construct two
analytical dimensions. Any RAW component not present in its
corresponding mapping causes the workflow to stop rather than assigning
an unsupported category.


### Feature sets

The `Feature sets` field describes acoustic, signal-derived,
linguistic, learned, or other computational representations used
as model inputs.

Preserve specific feature-set and representation types whenever
analytically meaningful.

Specific representations such as MFCCs, BFCCs, GFCCs, GTCCs,
Mel-spectrograms, raw waveforms, spectral features, prosodic features,
statistical features, deep embeddings, wavelet representations,
and other explicitly reported feature sets remain distinguishable.

Terminological variants and selected descriptors are consolidated
into common analytical categories where appropriate:

- `LPC cepstral coefficients` → `LPC-derived cepstral coefficients`
- `Formant features` → `Spectral features`
- `VGGish embeddings` → `Deep embeddings`
- `Wav2Vec embeddings` → `Deep embeddings`
- `YAMNet embeddings` → `Deep embeddings`

The original RAW descriptors remain preserved alongside their
standardised analytical categories. Model-specific information
therefore remains traceable despite the aggregation of learned
embeddings into a common category.

`Statistical features` is retained as a distinct analytical category.

No more specific feature category is inferred when the extraction
does not support one. Unspecified acoustic feature descriptions
remain explicitly represented as such.

`Not reported` is retained as an explicit analytical category,
distinguishing studies that do not report feature-set information
from those that report acoustic features without specifying their
characteristics.

The resulting analytical variable is stored as
`Feature set standardized` in `feature_sets_long.csv`.


### Additional data

The `Additional data` field captures supplementary information
used together with the biosound data.

Map heterogeneous additional-data components to broader analytical
families suitable for evidence synthesis:

- Clinical / assessment data
- Demographic / contextual / lifestyle data
- Physiological / electrophysiological signals
- Respiratory / sleep physiological data
- Other physiological / vital-sign data
- Motion / behavioural / device-sensor data
- Imaging / video
- Textual / linguistic data
- Behavioural descriptors
- None reported

The taxonomy comprises nine substantive analytical families and
one explicit category for the absence of reported additional data.

The specific RAW additional-data component is retained alongside its
analytical family.

`Geographical location` is categorised as
`Demographic / contextual / lifestyle data`, since it represents
contextual information rather than a physiological or
electrophysiological signal.

The mapping accommodates directly acquired measurements, derived
features, clinical assessments, contextual variables, and other
supplementary data sources.

For example:

- Speech transcripts and linguistic features derived from speech
  transcripts contribute to `Textual / linguistic data`.
- Kinematic signals, movement features, IMU-derived activity signals,
  touchscreen interaction trajectories, and device-usage measurements
  contribute to `Motion / behavioural / device-sensor data`.
- Facial action units contribute to `Behavioural descriptors`.
- Clinical assessment scores, including HADS-D scores, contribute
  to `Clinical / assessment data`.
- Heart rate variability contributes to
  `Other physiological / vital-sign data`.
- Sonar-derived respiratory effort and breathing signals contribute
  to `Respiratory / sleep physiological data`.

`None reported` is retained as an explicit analytical category rather
than being treated as a data-preparation failure.

The resulting analytical variable is stored as
`Additional data family` in `additional_data_long.csv`.


### Mapping integrity and traceability

Both transformations use explicit audited dictionaries.

Each processed output preserves:

- `Study ID`;
- the corresponding RAW component;
- the standardised analytical category or family.

The validation procedure verifies that all 92 included studies
are represented in both processed datasets.

The workflow reports the number of unique studies, the number
of observed analytical categories, and the corresponding
study-level category frequencies.

For both DP-011 variables, multi-label frequencies are calculated
once per unique `Study ID × analytical category`.

Consequently, multiple RAW descriptors assigned to the same
analytical category do not inflate study-level frequencies.

`Not reported` and `None reported` are retained explicitly.
The former identifies studies for which feature-set information
was not reported, whereas the latter identifies studies for which
no additional-data components were reported.

Neither category is interpreted as a failure of the mapping
procedure. The absence of reported information does not establish
that a particular representation or additional data source was
not used.

Both dimensions may be multi-label. Their category frequencies
are therefore not necessarily mutually exclusive and should not
be summed to infer the total number of included studies.


## DP-012 — Architectural deployment strategy normalization

Preserve the original `Architectural deployment strategy` field.

Audit of the extracted values identified a superficial typographic
variant representing the same deployment strategy:

`Edge-Cloud` → `Edge–Cloud`

No semantic regrouping or higher-level deployment taxonomy is introduced.

The standardized analytical categories are:

- Cloud
- Edge
- Edge–Cloud
- Edge–Fog–Cloud
- Federated Edge
- Local

The original extracted deployment-strategy value remains preserved
alongside the standardized analytical variable.


## DP-013 — Country of origin normalization

Preserve the original `Country of origin` field.

Audit of the extracted country values identified two cases in which
different labels represented the same country:

`UK` → `United Kingdom`

`Republic of Korea` → `South Korea`

These variants are standardized to prevent the same country from being
counted as separate categories in frequency distributions, tables, and
geographical visualizations.

No broader geographical regrouping or country-level taxonomy is
introduced. Other extracted country labels are retained unchanged.

The resulting analytical variable is stored as
`Country of origin standardized`.

The original `Country of origin` value remains preserved alongside the
standardized analytical variable.


## Processed master dataset and integrity validation

After the data-preparation decisions described above, the analytical
variables are consolidated into `data_extraction_processed.csv`.

The master dataset contains one row per included study. Multi-label
standardised values are joined with semicolon delimiters for the
study-level representation, while the corresponding long-format files
remain available for multi-label frequency distributions,
cross-tabulations, and relationship analyses.

Completely empty `Unnamed:*` spreadsheet-artifact columns are removed
only from the processed copy. The original Excel workbook remains
unchanged.

The processed master dataset incorporates the following 18
standardised or derived analytical variables:

- `Country of origin standardized`
- `Targeted disorder standardized`
- `Clinical/Healthcare domain`
- `Clinical purpose standardized`
- `Clinical Setting standardized`
- `Biosound modality standardized`
- `Acquisition task standardized`
- `ML paradigm standardized`
- `Algorithmic family`
- `Architectural / modelling characteristic`
- `Primary ML task standardized`
- `Explainability standardized`
- `Feature set standardized`
- `Additional data family`
- `XAI method(s)`
- `Participant reporting status`
- `Architectural deployment strategy standardized`
- `Participant N (conservative)`

Final validation requires:

- exactly 92 rows;
- exactly 92 unique Study IDs;
- no duplicated Study IDs;
- correspondence between the processed and original Study IDs;
- presence of all 18 expected derived analytical variables;
- preservation of all original extraction columns, except completely
  empty spreadsheet-artifact columns.

The validated processed master dataset contains 92 studies
and 49 variables, including 18 standardised
or derived analytical variables.

No non-empty original extraction column was lost during processing.

**Data-preparation integrity status: PASS.**
