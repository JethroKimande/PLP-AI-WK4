import argparse
import json
import random
import string
import time
from operator import itemgetter
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional


def generate_sample_dicts(num_items: int, include_missing: bool = True) -> List[Dict[str, Any]]:

	result: List[Dict[str, Any]] = []
	for _ in range(num_items):
		entry: Dict[str, Any] = {
			"id": "".join(random.choices(string.ascii_lowercase + string.digits, k=8)),
			"score": random.uniform(0, 100),
			"name": "".join(random.choices(string.ascii_lowercase, k=5)),
		}
		if include_missing and random.random() < 0.05:
			entry.pop("score", None)
		result.append(entry)
	return result


def sort_dicts_manual(items: Iterable[Dict[str, Any]], key: str, missing_strategy: str = "skip") -> List[Dict[str, Any]]:

	if missing_strategy == "skip":
		filtered = [d for d in items if key in d]
		return sorted(filtered, key=lambda d: d[key])
	elif missing_strategy == "last":
		return sorted(items, key=lambda d: (d.get(key) is None, d.get(key, 0)))
	elif missing_strategy == "first":
		return sorted(items, key=lambda d: (d.get(key) is not None, d.get(key, 0)))
	else:
		raise ValueError("missing_strategy must be one of: skip, last, first")


def sort_dicts_itemgetter(items: Iterable[Dict[str, Any]], key: str, missing_strategy: str = "skip") -> List[Dict[str, Any]]:

	getter = itemgetter(key)
	if missing_strategy == "skip":
		filtered = [d for d in items if key in d]
		return sorted(filtered, key=getter)
	elif missing_strategy == "last":
		return sorted(items, key=lambda d: (key not in d, getter(d) if key in d else 0))
	elif missing_strategy == "first":
		return sorted(items, key=lambda d: (key in d is False, getter(d) if key in d else 0))
	else:
		raise ValueError("missing_strategy must be one of: skip, last, first")


def time_call(fn, *args, repeats: int = 3, **kwargs) -> float:

	times: List[float] = []
	for _ in range(repeats):
		start = time.perf_counter()
		_ = fn(*args, **kwargs)
		end = time.perf_counter()
		times.append(end - start)
	return sum(times) / len(times)


def main() -> None:

	parser = argparse.ArgumentParser(description="Benchmark sorting of list[dict] by key")
	parser.add_argument("--key", default="score", help="Dictionary key to sort by")
	parser.add_argument("--num", type=int, default=100000, help="Number of dicts to generate")
	parser.add_argument("--repeats", type=int, default=5, help="Benchmark repeats")
	parser.add_argument("--missing_strategy", choices=["skip", "last", "first"], default="skip")
	parser.add_argument("--save_artifacts", action="store_true")
	args = parser.parse_args()

	items = generate_sample_dicts(args.num, include_missing=True)

	manual_time = time_call(
		sort_dicts_manual, items, args.key, missing_strategy=args.missing_strategy, repeats=args.repeats
	)
	itemgetter_time = time_call(
		sort_dicts_itemgetter, items, args.key, missing_strategy=args.missing_strategy, repeats=args.repeats
	)

	print(f"Manual implementation avg time: {manual_time:.6f}s")
	print(f"itemgetter implementation avg time: {itemgetter_time:.6f}s")
	winner = "itemgetter" if itemgetter_time < manual_time else "manual"
	print(f"Faster: {winner}")

	if args.save_artifacts:
		outputs = Path("outputs")
		outputs.mkdir(parents=True, exist_ok=True)
		with (outputs / "task1_benchmark.json").open("w", encoding="utf-8") as f:
			json.dump(
				{
					"num_items": args.num,
					"repeats": args.repeats,
					"missing_strategy": args.missing_strategy,
					"manual_time_s": manual_time,
					"itemgetter_time_s": itemgetter_time,
					"faster": winner,
				},
				f,
				indent=2,
			)


if __name__ == "__main__":

	main()


