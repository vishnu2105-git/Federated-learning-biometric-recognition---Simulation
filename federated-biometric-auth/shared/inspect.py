import torch

def weight_summary(before, after):
    print("\n🔍 WEIGHT UPDATE SUMMARY")
    print("-" * 60)
    for k in before:
        b = before[k]
        a = after[k]
        diff = (a - b).abs()

        print(f"{k}")
        print(f"  mean before : {b.mean():.6f}")
        print(f"  mean after  : {a.mean():.6f}")
        print(f"  mean |diff| : {diff.mean():.6f}")
        print("-" * 60)
