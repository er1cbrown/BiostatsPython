"""Two-qubit quantum kernel used in the MSBD 515 findings.

The circuit takes two numbers. The kernel entry is the probability of measuring
00 after one row's feature map and the adjoint of another's (Havlicek et al.,
2019; Schuld and Killoran, 2019). A support-vector machine uses that kernel.
The comparisons are a classical RBF support-vector machine on the same two
scaled columns, and a rule that always predicts the majority class.

On the clinic table (December 2, 2026) the classical RBF model was the stronger
detector. These functions ask that same question on whatever table a notebook
passes in. They do not reuse the clinic scores.
"""

from __future__ import annotations

import numpy as np

# Published clinic-table scores. Printed only by the clinic report, not copied
# onto other projects.
CLINIC_FINDINGS = {
    "quantum_accuracy": 0.924,
    "quantum_balanced_accuracy": 0.719,
    "quantum_recall": 0.438,
    "quantum_caught": "7 of 16",
    "rbf_accuracy": 0.933,
    "rbf_balanced_accuracy": 0.803,
    "rbf_recall": 0.625,
    "rbf_caught": "10 of 16",
    "majority_accuracy": 0.866,
}


def _zz_state(x, reps=2):
    """Feature state for one row. Qubit 0 is the least significant bit."""
    x0 = float(x[0])
    x1 = float(x[1])
    state = np.array([1, 0, 0, 0], dtype=np.complex128)
    h = np.array([[1, 1], [1, -1]], dtype=np.complex128) / np.sqrt(2)
    identity = np.eye(2, dtype=np.complex128)
    hadamard = np.kron(h, h)
    # CX with control on qubit 0 and target on qubit 1.
    cnot = np.array(
        [
            [1, 0, 0, 0],
            [0, 0, 0, 1],
            [0, 0, 1, 0],
            [0, 1, 0, 0],
        ],
        dtype=np.complex128,
    )
    for _ in range(reps):
        state = hadamard @ state
        p0 = np.array([[1, 0], [0, np.exp(1j * 2 * x0)]], dtype=np.complex128)
        p1 = np.array([[1, 0], [0, np.exp(1j * 2 * x1)]], dtype=np.complex128)
        state = np.kron(p1, p0) @ state
        phase = 2.0 * (np.pi - x0) * (np.pi - x1)
        target = np.array([[1, 0], [0, np.exp(1j * phase)]], dtype=np.complex128)
        state = cnot @ state
        state = np.kron(target, identity) @ state
        state = cnot @ state
    return state


def kernel_matrix(features, reps=2):
    """Kernel K_ij = |<phi(x_i)|phi(x_j)>|^2."""
    states = np.vstack([_zz_state(row, reps=reps) for row in features])
    gram = states @ states.conj().T
    kernel = np.abs(gram) ** 2
    kernel = np.real(kernel)
    kernel = 0.5 * (kernel + kernel.T)
    np.fill_diagonal(kernel, 1.0)
    return np.clip(kernel, 0.0, 1.0)


def _scale_train(train, test):
    """Scale each column to [0, pi] using the training fold only."""
    low = train.min(axis=0)
    high = train.max(axis=0)
    span = np.where(high > low, high - low, 1.0)
    train_s = (train - low) / span * np.pi
    test_s = (test - low) / span * np.pi
    return train_s, test_s


def quantum_kernel_report(
    X,
    y,
    feature_names,
    positive_name="positive",
    max_rows=500,
    test_size=0.30,
    random_state=42,
    reps=2,
):
    """Fit the quantum kernel and the two comparisons. Print the three scores.

    X must have two columns. y is 0/1, with 1 meaning the class this project
    needs to find. Rows are capped at max_rows so the kernel matrix stays
    small enough to run inside a notebook.
    """
    from sklearn.metrics import accuracy_score, balanced_accuracy_score, confusion_matrix, recall_score
    from sklearn.model_selection import train_test_split
    from sklearn.svm import SVC

    features = np.asarray(X, dtype=float)
    labels = np.asarray(y).astype(int).ravel()
    if features.ndim != 2 or features.shape[1] != 2:
        print("The two-qubit kernel takes exactly two features. Nothing was fit.")
        return None
    mask = np.isfinite(features).all(axis=1) & np.isfinite(labels)
    features = features[mask]
    labels = labels[mask]
    classes = np.unique(labels)
    if len(features) < 30 or classes.size < 2 or classes.min() < 0 or classes.max() > 1:
        print(
            f"Need at least 30 complete rows and a 0/1 label. "
            f"Got {len(features)} rows and classes {classes.tolist()}."
        )
        return None

    capped = False
    if len(features) > max_rows:
        try:
            features, _, labels, _ = train_test_split(
                features,
                labels,
                train_size=max_rows,
                stratify=labels,
                random_state=random_state,
            )
        except ValueError:
            features, _, labels, _ = train_test_split(
                features, labels, train_size=max_rows, random_state=random_state
            )
        capped = True

    try:
        x_train, x_test, y_train, y_test = train_test_split(
            features,
            labels,
            test_size=test_size,
            stratify=labels,
            random_state=random_state,
        )
    except ValueError:
        x_train, x_test, y_train, y_test = train_test_split(
            features, labels, test_size=test_size, random_state=random_state
        )

    majority = int(np.bincount(y_train).argmax())
    majority_pred = np.full_like(y_test, majority)
    x_train_s, x_test_s = _scale_train(x_train, x_test)

    train_kernel = kernel_matrix(x_train_s, reps=reps)
    cross_kernel = np.real(
        np.abs(
            np.vstack([_zz_state(row, reps=reps) for row in x_test_s])
            @ np.vstack([_zz_state(row, reps=reps) for row in x_train_s]).conj().T
        )
        ** 2
    )

    quantum = SVC(kernel="precomputed")
    quantum.fit(train_kernel, y_train)
    quantum_pred = quantum.predict(cross_kernel)

    classical = SVC(kernel="rbf")
    classical.fit(x_train_s, y_train)
    classical_pred = classical.predict(x_test_s)

    def _scores(pred):
        tn, fp, fn, tp = confusion_matrix(y_test, pred, labels=[0, 1]).ravel()
        return {
            "accuracy": float(accuracy_score(y_test, pred)),
            "balanced_accuracy": float(balanced_accuracy_score(y_test, pred)),
            "recall": float(recall_score(y_test, pred, pos_label=1, zero_division=0)),
            "tn": int(tn),
            "fp": int(fp),
            "fn": int(fn),
            "tp": int(tp),
        }

    quantum_scores = _scores(quantum_pred)
    classical_scores = _scores(classical_pred)
    n_positive = int(y_test.sum())
    print(f"Features: {feature_names[0]} and {feature_names[1]}")
    print(f"Class this comparison tries to find: {positive_name}")
    if capped:
        print(f"Row cap: {max_rows} stratified rows, because a two-qubit kernel matrix is pairwise.")
    print(
        f"Split: {len(y_train)} train, {len(y_test)} test, "
        f"{n_positive} {positive_name} in the test set."
    )
    print(
        f"Always predict training majority ({majority}): "
        f"accuracy {accuracy_score(y_test, majority_pred):.3f}, "
        f"{positive_name} recall {recall_score(y_test, majority_pred, pos_label=1, zero_division=0):.3f}"
    )
    print(
        f"Quantum kernel: accuracy {quantum_scores['accuracy']:.3f}, "
        f"balanced accuracy {quantum_scores['balanced_accuracy']:.3f}, "
        f"{positive_name} recall {quantum_scores['recall']:.3f} "
        f"({quantum_scores['tp']} of {n_positive})"
    )
    print(
        f"Classical RBF: accuracy {classical_scores['accuracy']:.3f}, "
        f"balanced accuracy {classical_scores['balanced_accuracy']:.3f}, "
        f"{positive_name} recall {classical_scores['recall']:.3f} "
        f"({classical_scores['tp']} of {n_positive})"
    )
    print(
        "Quantum confusion counts: "
        f"{quantum_scores['tn']} true negative, {quantum_scores['fp']} false positive, "
        f"{quantum_scores['tp']} caught, {quantum_scores['fn']} missed."
    )
    if classical_scores["recall"] > quantum_scores["recall"]:
        winner = "classical RBF"
    elif quantum_scores["recall"] > classical_scores["recall"]:
        winner = "quantum kernel"
    else:
        winner = "tie on recall"
    print(f"Higher {positive_name} recall on this split: {winner}.")
    return {
        "quantum": quantum_scores,
        "classical_rbf": classical_scores,
        "n_test": int(len(y_test)),
        "n_positive_test": n_positive,
    }


def _read_gray(path, size=128):
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        image = Image.open(path).convert("L").resize((size, size))
    except Exception:
        return None
    pixels = np.asarray(image, dtype=float)
    return float(pixels.mean()), float(pixels.std())


def _sample_pairs(pairs, max_images, random_state):
    if len(pairs) <= max_images:
        return pairs
    rng = np.random.default_rng(random_state)
    labels = np.array([label for _, label in pairs])
    keep = []
    for value in np.unique(labels):
        idx = np.flatnonzero(labels == value)
        share = max(1, int(round(max_images * len(idx) / len(pairs))))
        chosen = rng.choice(idx, size=min(share, len(idx)), replace=False)
        keep.extend(int(i) for i in chosen)
    rng.shuffle(keep)
    return [pairs[i] for i in keep[:max_images]]


def quantum_on_path_label_list(pairs, positive_name, max_images=400, random_state=42):
    """Fit the kernel on mean brightness and pixel spread for each image path."""
    sampled = _sample_pairs(list(pairs), max_images, random_state)
    rows = []
    for path, label in sampled:
        stats = _read_gray(path)
        if stats is None:
            continue
        rows.append((stats[0], stats[1], int(label)))
    if len(rows) < 30:
        print(
            f"Quantum kernel cell is ready. Readable images found: {len(rows)}. "
            "It runs when the image files are on disk."
        )
        return None
    array = np.array(rows, dtype=float)
    print("Image compression before the embedding: mean brightness and pixel standard deviation, resized to 128 px.")
    return quantum_kernel_report(
        array[:, :2],
        array[:, 2],
        feature_names=["mean brightness", "pixel standard deviation"],
        positive_name=positive_name,
        max_rows=max_images,
        random_state=random_state,
    )


def choose_positive_folders(folder_names):
    """Pick the class the recall score should find."""
    names = list(folder_names)
    lowered = {name.lower(): name for name in names}
    for key, original in lowered.items():
        if "diabetic" in key and "no" not in key:
            return {original}, "diabetic retinopathy"
    if "DR" in names and "No_DR" in names:
        return {"DR"}, "diabetic retinopathy"
    referable = [name for name in names if name.lower() in {"moderate", "severe", "proliferate_dr", "proliferative_dr"}]
    if referable:
        return set(referable), "referable diabetic retinopathy (moderate or worse)"
    return None, None


def quantum_on_labeled_folders(root, max_images=400, random_state=42):
    """Walk class subfolders and run the two-feature quantum comparison."""
    from pathlib import Path

    root = Path(root)
    if not root.is_dir():
        print(f"Quantum kernel cell is ready. Image folder not found: {root}")
        return None
    folders = [p for p in root.iterdir() if p.is_dir()]
    positive, positive_name = choose_positive_folders([p.name for p in folders])
    if not positive:
        print(f"Quantum kernel cell is ready. Class folders found: {[p.name for p in folders]}")
        return None
    pairs = []
    suffixes = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"}
    for folder in folders:
        label = 1 if folder.name in positive else 0
        for path in folder.rglob("*"):
            if path.suffix.lower() in suffixes:
                pairs.append((path, label))
    print(f"Positive folders: {sorted(positive)}")
    return quantum_on_path_label_list(pairs, positive_name, max_images=max_images, random_state=random_state)


def _resolve_image(root, image_id):
    from pathlib import Path

    root = Path(root)
    token = str(image_id)
    stem = Path(token).stem
    name = Path(token).name
    suffixes = ["", ".png", ".jpg", ".jpeg", ".tif"]
    subdirs = ["", "train_images", "resized_train", "images", "train"]
    for sub in subdirs:
        base = root / sub if sub else root
        for suffix in suffixes:
            candidate = base / f"{stem}{suffix}"
            if candidate.is_file():
                return candidate
            direct = base / name
            if direct.is_file():
                return direct
    return None


def quantum_on_csv_images(
    csv_path,
    id_col,
    grade_col,
    image_root,
    max_images=400,
    random_state=42,
):
    """Grade table plus image files. Referable disease is grade >= 2 when grades exceed 1."""
    from pathlib import Path

    import pandas as pd

    csv_path = Path(csv_path)
    if not csv_path.is_file() or image_root is None:
        print(f"Quantum kernel cell is ready. Waiting for {csv_path}")
        return None
    frame = pd.read_csv(csv_path)
    if id_col not in frame.columns or grade_col not in frame.columns:
        print(f"Columns in {csv_path.name}: {list(frame.columns)}")
        return None
    grades = pd.to_numeric(frame[grade_col], errors="coerce")
    cutoff = 1 if grades.dropna().max() <= 1 else 2
    positive_name = "positive grade" if cutoff == 1 else "referable diabetic retinopathy (grade 2 or higher)"
    pairs = []
    for image_id, grade in zip(frame[id_col], grades):
        if not np.isfinite(grade):
            continue
        path = _resolve_image(image_root, image_id)
        if path is not None:
            pairs.append((path, int(grade >= cutoff)))
    print(f"Label from {grade_col}: 1 when grade >= {cutoff}. Images resolved: {len(pairs)}.")
    return quantum_on_path_label_list(pairs, positive_name, max_images=max_images, random_state=random_state)


def _column(frame, options):
    lookup = {str(col).strip().lower(): col for col in frame.columns}
    for option in options:
        if option in lookup:
            return lookup[option]
    return None


def _numeric(series):
    import pandas as pd

    return pd.to_numeric(series, errors="coerce")


def clinic_quantum_report(patients, visits, max_rows=2000):
    """Organized clinic table from the MSBD 515 findings, then the quantum comparison.

    One row per patient: the most recent visit that still has an HbA1c.
    Features are glucose in mg/dL and BMI. The label is HbA1c of 9% or higher.
    """
    import pandas as pd

    patients = patients.copy()
    visits = visits.copy()
    patient_id = _column(patients, ["patient_id", "id", "ptid"])
    visit_patient = _column(visits, ["patient_id", "id", "ptid"])
    hba1c_col = _column(visits, ["hba1c", "hb_a1c", "a1c"])
    glucose_col = _column(visits, ["glucose", "fasting_glucose", "glucose_mg_dl"])
    bmi_col = _column(visits, ["bmi"])
    date_col = _column(visits, ["visit_date", "date", "exam_date"])
    if patient_id is None or visit_patient is None or hba1c_col is None or glucose_col is None:
        print("Patient columns:", list(patients.columns))
        print("Visit columns:", list(visits.columns))
        print("Quantum kernel cell is ready. It needs a patient id, HbA1c, and glucose.")
        return None

    patients[patient_id] = patients[patient_id].astype(str).str.strip().str.upper()
    visits[visit_patient] = visits[visit_patient].astype(str).str.strip().str.upper()
    patients = patients.drop_duplicates(subset=[patient_id])
    visit_id = _column(visits, ["visit_id", "visitid"])
    if visit_id is not None:
        visits = visits.drop_duplicates(subset=[visit_id])

    work = visits.copy()
    work[hba1c_col] = _numeric(work[hba1c_col])
    work[glucose_col] = _numeric(work[glucose_col])
    work[hba1c_col] = work[hba1c_col].mask(work[hba1c_col].isin([-999]))
    work[glucose_col] = work[glucose_col].mask(work[glucose_col].isin([9999]))
    work.loc[(work[hba1c_col] < 4) | (work[hba1c_col] > 20), hba1c_col] = np.nan

    glucose_unit = _column(work, ["glucose_unit", "glucose_units"])
    if glucose_unit is not None:
        mmol = work[glucose_unit].astype(str).str.lower().str.contains("mmol")
        work.loc[mmol, glucose_col] = work.loc[mmol, glucose_col] * 18
    elif work[glucose_col].median(skipna=True) < 30:
        work[glucose_col] = work[glucose_col] * 18

    if bmi_col is None:
        weight_col = _column(work, ["weight_kg", "weight"])
        height_col = _column(patients, ["height_cm", "height", "height_m"])
        if weight_col is None or height_col is None:
            print("Visit columns:", list(visits.columns))
            print("Quantum kernel cell is ready. It needs BMI, or weight and height.")
            return None
        weight = _numeric(work[weight_col])
        unit_col = _column(work, ["weight_unit", "weight_units"])
        if unit_col is not None:
            pounds = work[unit_col].astype(str).str.lower().isin(["lb", "lbs", "pound", "pounds"])
            weight = weight.where(~pounds, weight / 2.2046)
        elif weight.median(skipna=True) > 140:
            weight = weight / 2.2046
        height = _numeric(patients.set_index(patient_id)[height_col])
        height = height.reindex(work[visit_patient]).to_numpy()
        height = height.astype(float)
        if np.nanmedian(height) > 3:
            height = height / 100.0
        work["bmi"] = weight.to_numpy() / (height ** 2)
        bmi_col = "bmi"
    else:
        work[bmi_col] = _numeric(work[bmi_col])

    work[bmi_col] = work[bmi_col].mask(work[bmi_col].isin([-999]))
    work.loc[(work[bmi_col] < 10) | (work[bmi_col] > 80), bmi_col] = np.nan

    work = work.dropna(subset=[hba1c_col])
    if date_col is not None:
        work[date_col] = pd.to_datetime(work[date_col], errors="coerce")
        work = work.sort_values(date_col)
    organized = work.groupby(visit_patient, as_index=False).tail(1)
    with_hba1c = len(organized)
    organized = organized.dropna(subset=[glucose_col, bmi_col])
    labels = (organized[hba1c_col] >= 9).astype(int)
    print(
        f"Organized clinic table: {with_hba1c} patients with an HbA1c, "
        f"{len(organized)} with both glucose and BMI."
    )
    print(
        "December 2, 2026 findings on this comparison: "
        f"quantum recall {CLINIC_FINDINGS['quantum_recall']:.3f} ({CLINIC_FINDINGS['quantum_caught']}), "
        f"classical RBF recall {CLINIC_FINDINGS['rbf_recall']:.3f} ({CLINIC_FINDINGS['rbf_caught']}). "
        "The lines below are this run, not those published scores."
    )
    return quantum_kernel_report(
        organized[[glucose_col, bmi_col]],
        labels,
        feature_names=["glucose mg/dL", "BMI"],
        positive_name="uncontrolled diabetes (HbA1c >= 9%)",
        max_rows=max_rows,
    )


def players_quantum_report(frame, max_rows=500):
    """Height and weight, label = head injury or concussion. Same two-qubit comparison."""
    import pandas as pd

    frame = frame.copy()
    frame.columns = [str(col).strip() for col in frame.columns]
    height_col = _column(frame, ["height_cm", "height"])
    weight_col = _column(frame, ["weight"])
    injury_col = _column(frame, ["injury type", "injury", "injury_type"])
    if height_col is None or weight_col is None or injury_col is None:
        print("Columns:", list(frame.columns))
        print("Quantum kernel cell is ready. It needs height, weight, and an injury column.")
        return None
    height = _numeric(frame[height_col])
    weight = _numeric(frame[weight_col])
    if height.median(skipna=True) < 100:
        height = height * 2.54
    text = frame[injury_col].astype(str)
    labels = text.str.contains(r"head|concussion", case=False, regex=True).astype(int)
    positive_name = "head injury or concussion"
    if int(labels.sum()) < 8:
        labels = text.str.contains(
            r"knee|ankle|hamstring|foot|acl|mcl|leg", case=False, regex=True
        ).astype(int)
        positive_name = "lower-body injury"
    design = pd.DataFrame({"height_cm": height, "weight": weight, "y": labels}).dropna()
    return quantum_kernel_report(
        design[["height_cm", "weight"]],
        design["y"],
        feature_names=["height_cm", "weight"],
        positive_name=positive_name,
        max_rows=max_rows,
    )


def weather_quantum_report(frame, max_rows=500):
    """Max and min temperature. The label is a wet month: rain above the file median."""
    import pandas as pd

    frame = frame.copy()
    frame.columns = [str(col).strip().lower() for col in frame.columns]
    needed = {"max_c", "min_c", "rain"}
    if not needed.issubset(frame.columns):
        print("Columns:", list(frame.columns))
        print("Quantum kernel cell is ready. It needs max_c, min_c, and rain.")
        return None
    work = frame[["max_c", "min_c", "rain"]].apply(pd.to_numeric, errors="coerce").dropna()
    median_rain = float(work["rain"].median())
    labels = (work["rain"] > median_rain).astype(int)
    print(f"Wet month means rain above the file median ({median_rain:.2f}).")
    return quantum_kernel_report(
        work[["max_c", "min_c"]],
        labels,
        feature_names=["max_c", "min_c"],
        positive_name="wet month",
        max_rows=max_rows,
    )


def image_array_quantum_report(images, labels, positive_value, positive_name, max_rows=500, random_state=42):
    """Compress each image to mean and standard deviation, then run the comparison."""
    images = np.asarray(images)
    labels = np.asarray(labels).ravel()
    if images.ndim == 4:
        images = images.reshape(images.shape[0], -1)
    elif images.ndim == 3:
        flat = images.reshape(images.shape[0], -1)
        images = flat
    else:
        images = images.reshape(images.shape[0], -1)
    positive = (labels == positive_value).astype(int)
    means = images.mean(axis=1)
    stds = images.std(axis=1)
    print("Image compression before the embedding: mean pixel and pixel standard deviation.")
    return quantum_kernel_report(
        np.column_stack([means, stds]),
        positive,
        feature_names=["mean pixel", "pixel standard deviation"],
        positive_name=positive_name,
        max_rows=max_rows,
        random_state=random_state,
    )
