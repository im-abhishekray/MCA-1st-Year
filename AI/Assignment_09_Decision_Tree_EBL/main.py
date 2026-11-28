from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

def decision_tree_demo():
    print("--- 9.1 Decision Tree Learning (Weather Play Dataset) ---")
    # Features: [Outlook (0:Sunny, 1:Overcast, 2:Rain), Temperature (0:Hot, 1:Mild, 2:Cool), Humidity (0:High, 1:Normal)]
    # Target: Play Tennis (0: No, 1: Yes)
    X = np.array([
        [0, 0, 0], [0, 0, 0], [1, 0, 0], [2, 1, 0], [2, 2, 1],
        [2, 2, 1], [1, 2, 1], [0, 1, 0], [0, 2, 1], [2, 1, 1],
        [0, 1, 1], [1, 1, 0], [1, 0, 1], [2, 1, 0]
    ])
    y = np.array([0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 1, 1, 0])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

    clf = DecisionTreeClassifier(criterion='entropy', max_depth=3)
    clf.fit(X_train, y_train)

    preds = clf.predict(X_test)
    print("Accuracy Score:", accuracy_score(y_test, preds))

    feature_names = ["Outlook", "Temperature", "Humidity"]
    tree_rules = export_text(clf, feature_names=feature_names)
    print("\nLearned Decision Tree Rules:\n", tree_rules)


def explanation_based_learning():
    print("\n--- 9.2 Explanation-Based Learning (EBL) ---")
    training_example = {
        "object": "cup1",
        "has_handle": True,
        "is_open_container": True,
        "made_of": "ceramic",
        "color": "red"
    }
    target_concept = "IsCup"

    print("Specific Training Example:", training_example)
    print(f"Goal: Explain why {training_example['object']} is a '{target_concept}'")

    explanation = []
    if training_example["is_open_container"]:
        explanation.append("Can hold liquid (since it is an open container)")
    if training_example["has_handle"]:
        explanation.append("Can be picked up easily without burning hand (has handle)")

    print("\nDerived Explanation Chain:")
    for step in explanation:
        print(" ->", step)

    generalized_rule = "IF is_open_container(X) AND has_handle(X) THEN IsCup(X)"
    print("\nGeneralized Reusable Concept Rule:")
    print(" ", generalized_rule)


def main():
    decision_tree_demo()
    explanation_based_learning()


if __name__ == "__main__":
    main()
