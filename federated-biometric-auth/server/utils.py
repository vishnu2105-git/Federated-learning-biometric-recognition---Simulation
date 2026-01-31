import torch

def summarize_weight_changes(before, after):
    summary = {}

    for k in before:
        b = before[k]
        a = after[k]
        diff = (a - b).abs()

        summary[k] = {
            "mean_before": round(b.mean().item(), 6),
            "mean_after": round(a.mean().item(), 6),
            "mean_abs_diff": round(diff.mean().item(), 6),
            "max_abs_diff": round(diff.max().item(), 6),
        }

    return summary
