import json
data = json.load(open("fund.json"))
fee = data["fee"]
assert len(data) == 1, "too many values"
assert type(fee) in (int, float), "fee must be a number"
assert 0 <= fee <= 5, f"Invalid fee: {fee}"
print("Fee ok")
