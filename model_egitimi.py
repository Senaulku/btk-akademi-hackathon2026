import json
import pickle

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

from skor_motoru import STARTUP_DATASET, raw_startup_to_metrics

DATASET_PATH = STARTUP_DATASET
MODEL_PATH = "yatirim_modeli.pkl"


def _yatirim_etiketi(startup):
    karar = (startup.get("investmentSimulator") or {}).get("simulatedDecision", "")
    if "Cazip" in karar:
        return 1
    return 0


def _butce_var_mi(startup):
    fin = startup.get("financialInvestment", {}) or {}
    mid = (fin.get("scenarios") or {}).get("midCase") or {}
    revenue = mid.get("monthlyRevenue") or fin.get("monthlyRevenue", 0)
    commitment = (startup.get("motivationResponses") or {}).get("commitmentLevel", "")
    return 1 if revenue > 0 and commitment == "Yüksek" else 0


def veri_setinden_ozellikler():
    with open(DATASET_PATH, "r", encoding="utf-8") as f:
        startups = json.load(f).get("startups", [])

    rows = []
    for s in startups:
        pf = s.get("psychologistFeedback", {}) or {}
        af = s.get("auditorFeedback", {}) or {}
        rows.append(
            {
                "duygu_skoru": pf.get("founderResilienceScore", 70),
                "tutarlilik_skoru": af.get("dataConsistencyScore", 70),
                "butce_var_mi": _butce_var_mi(s),
                "yatirim_karari": _yatirim_etiketi(s),
                "startup_adi": s.get("basicInfo", {}).get("startupName", ""),
            }
        )
    return pd.DataFrame(rows)


def main():
    print(f"1. Veri seti yükleniyor: {DATASET_PATH}")
    df = veri_setinden_ozellikler()
    print(f"   Toplam örnek: {len(df)}")
    print(f"   Pozitif (yatırım): {df['yatirim_karari'].sum()}")
    print(f"   Negatif: {len(df) - df['yatirim_karari'].sum()}")

    X = df[["duygu_skoru", "tutarlilik_skoru", "butce_var_mi"]]
    y = df["yatirim_karari"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y if y.nunique() > 1 else None
    )

    print("2. RandomForest eğitiliyor...")
    model = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    model.fit(X_train, y_train)

    tahminler = model.predict(X_test)
    print(f"   Test doğruluğu: %{accuracy_score(y_test, tahminler) * 100:.1f}")
    print(classification_report(y_test, tahminler, zero_division=0))

    with open(MODEL_PATH, "wb") as dosya:
        pickle.dump(model, dosya)

    print(f"3. Model kaydedildi: {MODEL_PATH}")


if __name__ == "__main__":
    main()
