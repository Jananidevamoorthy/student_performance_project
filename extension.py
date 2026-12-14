"""Optional correlation exercise using only complete, observed records."""
import json
import numpy as np
from loader import HOURS, ATT, SUBJECTS, OUT, load_data


def experiment():
    raw, _ = load_data()
    features = [HOURS, ATT]
    data = raw.drop_duplicates().dropna(subset=features + SUBJECTS).copy()
    data = data[data[HOURS].between(0, 168)].copy()
    data["Average"] = data[SUBJECTS].mean(axis=1)
    data["Actual"] = np.where(data.Average >= 40, "Pass", "Fail")

    # Reserve a quarter of each class before choosing the rule.
    test = data.groupby("Actual").sample(frac=.25, random_state=42).copy()
    train = data.drop(index=test.index)
    correlations = train[features].corrwith(train.Average)
    feature = correlations.abs().idxmax()
    # Compare the two class medians and place a cutoff halfway between.
    medians = train.groupby("Actual")[feature].median()
    cutoff = medians.mean()
    predict_pass = test[feature] >= cutoff
    if medians["Pass"] < medians["Fail"]:
        predict_pass = test[feature] <= cutoff
    test["Predicted"] = np.where(predict_pass, "Pass", "Fail")
    actual_fail = test.Actual == "Fail"
    predicted_fail = test.Predicted == "Fail"
    results = dict(training_rows=len(train), test_rows=len(test),
                   excluded=len(raw.drop_duplicates())-len(data),
                   training_correlations=correlations.to_dict(),
                   feature=feature, cutoff=float(cutoff), class_medians=medians.to_dict(),
                   accuracy=float((test.Actual == test.Predicted).mean()),
                   always_pass_accuracy=float((~actual_fail).mean()),
                   actual_fails=int(actual_fail.sum()),
                   detected_fails=int((actual_fail & predicted_fail).sum()),
                   false_alarms=int((~actual_fail & predicted_fail).sum()))
    OUT.mkdir(exist_ok=True)
    test[["Student_ID", feature, "Actual", "Predicted"]].to_csv(OUT / "prediction_demo.csv", index=False)
    report = json.dumps(results, indent=2)
    (OUT / "prediction_metrics.json").write_text(report, encoding="utf-8")
    print(report)
    print("Teaching example only. Too few failures for reliable predictions.")


if __name__ == "__main__":
    experiment()
