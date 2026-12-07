import os

import yaml  # PyYAML package: pip install pyyaml

# YAML 03. One file with several documents, split by "---".
# HOW IT WORKS: yaml.safe_load_all() gives one Python object per document.
# The sample data is in samples/multi.yaml.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "multi.yaml")


def read_all_documents(path):
    with open(path) as f:
        return list(yaml.safe_load_all(f))


def main():
    documents = read_all_documents(SAMPLE_FILE)
    kinds = []
    for doc in documents:
        kinds.append(doc["kind"])
    print("documents:", len(documents))
    print("kinds:", kinds)
    ok = kinds == ["Service", "ConfigMap"]
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
