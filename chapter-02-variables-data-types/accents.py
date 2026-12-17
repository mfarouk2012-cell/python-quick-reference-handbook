from unicodedata import normalize
single = "é"
pair = "e\u0301"
print(len(single), len(pair))
print(single == pair)
print(single == normalize("NFC", pair))
