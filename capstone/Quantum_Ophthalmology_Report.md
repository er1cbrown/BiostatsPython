# Quantum Computing and Ophthalmology

## A Comprehensive Evidence Review and Capstone Analysis

**Author:** Eric Brown  
**Program:** Meharry Medical College — School of Applied Computational Sciences  
**Date:** December 9, 2026  
**Companion deliverable:** `Meharry_Health_Systems_Capstone_Final.pptx` (32 slides)

---

## Executive summary

Quantum computing (QC) is regularly described as a coming revolution for medicine, and ophthalmology is one of the specialties most often named as an early beneficiary. The claim is plausible: eye care generates high-dimensional images, genomic and clinical data, and difficult optimization problems, all of which are natural targets for quantum methods. But the evidence is much thinner than the rhetoric. After reviewing every quantum-and-eye-care source available in this project — two primary methods papers, two ophthalmology commentaries, five adjacent medical/quantum reviews, the MSBD 515 quantum-kernel work, and our own capstone analyses — the defensible conclusion is:

> **Quantum computing has produced encouraging proof-of-concept results in ophthalmology, but no study has demonstrated a clinical or computational advantage over a strong classical baseline, on real quantum hardware, with external validation.**

The strongest primary eye-care result is Ara et al. (2025), a hybrid ResNet-50 plus 8-qubit variational quantum classifier that reached 80.96% balanced accuracy on five-class diabetic retinopathy (DR) grading of the APTOS 2019 dataset. That is a real and useful result, but it was obtained on a classical simulator, on a single dataset, with a severe-class recall of only 54.9%. Gandhi et al. (2025) report 96% accuracy, 94% sensitivity, and AUC 0.97 for multi-modal glaucoma diagnosis, but their "quantum-enhanced" component is a quantum-**inspired** unitary compression layer, not a qubit circuit. Naick et al. (2022), as summarized by Masalkhi et al. (2024), reached 0.95 accuracy on a binary OCT task with a two-qubit circuit; Topaloglu (2023) reported a 2.07% accuracy gain from a quanvolutional network. Both are small, simulation-based demonstrations.

Our own two-qubit experiment points in the same cautious direction. On a 420-patient clinic table, a ZZ feature-map quantum kernel with an SVM reached 0.924 accuracy but only 0.438 recall (7 of 16 positive cases), while a classical RBF SVM reached 0.933 accuracy and 0.625 recall (10 of 16) on the same rows. A majority-class rule already reached 0.866 accuracy. Quantum did not win, and the gap was largest on the metric that matters clinically — recall of the disease class.

The capstone's clinical-record analysis explains why. Across 283,893 retinal-disorder records, the six diagnostic groups are nearly identical on age, blood pressure, BMI, fasting glucose, HbA1c, diabetes duration, and intraocular pressure. A quantum kernel cannot extract signal that the data do not contain. The binding constraint in this project is not computational power; it is data quality, label validity, class imbalance, leakage control, and validation.

This report therefore treats quantum ophthalmology as a **research program with genuine long-term potential and a short-term evidence gap**. It separates what is established, what is promising, and what is speculative; explains the methods in plain language; reviews every relevant source; reports our own negative result honestly; and proposes a validation-first roadmap.

---

## 1. Scope, sources, and method

### 1.1 What this report covers

The report covers the intersection of quantum computing and ophthalmology:

- quantum hardware, algorithms, and machine-learning methods that have been applied to eye disease;
- the eye diseases, datasets, and clinical tasks that have been studied;
- the evidence for and against clinical benefit;
- the methodological traps that make quantum eye-care results look stronger than they are;
- our own quantum and ophthalmology analyses, including the negative result;
- a practical roadmap for researchers, clinicians, and health-system leaders.

It also includes the minimum quantum-computing background needed to evaluate claims critically, because most eye-care readers will not have a physics background and most quantum readers will not know DR grading, OCT, or glaucoma screening.

### 1.2 Source inventory

The report is based on the following sources, all present in the project directory and read in full or in the relevant sections:

| Source | Type | Role in this report |
|---|---|---|
| Ara, Mishra, Bali & Yenkikar (2025), *MethodsX* 15:103605 | Primary methods paper | ResNet-50 + 8-qubit VQC for five-class DR |
| Gandhi et al. (2025), *AppliedMath* 5:82 | Primary methods paper | Multi-modal glaucoma with a quantum-inspired layer |
| Masalkhi, Ong, Waisberg & Lee (2024), *Eye* 38:2857–2858 | Commentary | Summary of Naick et al. and Topaloglu; ophthalmology framing |
| Khurana (2024), *Indian Journal of Ophthalmology* 72(10):1531 | Letter | Quantum fundamentals and proposed ophthalmic uses |
| Chow (2024), *Medical Sciences* 12:67 | Review | QC in medicine: algorithms, imaging, barriers |
| Nassir et al. (2025), *npj Genomic Medicine* 10:80 | Review | QC and precision medicine; multi-omics; regulation |
| Ray et al. (2025), *Computational and Structural Biotechnology Journal* 27:5234–5251 | Review | Explainable AI + QC; NISQ; interpretability methods |
| Ayyad, Kim & Allencherril (2026), *JAHA* 15:e047431 | Viewpoint | "Promise and prudence" in cardiovascular medicine |
| Wang, Wu, Lee, Hong & Tseng (2025), *Journal of Cheminformatics* 17:77 | Educational article | Qiskit vs PennyLane; quantum chemistry |
| Brown (2026), *Quantum Machine Learning for Tabular Data Analysis* (MSBD 515) | Course paper | Quantum kernels, VQCs, QPCA for tabular data |
| `quantum_kernel.py`; `PDB_Final_Exam.ipynb` | Our code | Two-qubit ZZ kernel experiment and capstone integration |
| APTOS 2019; EyePACS 2015; ODIR-2019; PDB multimodal dataset | Datasets | Image and clinical context |
| `Meharry_Health_Systems_Capstone_Final.pptx` | Our deliverable | Integrated visual summary |

Foundational method papers — Havlíček et al. (2019), Schuld and Killoran (2019), Cerezo et al. (2021), and Lloyd et al. (2014) — are cited through the MSBD 515 paper and the reviews, and are listed in the references.

### 1.3 Evidence grading

The report uses a simple four-level scale:

| Level | Meaning | Examples in this review |
|---|---|---|
| **A — Primary, peer-reviewed, quantitative** | New experiment with data and metrics | Ara et al. (2025); Gandhi et al. (2025) |
| **B — Secondary quantitative summary** | Results reported inside a commentary or review | Naick et al. (2022); Topaloglu (2023) as summarized by Masalkhi et al. (2024) |
| **C — Review, commentary, or viewpoint** | Synthesis or opinion, no new experiment | Masalkhi et al. (2024); Khurana (2024); Chow (2024); Nassir et al. (2025); Ray et al. (2025); Ayyad et al. (2026); Wang et al. (2025) |
| **D — Our own analysis** | Capstone experiment, not externally peer-reviewed | Two-qubit kernel on clinic data; PDB/APTOS/EyePACS/ODIR EDA |

No source in this project reaches a level that would justify clinical deployment.

### 1.4 What this report does not do

- It does not claim that quantum computers are clinically useful in eye care today.
- It does not perform a statistical meta-analysis; the studies use different datasets, tasks, and metrics.
- It does not re-run the published models. Our own experiment is small and is reported as such.
- It is not medical advice.

---

## 2. Quantum computing: the minimum needed to judge eye-care claims

### 2.1 Bits, qubits, and the three quantum resources

A classical bit is 0 or 1. A qubit is a two-level quantum system that can be in a **superposition** of 0 and 1. When several qubits are **entangled**, their joint state cannot be factorized into independent per-qubit states. **Interference** allows amplitudes to add or cancel so that the probability of a correct outcome is amplified. Measurement collapses the state to a definite outcome, and the result is probabilistic. These three resources — superposition, entanglement, and interference — are what quantum algorithms exploit.

The price is fragility. Qubits lose their quantum behavior through **decoherence** caused by the environment. This is why quantum error correction is central, and why today's devices are described as noisy intermediate-scale quantum (NISQ) machines.

### 2.2 Circuits, gates, and measurement

A quantum circuit is a sequence of gates applied to qubits, followed by measurement. Single-qubit gates include the Pauli gates (X, Y, Z), the Hadamard gate (which creates superposition), and rotations such as Rx, Ry, and Rz. Two-qubit entanglers include CNOT, CZ, and SWAP. An algorithm is a circuit plus a classical post-processing rule.

For machine learning, the circuit usually has three parts:

1. **Encoding:** classical data are mapped into a quantum state (angle embedding, amplitude embedding, or a feature map such as ZZ).
2. **Processing:** a parameterized circuit, often with entangling layers, transforms the state.
3. **Measurement:** expectation values or bitstring probabilities become features or predictions.

The number of qubits, the circuit depth, and the two-qubit gate fidelity determine what can be run reliably.

### 2.3 The NISQ era

Current gate-based devices typically hold tens to a few hundred physical qubits, with two-qubit gate fidelities that are high but not perfect. Error rates, connectivity constraints, and limited coherence times restrict circuit depth. Error mitigation helps but is not a substitute for fault tolerance. Practical fault-tolerant quantum computing remains a long-term goal. For eye-care researchers, this means:

- today's experiments are almost always **simulated** on classical hardware (for example, PennyLane's `default.qubit` or Qiskit's simulators);
- when real hardware is used, the circuit is small and the number of shots is limited;
- claims of "quantum advantage" must be read as claims about a **specific task, dataset, and baseline**, not about medicine in general.

### 2.4 Software and hardware landscape

Nassir et al. (2025) tabulate the major platforms: D-Wave (quantum annealing, 5,000+ qubits), IBM (superconducting gate-based, 100–1,000+ qubits), Google (superconducting, ~100 qubits), trapped-ion systems from Quantinuum and IonQ (tens of qubits), neutral-atom systems from PASQAL and QuEra (~100–280 qubits), and topological approaches still under investigation. Wang et al. (2025) compare the two dominant programming environments:

- **Qiskit** (IBM): strong for education, a web-based graphical interface, compact code, and access to IBM hardware.
- **PennyLane** (Xanadu): strong for research, fine-grained parameter control, automatic differentiation, and access to multiple hardware backends.

Most quantum eye-care papers use PennyLane or Qiskit simulators. The choice of framework is not clinically meaningful; the choice of encoding, baseline, and validation is.

### 2.5 A taxonomy of quantum methods

Table 1 summarizes the main quantum methods and their relevance to eye care.

**Table 1. Quantum methods and eye-care relevance**

| Method | What it does | Eye-care use today | Evidence level |
|---|---|---|---|
| Quantum kernel / QSVM | Computes similarity in a quantum feature space; classical SVM does the classification | Small tabular or image-feature tasks | Proof-of-concept (B/D) |
| Variational quantum classifier (VQC) | Parameterized circuit trained by a classical optimizer | Hybrid image classification (Ara et al.) | Proof-of-concept (A) |
| Quanvolutional neural network | Quantum circuit transforms image patches before a classical network | Fundus image classification (Topaloglu) | Proof-of-concept (B) |
| Quantum annealing | Solves combinatorial optimization as an energy-minimization problem | Screening scheduling, feature selection | Speculative for eye care |
| Quantum PCA | Extracts principal components via phase estimation | Dimensionality reduction for multi-omic data | Speculative; data-loading bottleneck |
| Quantum generative models | Learns a quantum state that can generate samples | Synthetic retinal images, privacy-preserving data | Early research |
| Quantum simulation | Simulates quantum systems | Phototransduction, rhodopsin, drug binding | Long-term |
| Quantum sensing | Uses quantum coherence for precision measurement | Magnetocardiography analog; potential ophthalmic sensing | Nearest-term quantum technology |

---

## 3. Quantum machine learning for ophthalmology

### 3.1 Quantum kernels and quantum support vector machines

A quantum kernel is the inner product between two data points after they have been mapped into a quantum feature space. If the map is \(\phi(x)\), the kernel is \(K(x_i,x_j)=|\langle\phi(x_i)|\phi(x_j)\rangle|^2\). A classical support-vector machine can use this kernel as a precomputed similarity matrix. The approach is attractive because it can represent decision boundaries that are hard to express classically, and because the quantum part is a fixed circuit rather than a trained one.

Havlíček et al. (2019) and Schuld and Killoran (2019) established the theoretical basis. The practical caveat is data loading: encoding a large classical dataset into a quantum state can cost more than the classical computation it replaces. On small tables, the kernel is a legitimate experiment; on 283,893-row clinical datasets, it is not yet practical.

### 3.2 Variational quantum classifiers

A VQC encodes the input, applies a parameterized circuit, measures, and uses a classical optimizer to update the circuit angles. Cerezo et al. (2021) review the family and its obstacles: barren plateaus (vanishing gradients), noise, and the difficulty of training deep circuits. Ara et al. (2025) is the clearest eye-care example: an 8-qubit, 6-layer VQC with RY–RZ rotations and ring-style entanglement, fed by a compressed ResNet-50 feature vector.

### 3.3 Quanvolutional and hybrid quantum-classical networks

A quanvolutional layer applies a small quantum circuit to local image patches, producing feature maps for a classical network. Topaloglu (2023) used this idea on 128×128 fundus images and reported a 2.07% accuracy improvement and a 1.979× reduction in the loss function relative to a classical comparator. The experiment was simulated on a CPU with PennyLane, so the result is a statement about the algorithm, not about quantum hardware.

Most current eye-care work is **hybrid**: a classical convolutional network extracts features, a quantum layer processes a low-dimensional projection, and a classical head classifies. This is the architecture used by Ara et al. (2025), and it is the most realistic near-term pattern.

### 3.4 Quantum annealing and optimization

Annealing machines solve optimization problems by mapping them to an energy landscape. In eye care, the plausible uses are not image classification but **operations**: scheduling screening appointments, allocating scarce imaging capacity, selecting feature subsets, or optimizing treatment plans. These are real problems, but the evidence in ophthalmology is essentially absent; the case is analogical, drawn from logistics and drug discovery.

### 3.5 Quantum principal component analysis

Quantum PCA treats the covariance matrix of features as a quantum state and uses phase estimation to extract principal components (Lloyd et al., 2014). On a small spreadsheet extract, classical PCA is sufficient, and the quantum version requires a data-loading procedure that most clinical datasets do not provide. For multi-omic precision medicine, the long-term case is stronger than for a single fundus image.

### 3.6 Quantum generative models

Quantum generative models could, in principle, learn a distribution over retinal images or clinical records and generate synthetic samples. The eye-care motivation is data scarcity and privacy: synthetic minority-class images could address the severe class imbalance in DR datasets. This remains early-stage research, and no validated ophthalmic generative model was identified in this review.

### 3.7 The data-encoding bottleneck

Every quantum machine-learning method must load classical data into a quantum state. Angle embedding uses one rotation per feature and is shallow but limited; amplitude embedding can encode \(2^n\) values in \(n\) qubits but requires an expensive state-preparation circuit. For images, the number of pixels is far larger than the number of reliable qubits. This is why current eye-care papers compress images aggressively — Ara et al. project 2,048 ResNet features down to 8 values for 8 qubits — and why the quantum layer often sees only a handful of numbers. The compression, not the quantum circuit, may be doing most of the work.

---

## 4. Why ophthalmology is a candidate — and why it is hard

### 4.1 Disease burden and screening gaps

Retinal disease is a leading cause of preventable blindness. Diabetic retinopathy affects roughly one in three people with diabetes and is the leading cause of vision loss in working-age adults. Glaucoma is a progressive optic neuropathy and the second leading cause of blindness worldwide; Gandhi et al. (2025) cite more than 76 million affected people, projected to exceed 111 million by 2040. Age-related macular degeneration (AMD) is the leading cause of central vision loss in older adults. Retinal vein occlusion (RVO) is less common but visually significant.

Screening is the bottleneck. Many patients are diagnosed only after symptoms appear, and specialist capacity is unevenly distributed. Any technology that improves early detection or triage could have large public-health value — which is why quantum computing attracts attention.

### 4.2 Data modalities

Ophthalmology is data-rich:

- **Fundus photography** — color images of the retina, used for DR, glaucoma, and AMD screening.
- **Optical coherence tomography (OCT)** — cross-sectional retinal imaging, central to macular disease and glaucoma.
- **Visual fields and perimetry** — functional testing, especially for glaucoma.
- **Intraocular pressure and biometry** — structural and physiologic measurements.
- **Clinical and laboratory data** — HbA1c, glucose, blood pressure, BMI, lipids, renal function.
- **Genomics and multi-omics** — inherited retinal dystrophies, AMD risk, glaucoma risk.
- **Longitudinal visit data** — progression, treatment response, adherence.

This heterogeneity is both an opportunity (multi-modal fusion) and a problem (data integration, missingness, different scales).

### 4.3 What classical AI already achieves

Classical deep learning is the incumbent, and it is strong. In this project:

- A binary DR ResNet-50 baseline reported AUC ≈ 0.92.
- An eight-class eye-disease CNN reported ≈ 93.8% test accuracy on its own dataset.
- An external ODIR-2019 multi-label benchmark using SwAV reported mean AUC 0.886 (myopia 1.00; hypertension 0.585).
- Ara et al. (2025) compare their hybrid model with a Swin Transformer (76.35% accuracy, 71.23% balanced accuracy) and an Inception-ResNet-v2 model (82.18% accuracy, balanced accuracy not reported).

Any quantum claim must be measured against these baselines, not against a straw man.

### 4.4 Where quantum might add value

The defensible long-term cases are:

1. **Small-sample, high-dimensional multimodal learning.** Quantum kernels can represent complex similarity structures with few parameters; a combined OCT + genomic + clinical model is a plausible target.
2. **Feature-space augmentation.** A quantum feature map can create correlations that a classical kernel cannot easily express; this is the Havlíček–Schuld–Killoran promise.
3. **Optimization of screening operations.** Annealing or quantum-inspired optimization for scheduling and resource allocation, not diagnosis.
4. **Molecular simulation and drug discovery.** AMD, glaucoma, and inherited retinal disease all involve molecular targets; quantum chemistry is the most mature quantum application outside cryptography.
5. **Quantum sensing.** Precision measurement is the nearest-term quantum technology; Ayyad et al. (2026) note that quantum magnetocardiography already approaches clinical performance in cardiology. An ophthalmic analog is speculative but not absurd.
6. **Privacy and security.** Quantum key distribution and post-quantum cryptography for tele-ophthalmology and genomic data.
7. **Genomics.** Polygenic risk scores and rare-variant interpretation for retinal disease; Nassir et al. (2025) describe hybrid quantum-classical workflows for variant prioritization.

### 4.5 Where quantum is unlikely to help soon

- **Routine fundus classification at population scale.** Classical CNNs are mature, cheap, and well validated; loading millions of images into a quantum state is not feasible.
- **Replacing the classical backbone.** Current hybrid models still depend on ResNet or ViT feature extraction; the quantum layer is a small add-on.
- **Real-time clinical deployment.** NISQ hardware is noisy and access is limited; simulators are classical computers.
- **Fixing bad data.** As the capstone shows, near-identical clinical distributions across diagnoses cannot be rescued by a more expressive model.

**Table 2. Our capstone datasets and what they reveal**

| Dataset | Size | Task | Key finding |
|---|---|---|---|
| PDB multimodal retinal disorders | 283,893 records, 37 columns | Six-class retinal disorder | Only `medications` missing (50.1%); clinical variables nearly identical across classes |
| APTOS 2019 | 3,662 images | Five-grade DR | Grade 0 = 49.3%; referable (≥2) = 40.6%; imbalance 9.4× |
| EyePACS 2015 | 35,126 images | Five-grade DR | Grade 0 = 73.5%; referable = 19.6%; imbalance 36.5×; left/right exact agreement 87.2% |
| Health-system visits | 1,031 visits, 420 patients | Diabetes/BP control | HbA1c mean 7.6; only 31.3% controlled <7%; 59.9% with SBP ≥130 |
| ODIR-2019 | 3,353 patients, 8 labels | Multi-label ocular disease | SwAV mean AUC 0.886; hypertension AUC 0.585 |

---

## 5. Evidence review: quantum and eye care

### 5.1 Naick et al. (2022): a two-qubit OCT classifier

Masalkhi et al. (2024) summarize Naick et al. as the first application of QC to neural-network classification of ophthalmic disease. The task was binary classification of OCT images into normal versus abnormal, covering macular drusen, choroidal neovascularization, and diabetic macular edema. The model used PennyLane with a two-qubit QNode layer and a hybrid quantum-classical architecture. It was trained on 918 labeled scans (414 normal, 504 abnormal) and validated on 302 scans (97 normal, 205 abnormal). Reported accuracy was **0.95**. The authors planned a four-class, four-qubit extension.

**Strengths:** clinically meaningful task; clear normal/abnormal endpoint; reasonable test set for a proof of concept.  
**Limitations:** binary task; two qubits; no external validation; no comparison with a modern CNN in the summary; the result is a secondary report inside a commentary.

### 5.2 Topaloglu (2023): a quanvolutional fundus classifier

Topaloglu (2023), also summarized by Masalkhi et al. (2024), used fundus images from 1,000 patients, downsampled to 128×128, to classify AMD, cataracts, DR, glaucoma, hypertension, and pathological myopia. The model was a **quanvolutional neural network**: quantum circuits modify pixel values before classical network processing. It was simulated with PennyLane on an Intel i7 CPU using the Adam optimizer and sparse categorical cross-entropy. Reported gains were **2.07% higher accuracy** and a **1.979× reduction in the loss function** compared with traditional computing methods. The work is a preprint.

**Strengths:** multi-disease fundus task; explicit quanvolutional architecture; reported both accuracy and loss.  
**Limitations:** preprint; simulated on a CPU; downsampling to 128×128 discards clinically relevant detail; no external validation; the comparator is not fully described in the summary.

### 5.3 Ara et al. (2025): ResNet-50 + 8-qubit VQC for five-class DR

This is the most detailed primary eye-care study in the project. Ara et al. propose a hybrid quantum-classical framework for five-class DR severity classification on APTOS 2019 (3,662 images; 745 in the reported test evaluation).

**Architecture.** A pretrained ResNet-50 extracts a 2,048-dimensional feature vector. A four-stage dense projection reduces it progressively: 2,048 → 1,024 → 512 → 256 → 8, with ReLU, batch normalization, and dropout (50%, 40%, 30%). The 8-dimensional vector is angle-embedded into an **8-qubit, 6-layer variational quantum circuit** with parameterized RY–RZ gates and ring-style entanglement. A measurement layer feeds a classical classifier. The quantum layer adds roughly 300–400 trainable parameters. Class imbalance is addressed with stratified splits and a weighted sampler; training uses mixed precision and OneCycleLR.

**Results.** The model reached **80.2% test accuracy** and **80.96% balanced accuracy**. Per-class performance:

| Class | Accuracy | Precision | Recall | F1 | Support |
|---|---:|---:|---:|---:|---:|
| No DR (0) | 97.51% | 0.972 | 0.975 | 0.973 | 361 |
| Mild DR (1) | 85.14% | 0.759 | 0.851 | 0.802 | 74 |
| Moderate DR (2) | 86.0% | 0.834 | 0.860 | 0.847 | 200 |
| Severe DR (3) | 54.9% | 0.875 | 0.549 | 0.674 | 51 |
| Proliferative DR (4) | 81.36% | 0.774 | 0.813 | 0.793 | 59 |
| Macro average | — | 0.843 | 0.809 | 0.818 | 745 |
| Weighted average | — | 0.891 | 0.889 | 0.888 | 745 |

**Comparisons.** On the same APTOS dataset, a Swin Transformer reached 76.35% accuracy and 71.23% balanced accuracy; an Inception-ResNet-v2 model reached 82.18% accuracy but did not report balanced accuracy. The hybrid model's main weakness is Severe DR recall (54.9%), attributed to class scarcity (51 samples) and visual overlap with Moderate DR.

**Critical appraisal.** The result is genuinely competitive on balanced accuracy, and the reporting is unusually complete (per-class metrics, confusion matrix, training curves). But:

- The quantum circuit was **simulated on `default.qubit`**, not run on quantum hardware.
- The study uses a **single dataset** (APTOS 2019); the authors explicitly call for EyePACS, IDRiD, and MESSIDOR validation.
- The quantum layer sees only **8 numbers** derived from a classical ResNet; most of the representational work is classical.
- There is **mild overfitting** after epoch 30.
- There is no external validation, no calibration analysis, and no prospective clinical evaluation.

### 5.4 Gandhi et al. (2025): multi-modal glaucoma with a quantum-inspired layer

Gandhi et al. propose a multi-modal glaucoma framework combining fundus images (CNN), OCT scans (vision transformer), and clinical biomarkers, fused with adaptive weights. Their "quantum-enhanced" component is a **quantum-inspired unitary transformation** that compresses the fused feature vector. The reported performance is **96% accuracy, 94% sensitivity, and AUC 0.97**, with a claimed reduction in computational complexity from \(O(n^2)\) to \(O(\log n)\) and a **40% reduction in FLOPs**.

**Critical appraisal.** This is an important paper for the capstone because it shows the multi-modal direction, but it should not be read as evidence for quantum computing in ophthalmology. The "quantum-enhanced layer" is a mathematical unitary transformation implemented on classical hardware — a quantum-**inspired** compression layer, not a qubit circuit. The 96% accuracy is a classical multi-modal result. That does not diminish the engineering contribution; it changes the interpretation. The paper is best cited as evidence that multi-modal fusion and efficient compression matter, not as evidence that quantum hardware improves glaucoma diagnosis.

### 5.5 Masalkhi et al. (2024): the ophthalmology commentary

Masalkhi et al. provide the most accessible framing of quantum ophthalmology. They explain qubits, superposition, and entanglement; describe QC's potential to improve OCT, CT, and MRI processing; discuss earlier and more accurate detection; and highlight personalized medicine, rare ophthalmic genetic disease, and drug discovery. They summarize Naick et al. and Topaloglu, and they conclude that QC could improve disease classification and management for DR and AMD.

As a commentary, it is valuable for orientation but not for effect sizes. Its claims are appropriately hedged ("could," "potential"), and it does not assert clinical readiness.

### 5.6 Khurana (2024): the clinical letter

Khurana explains QC for ophthalmologists and proposes several uses: simulating retinal processes, deciphering genetic predispositions, optimizing personalized interventions, simulating light particles in the eye to advance imaging, and accelerating retinal-scan analysis for glaucoma and macular degeneration. The letter is explicit about the barriers: robust hardware, error correction, ethical handling of patient data, and interdisciplinary collaboration. It contains no experiments and should be read as a call to explore, not as evidence of benefit.

### 5.7 Adjacent evidence from medicine

Several sources inform the translation question without being ophthalmology-specific:

- **Chow (2024)** reviews QC in medicine: drug discovery, molecular modeling, genomics, diagnostics, quantum-enhanced imaging, Monte Carlo dose calculation, and radiotherapy optimization. It emphasizes hardware limits, scalability, and integration barriers, and projects mainstream clinical adoption only after continued cost and technology improvements.
- **Nassir et al. (2025)** review QC and precision medicine: multi-omic integration, biomarker discovery, quantum machine learning for disease prediction, protein folding, generative drug design, gene-network inference, and variant prioritization. They identify hardware constraints (tens to hundreds of qubits), decoherence, algorithm scalability, data standardization, reproducibility, regulation, and privacy as the main barriers.
- **Ray et al. (2025)** review explainable AI plus QC. They introduce a taxonomy of hybrid and quantum-explainable approaches, evaluate NISQ hardware and encoding constraints, and compare SHAP, LIME, QSHAP, QLRP, and TSBA. Their case studies (doxorubicin cardiotoxicity and pre-symptomatic IBD flare forecasting) are not ophthalmic, but the interpretability problem is directly relevant: a quantum model that cannot explain its output will not be trusted by clinicians or regulators.
- **Ayyad et al. (2026)** provide the most useful cautionary frame. In cardiovascular medicine, they distinguish **quantum sensing**, which already approaches clinical performance (for example, quantum magnetocardiography), from **quantum computing**, which remains aspirational. They state that no QC study in cardiovascular medicine has demonstrated quantum advantage, and they separate near-term (1–5 years), mid-term (5–10 years), and long-term (>10 years) applications. Ophthalmology should adopt the same discipline.
- **Wang et al. (2025)** compare Qiskit and PennyLane for quantum computing and quantum chemistry. Their practical conclusion — PennyLane for flexible research, Qiskit for education and a gentler learning curve — is useful for teams building capacity.

### 5.8 Our capstone experiment: a two-qubit kernel on clinic data

Our own experiment is deliberately modest and is reported as a methods benchmark, not a clinical claim.

**Design.** `quantum_kernel.py` implements a two-qubit ZZ feature map with two repetitions. The kernel entry is the probability of measuring `00` after one row's feature map and the adjoint of another's, following Havlíček et al. (2019) and Schuld and Killoran (2019). A classical SVM uses the precomputed kernel. The comparisons are a classical RBF SVM on the same two scaled columns and a majority-class rule. Features are scaled to [0, π] using the training fold only. The clinic table uses one row per patient (most recent visit with HbA1c), features **glucose (mg/dL)** and **BMI**, and the label **HbA1c ≥ 9%** (uncontrolled diabetes). The notebook variant applies the same kernel to PDB `fasting_glucose` and `bmi` for DR, capped at 500 stratified rows; that cell has no saved output because the full dataset was not available at run time.

**Results.**

**Table 3. Two-qubit quantum kernel versus classical baselines (clinic table)**

| Model | Accuracy | Balanced accuracy | DR recall | Caught |
|---|---:|---:|---:|---:|
| Quantum ZZ kernel + SVM | 0.924 | 0.719 | 0.438 | 7 of 16 |
| Classical RBF SVM | 0.933 | 0.803 | 0.625 | 10 of 16 |
| Majority class | 0.866 | — | — | — |

**Interpretation.**

- The quantum kernel was **not** better than the classical RBF SVM on any reported metric.
- The clinically important metric, recall of the positive class, was **0.438 versus 0.625** — the quantum model missed 9 of 16 positive cases, the classical model missed 6.
- The majority-class rule already reached 0.866 accuracy, which is why accuracy alone is a poor guide in imbalanced data.
- The test set contains only 16 positive cases, so the confidence intervals are wide; this is a signal for further study, not a definitive ranking.
- The experiment uses a **simulator**, two features, and a handful of qubits. It is a fair test of the method on this table, not a test of quantum hardware.

**Table 4. Summary of quantum eye-care evidence**

| Study | Task | Data | Quantum component | Reported result | Hardware/validation |
|---|---|---|---|---|---|
| Naick et al. (2022) | Normal vs abnormal OCT | 918 train / 302 test | 2-qubit QNode (PennyLane) | Accuracy 0.95 | Simulated; no external validation |
| Topaloglu (2023) | Multi-disease fundus | 1,000 patients, 128×128 | Quanvolutional NN | +2.07% accuracy; 1.979× loss reduction | Simulated on CPU; preprint |
| Ara et al. (2025) | Five-class DR | APTOS 2019, 745 test | ResNet-50 + 8-qubit VQC | 80.2% accuracy; 80.96% balanced accuracy | Simulated (`default.qubit`); single dataset |
| Gandhi et al. (2025) | Glaucoma | Fundus + OCT + clinical | Quantum-inspired unitary compression | 96% accuracy; 94% sensitivity; AUC 0.97 | Classical implementation; not a qubit circuit |
| Our capstone (2026) | Uncontrolled diabetes (HbA1c ≥9%) | 420-patient clinic table, 16 positive test cases | Two-qubit ZZ kernel + SVM | 0.924 accuracy; 0.719 balanced; 0.438 recall | Simulator; small test set |

---

## 6. Synthesis: what the evidence actually supports

### 6.1 What is established

- Quantum machine-learning methods can be implemented for eye-care tasks and can produce competitive-looking numbers on small datasets.
- Hybrid quantum-classical architectures (classical feature extractor + quantum layer) are the dominant and most practical pattern.
- Quantum sensing is closer to clinical use than quantum computing, at least in cardiology; the ophthalmic analog is unproven.
- Data encoding, noise, and limited qubit counts constrain what can be tested today.

### 6.2 What is promising but unproven

- Quantum kernels for small, high-dimensional multimodal eye data (OCT + genomics + clinical).
- Quanvolutional feature extraction for retinal images.
- Quantum optimization for screening operations.
- Quantum simulation for ophthalmic drug discovery and phototransduction.
- Quantum-safe privacy for tele-ophthalmology and genomic data.

### 6.3 What is speculative

- Routine quantum-only DR or glaucoma diagnosis.
- Real-time quantum inference in a clinic.
- Quantum advantage on population-scale screening.
- Whole-eye or whole-visual-system simulation.
- Clinical deployment of any current quantum eye-care model.

### 6.4 The metric problem

Accuracy is misleading in imbalanced eye data. In our image EDA, APTOS is 49.3% grade 0 and EyePACS is 73.5% grade 0; referable disease is 40.6% and 19.6%, respectively. A model that predicts the majority class can look good on accuracy while missing the patients who need referral. The correct metrics are balanced accuracy, per-class recall, F1, and — for ordinal DR grading — quadratic weighted kappa (QWK; Cohen, 1968; Wilkinson et al., 2003). Ara et al. report balanced accuracy and per-class metrics, which is a strength; many quantum papers do not.

### 6.5 The baseline problem

A quantum result is only meaningful relative to a strong classical baseline on the same data and split. Our experiment shows why: the quantum kernel's 0.924 accuracy looks impressive until it is compared with the RBF SVM's 0.933 and the majority rule's 0.866. Ara et al. do compare with Swin and Inception-ResNet-v2, which is good practice; the comparison would be stronger with a well-tuned classical ResNet-50 on the identical split.

### 6.6 The data problem

The capstone's clinical-record analysis is the clearest illustration. Across 283,893 records and six diagnoses, the group means are nearly identical:

- age 46.41–46.78 years;
- systolic BP 144.59–144.82 mmHg;
- diastolic BP 78.36–78.91 mmHg;
- BMI 28.00–28.06;
- fasting glucose 82.4–83.0 mg/dL;
- HbA1c 7.15–7.20%;
- diabetes duration 5.07–5.14 years;
- intraocular pressure 14.98–15.10 mmHg.

DR versus Normal is equally flat: BMI 28.047 vs 28.035; never-smokers 49.94% vs 50.02%; hypertension 59.75% vs 60.07%. When the inputs do not separate the labels, no model — classical or quantum — can reliably classify. This is a **data-signal** problem, not a **compute** problem.

### 6.7 The hardware problem

The published eye-care models are simulated. Ara et al. explicitly state that the quantum circuit is simulated on classical hardware, restricting scalability and real-time deployment; they call for implementation on actual quantum hardware. Nassir et al. and Ayyad et al. describe the same constraints: limited qubit counts, decoherence, error rates, and the need for fault tolerance. Until hardware improves, "quantum ophthalmology" is mostly **quantum-inspired classical computing** or **small-circuit simulation**.

### 6.8 The translation problem

Clinical translation requires more than accuracy: calibration, external validation, prospective trials, workflow integration, regulatory approval, cost-effectiveness, and equity. None of the quantum eye-care studies in this review reports a prospective clinical evaluation. The field is at the proof-of-concept stage.

---

## 7. Capstone integration: data quality before quantum advantage

### 7.1 The clinical-record dataset

The PDB multimodal retinal-disorder dataset contains 283,893 records and 37 columns across six diagnoses: Normal 141,762 (49.9%), DR 71,070 (25.0%), Glaucoma 28,503 (10.0%), AMD 22,552 (7.9%), hypertensive retinopathy 11,582 (4.1%), and RVO 8,424 (3.0%). The Normal/RVO imbalance is 16.8×. Only `medications` is incomplete (142,206; 50.1%), filled as "None/Not Using Meds"; every clinical measurement is populated. The problem is not missingness but weak separation.

### 7.2 The retinal-image datasets

APTOS 2019 has 3,662 images; grade 0 is 49.3%, and referable disease (grade ≥2) is 40.6%; the imbalance ratio is 9.4×. EyePACS 2015 has 35,126 images; grade 0 is 73.5%, referable disease is 19.6%, and the imbalance ratio is 36.5×. EyePACS left/right eyes agree exactly 87.2% of the time and within one grade 95.7%, which is why patient-grouped splits are essential to avoid leakage. Preprocessing follows the standard pipeline: crop black borders (threshold >10), pad to a square, Ben Graham illumination correction, and resize to 384–512 pixels.

### 7.3 The health-system visit dataset

The cleaned visit table has 1,031 visits for 420 patients at two sites (North 605; South 426). After removing sentinel codes (−999, 999, 9999) and implausible values, and harmonizing 289 glucose values (mmol/L → mg/dL) and 289 weights (lb → kg), HbA1c averages 7.6%; only 31.3% are controlled below 7%, and 13.2% are ≥9%. Mean systolic BP is 132.1 mmHg; 59.9% are ≥130 and 33.6% are ≥140. Mean BMI is 31.5. North and South differ only slightly (HbA1c control 29.9% vs 33.2%; SBP ≥130 61.3% vs 57.8%).

### 7.4 The ocular benchmark

ODIR-2019 provides 3,353 patients and eight disease labels for multi-label classification. An external SwAV benchmark reported mean AUC 0.886, with myopia at 1.00 and hypertension at 0.585 — a reminder that some labels are much harder than others.

### 7.5 The quantum comparison

The two-qubit kernel experiment is reported in Section 5.8. Its value is methodological: it shows how to compare a quantum kernel, a classical kernel, and a majority baseline on the same rows, with the same scaling and split. The result is negative for quantum on this table, and that is a useful finding.

### 7.6 What this means for the capstone

The capstone's central claim is that **data quality, label validity, and validation come before model sophistication**. A quantum layer cannot rescue a dataset whose clinical variables do not separate the diagnoses, whose image grades are severely imbalanced, or whose split leaks patient identity. The honest message is:

> Quantum computing is a promising long-term tool for ophthalmology, but the current bottleneck in eye-care AI is data and evaluation, not qubit count.

---

## 8. Recommendations

### 8.1 For researchers

1. **Pre-register** the task, dataset, split, and metrics before running the quantum model.
2. **Group by patient** (and by eye) to prevent leakage; publish the split file.
3. **Report balanced accuracy, per-class recall, F1, and QWK**, not accuracy alone.
4. **Compare with a strong classical baseline** on the identical split, including a tuned ResNet or ViT.
5. **State simulator versus hardware**, qubit count, circuit depth, shots, and gate fidelity.
6. **Report calibration and confidence intervals**; 16 positive cases cannot support a definitive ranking.
7. **Validate externally** on EyePACS, IDRiD, MESSIDOR, or a local cohort before claiming generalization.
8. **Release code and splits**; reproducibility is part of the evidence.
9. **Separate quantum-inspired from quantum-hardware** claims. Gandhi et al.'s unitary layer is a classical method.
10. **Test the data first**: if classical models cannot separate the classes, quantum will not either.

### 8.2 For clinicians and health-system leaders

- Treat quantum eye-care claims as research, not products.
- Ask for prospective validation, calibration, and subgroup performance before adoption.
- Invest first in data infrastructure, imaging quality, and follow-up systems; these have proven returns.
- Build quantum literacy through partnerships rather than procurement.
- Distinguish quantum sensing (nearer-term) from quantum computing (longer-term).

### 8.3 For educators

- Teach quantum concepts alongside classical baselines, not instead of them.
- Use small, reproducible kernels (such as the two-qubit ZZ kernel) to make the ideas concrete.
- Require students to report a negative result honestly; our capstone is an example.
- Pair quantum content with data-ethics and privacy training.

### 8.4 A phased roadmap

| Horizon | What is realistic | What to measure |
|---|---|---|
| **Near term (0–2 years)** | Quantum-inspired classical models; small simulator studies; quantum-sensing pilots | Reproducibility, baseline parity, cost |
| **Mid term (2–5 years)** | Hybrid quantum kernels on small multimodal cohorts; quanvolutional feature extraction; optimization for screening operations | External validation, calibration, clinical utility |
| **Long term (5–10+ years)** | Fault-tolerant quantum simulation for drug discovery; quantum generative models for rare disease; prospective clinical trials | Clinical outcomes, equity, cost-effectiveness |

### 8.5 Priority research questions

1. Can a quantum kernel improve **referral recall** over a tuned classical model on a patient-grouped APTOS/EyePACS split?
2. Does a quantum layer add value after **matched classical compression** (same 8-dimensional bottleneck)?
3. Can quantum kernels handle **multimodal** OCT + genomic + clinical data better than classical kernels?
4. What is the **minimum qubit count and circuit depth** for a clinically useful signal?
5. How do noise and error mitigation affect **calibration** in eye-care classifiers?
6. Can quantum annealing improve **screening scheduling** in a real clinic?
7. What are the **equity** implications of quantum-enhanced tools in low-resource settings?
8. Which ophthalmic problems have a credible **quantum-sensing** pathway?

---

## 9. Limitations of this review

- The quantum eye-care literature is nascent and small; several key results are reported second-hand in a commentary.
- The studies use different datasets, tasks, splits, and metrics, so no pooled effect estimate is possible.
- Two central eye-care sources are a commentary and a letter, not primary experiments.
- Gandhi et al.'s "quantum-enhanced" layer is quantum-inspired, which limits its evidentiary value for quantum hardware.
- Our own experiment uses a simulator, two features, 16 positive test cases, and a single clinic table; it is illustrative, not definitive.
- We did not run the published models or access their code; we report their published numbers.
- The report focuses on the sources available in this project; a systematic review would search additional databases and grey literature.
- Quantum hardware is advancing quickly; specific qubit counts and platform details will date.

---

## 10. Conclusion

Quantum computing and ophthalmology are a genuine intellectual match: both deal with high-dimensional, noisy, structured information, and both have problems — molecular simulation, multimodal fusion, optimization, precision measurement — where quantum methods could eventually matter. The current evidence, however, supports a measured conclusion. The field has produced encouraging proof-of-concept studies, especially Ara et al.'s hybrid DR classifier and the earlier OCT and quanvolutional demonstrations, but it has not produced a validated clinical advantage. The strongest eye-care quantum result is simulated, single-dataset, and weakest on the rarest and most severe class. Our own two-qubit experiment confirms the pattern: the classical RBF SVM beat the quantum kernel on accuracy, balanced accuracy, and recall.

The capstone's broader lesson is that model sophistication cannot compensate for weak data. Across 283,893 retinal-disorder records, the clinical variables are nearly identical across diagnoses; across 38,788 retinal images, the grade distributions are severely imbalanced; across 1,031 visits, glycemic and blood-pressure control are poor. These are the problems that matter. Quantum computing should be developed alongside — not instead of — better data, better labels, better splits, and better validation.

The right posture is **promise with prudence**: invest in quantum literacy and small, rigorous experiments; demand strong classical baselines; publish negative results; and reserve clinical claims for prospective, externally validated evidence.

---

## References

Ara, T., Mishra, V. P., Bali, M., & Yenkikar, A. (2025). Hybrid quantum-classical deep learning framework for balanced multiclass diabetic retinopathy classification. *MethodsX, 15*, 103605. https://doi.org/10.1016/j.mex.2025.103605

Ayyad, M., Kim, E., & Allencherril, J. (2026). From artificial intelligence to quantum computing: Promise and prudence in the field of cardiovascular medicine. *Journal of the American Heart Association, 15*, e047431. https://doi.org/10.1161/JAHA.125.047431

Cerezo, M., Arrasmith, A., Babbush, R., Benjamin, S. C., Endo, S., Fujii, K., McClean, J. R., Mitarai, K., Yuan, X., Cincio, L., & Coles, P. J. (2021). Variational quantum algorithms. *Nature Reviews Physics, 3*(9), 625–644. https://doi.org/10.1038/s42254-021-00348-9

Chow, J. C. L. (2024). Quantum computing in medicine. *Medical Sciences, 12*, 67. https://doi.org/10.3390/medsci12040067

Cohen, J. (1968). Weighted kappa: Nominal scale agreement with provision for scaled disagreement or partial credit. *Psychological Bulletin, 70*(4), 213–220.

Gandhi, V. C., Gandhi, P., Ogundiran, J. O., Tshibola, M. S. S., & Kapuya Bulaba Nyembwe, J.-P. (2025). Computational modeling and optimization of deep learning for multi-modal glaucoma diagnosis. *AppliedMath, 5*, 82. https://doi.org/10.3390/appliedmath5030082

Havlíček, V., Córcoles, A. D., Temme, K., Harrow, A. W., Kandala, A., Chow, J. M., & Gambetta, J. M. (2019). Supervised learning with quantum-enhanced feature spaces. *Nature, 567*(7747), 209–212. https://doi.org/10.1038/s41586-019-0980-2

Khurana, D. A. (2024). Quantum leap: Exploring uncharted territories in ophthalmology with a wink and a qubit. *Indian Journal of Ophthalmology, 72*(10), 1531–1532. https://doi.org/10.4103/IJO.IJO_197_24

Lloyd, S., Mohseni, M., & Rebentrost, P. (2014). Quantum principal component analysis. *Nature Physics, 10*(9), 631–633. https://doi.org/10.1038/nphys3029

Masalkhi, M., Ong, J., Waisberg, E., & Lee, A. G. (2024). Quantum machine learning in ophthalmology. *Eye, 38*, 2857–2858. https://doi.org/10.1038/s41433-024-03213-y

Naick, M. R., Rasheed, M. A., Jayakumar, V., Balaji, J. J., & Lakshminarayanan, V. (2022). Quantum machine learning prediction model for retinal conditions: Performance analysis. In *Applications of machine learning* (pp. 218–226). SPIE. https://doi.org/10.1117/12.2633672

Nassir, N., Hashmi, M. A., Raji, K. G., Jamalalail, B., Maksymowsky, A., Scherer, S. W., Alsheikh-Ali, A., & Uddin, M. (2025). Quantum computing and the implementation of precision medicine. *npj Genomic Medicine, 10*, 80. https://doi.org/10.1038/s41525-025-00537-w

Ray, S., Bhattacharya, P., Mattar, E. A., & Mukhopadhyay, A. (2025). Coalition of explainable artificial intelligence and quantum computing in precision medicine. *Computational and Structural Biotechnology Journal, 27*, 5234–5251.

Schuld, M., & Killoran, N. (2019). Quantum machine learning in feature Hilbert spaces. *Physical Review Letters, 122*(4), 040504. https://doi.org/10.1103/PhysRevLett.122.040504

Topaloglu, R. O. (2023). Quantum machine learning for ocular disease recognition. *Preprints*. https://www.preprints.org/manuscript/202303.0350/v1

Wang, P.-H., Wu, W.-Y., Lee, C.-Y., Hong, J.-C., & Tseng, Y. J. (2025). Advantages of two quantum programming platforms in quantum computing and quantum chemistry. *Journal of Cheminformatics, 17*, 77. https://doi.org/10.1186/s13321-025-01026-z

Wilkinson, C. P., Ferris, F. L., III, Klein, R. E., Lee, P. P., Agardh, C. D., Davis, M., Dills, D., Kampik, A., Pararajasegaram, R., & Verdaguer, J. T. (2003). Proposed international clinical diabetic retinopathy and diabetic macular edema disease severity scales. *Ophthalmology, 110*(9), 1677–1682.

**Data sets and code**

APTOS 2019. (2019). *Asia Pacific Tele-Ophthalmology Society blindness detection* [Data set]. Kaggle.

Brown, E. (2026). *Quantum machine learning for tabular data analysis* [Unpublished manuscript]. MSBD 515: Data Conscientiousness.

Brown, E. (2026). *PDB_Final_Exam.ipynb* and *quantum_kernel.py* [Source code]. BiostatsPython repository. https://github.com/er1cbrown/BiostatsPython

Dugas, E., et al. (2015). *Diabetic retinopathy detection* [Data set]. Kaggle (EyePACS 2015).

ODIR-2019. (2019). *Peking University International Competition on Ocular Disease Intelligent Recognition* [Data set]. Kaggle.

---

## Appendix A. Glossary

| Term | Definition |
|---|---|
| **Qubit** | A two-level quantum system; the basic unit of quantum information |
| **Superposition** | A qubit can be in a combination of 0 and 1 |
| **Entanglement** | A joint quantum state that cannot be factorized into independent parts |
| **Decoherence** | Loss of quantum behavior through interaction with the environment |
| **NISQ** | Noisy intermediate-scale quantum; the current era of imperfect devices |
| **Feature map** | A circuit that encodes classical data into a quantum state |
| **Quantum kernel** | The inner product between quantum-encoded data points |
| **QSVM** | A support-vector machine using a quantum kernel |
| **VQC** | Variational quantum classifier; a parameterized circuit trained by a classical optimizer |
| **Quanvolution** | A quantum circuit applied to image patches, analogous to convolution |
| **QWK** | Quadratic weighted kappa; an ordinal agreement metric for DR grading |
| **Referable DR** | DR grade ≥2, requiring specialist review |
| **OCT** | Optical coherence tomography; cross-sectional retinal imaging |
| **AUC** | Area under the receiver-operating-characteristic curve |
| **Balanced accuracy** | Mean of per-class recall; robust to class imbalance |

## Appendix B. Critical-appraisal checklist

Use this checklist when reading a quantum eye-care paper:

- [ ] Is the task clinically meaningful and clearly defined?
- [ ] Is the dataset described (size, class distribution, source, labeling)?
- [ ] Are splits patient-grouped and leakage-controlled?
- [ ] Is the model simulated or run on quantum hardware?
- [ ] How many qubits, layers, shots, and what encoding?
- [ ] Is there a strong classical baseline on the same split?
- [ ] Are balanced accuracy, per-class recall, F1, and QWK reported?
- [ ] Are confidence intervals or calibration reported?
- [ ] Is there external validation?
- [ ] Is the code or split file available?
- [ ] Is the claim "quantum," "quantum-inspired," or "quantum-assisted"?
- [ ] Are limitations and negative results reported?

## Appendix C. Reproducibility and source map

| Question | Where to look |
|---|---|
| Quantum kernel implementation | `BiostatsPython/quantum_kernel.py` |
| Clinic-table quantum result | `CLINIC_FINDINGS` in `quantum_kernel.py`; MSBD 515 paper |
| PDB clinical EDA | `BiostatsPython/PDB_Final_Exam.ipynb` |
| APTOS/EyePACS image EDA | `BiostatsPython/Diabetic_Retinopathy_EDA_APTOS_+_EyePACS.ipynb` |
| Binary DR ResNet-50 | `BiostatsPython/Diabetic_Retinopathy,_ResNet50,_Binary,_Cropped.ipynb` |
| AR eda figures used in the deck | `PDB_Final_Exam.ipynb` cells 16, 22–24, 29–30, 36, 38 |
| Capstone slide deck | `Meharry_Health_Systems_Capstone_Final.pptx` |
| Published quantum DR study | Ara et al. (2025), *MethodsX* 15:103605 |
| Published quantum glaucoma study | Gandhi et al. (2025), *AppliedMath* 5:82 |
| Ophthalmology quantum commentary | Masalkhi et al. (2024), *Eye* 38:2857–2858 |
| Clinical quantum letter | Khurana (2024), *IJO* 72(10):1531 |
| General QC in medicine | Chow (2024), *Medical Sciences* 12:67 |
| QC and precision medicine | Nassir et al. (2025), *npj Genomic Medicine* 10:80 |
| XAI and QC | Ray et al. (2025), *CSBJ* 27:5234–5251 |
| Promise and prudence | Ayyad et al. (2026), *JAHA* 15:e047431 |
| Qiskit vs PennyLane | Wang et al. (2025), *J Cheminform* 17:77 |

---

*Prepared as a companion to the 32-slide capstone deck. All quantitative claims are drawn from the cited sources or from the project notebooks; the two-qubit clinic result is a small methods benchmark and should not be read as a clinical finding.*
