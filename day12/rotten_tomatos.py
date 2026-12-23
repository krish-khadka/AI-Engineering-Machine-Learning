from datasets import load_dataset, Dataset, DatasetDict

dataset = load_dataset("cornell-movie-review-data/rotten_tomatoes")

print("Dataset Container Overview:")
print(dataset)

print("\nAvailable Split Names:", list(dataset.keys()))
print("Number of Training Reviews:", len(dataset["train"]))

print("Sample Record 1:", dataset["train"][0])

# Drill 2: Data Coleaning with.filter()

print("\n------ Drill 2: .filterering data-----")

def keep_long_reviews(example):
    words = example["text"].split()
    return len(words) > 10

filtering_dataset = dataset.filter(keep_long_reviews)

orignal_count = len(dataset["train"])
filtered_count = len(filtering_dataset["train"])
print(f"Orignal Row Count: {orignal_count}")
print(f"Filtered Row Count (>10 words): {filtered_count}")

