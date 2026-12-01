guesses = [
    {"objectness": 0.95, "names": {"Book": 0.90, "Laptop": 0.05, "Phone": 0.05}},
    {"objectness": 0.80, "names": {"Book": 0.20, "Laptop": 0.70, "Phone": 0.10}},
    {"objectness": 0.60, "names": {"Book": 0.10, "Laptop": 0.20, "Phone": 0.70}},
    {"objectness": 0.30, "names": {"Book": 0.60, "Laptop": 0.30, "Phone": 0.10}},
    {"objectness": 0.90, "names": {"Book": 0.40, "Laptop": 0.50, "Phone": 0.10}},
    {"objectness": 0.75, "names": {"Book": 0.15, "Laptop": 0.15, "Phone": 0.70}}
]
for guess in guesses:
    scores = {name: guess["objectness"] * score for name, score in guess["names"].items()}
    guess["best_name"] = max(scores, key=scores.get)
    guess["confidence"] = scores[guess["best_name"]]
for i, guess in enumerate(guesses, 1):
    print(f"Guess {i}: {guess['best_name']} ({guess['confidence']:.2f})")
def filter_guesses(guesses, threshold):
    return [g for g in guesses if g["confidence"] >= threshold]
threshold = 0.50
kept = filter_guesses(guesses, threshold)
print("\nFiltered guesses:")
for guess in kept:
    print(f"{guess['best_name']} ({guess['confidence']:.2f})")
for threshold in [0.25, 0.50, 0.75]:
    print(f"Threshold: {threshold:.2f} | Kept: {len(filter_guesses(guesses, threshold))}")
