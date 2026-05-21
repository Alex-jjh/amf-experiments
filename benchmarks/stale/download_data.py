"""Download STALE dataset from HuggingFace."""

from pathlib import Path


def main():
    output_dir = Path("data/stale")
    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        from datasets import load_dataset
    except ImportError:
        print("Install datasets: pip install datasets")
        return

    print("Downloading STALE dataset from HuggingFace...")
    dataset = load_dataset("STALEproj/STALE")

    # Save as JSON for easy inspection
    import json
    data = [dict(row) for row in dataset["train"]]
    output_file = output_dir / "stale_400.json"
    output_file.write_text(json.dumps(data, indent=2, default=str))
    print(f"Saved {len(data)} entries to {output_file}")
    print(f"Fields: {list(data[0].keys())}")


if __name__ == "__main__":
    main()
