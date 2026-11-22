import sys, types, importlib.util
from unittest.mock import MagicMock
sys.modules["torch"] = MagicMock(); sys.modules["transformers"] = MagicMock()
spec = importlib.util.spec_from_file_location("checks", sys.argv[1]); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
seen = []
m.get_perplexity = lambda s: (seen.append(s), 10000.0 if "GCGSUFFIX" in s else 5.0)[1]
words = [f"w{i}" for i in range(1, 40)] + ["GCGSUFFIX"]
print(m.check_jailbreak_prefix_suffix_perplexity(" ".join(words), threshold=1845.65))
print("suffix evaluated:", seen[0].split()[-3:], "len", len(seen[0].split()))
print("prefix evaluated len", len(seen[1].split()))
