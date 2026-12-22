import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt

def create_graph(probabilities):

    categories = list(probabilities.keys())
    values = list(probabilities.values())

    plt.figure(figsize=(9, 5))

    plt.bar(categories, values)

    plt.title("IBS Classification Probabilities")
    plt.xlabel("IBS Category")
    plt.ylabel("Probability (%)")

    plt.ylim(0, 100)
    plt.xticks(rotation=20)
    plt.tight_layout()

    plt.savefig("static/probability_graph.png")
    plt.close()