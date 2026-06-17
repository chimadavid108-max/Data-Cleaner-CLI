from functools import reduce

class Summarizer:
    
    def summarize_numbers(self, numbers):
        count = len(numbers)
        total = sum(numbers)
        lo    = min(numbers)
        hi    = max(numbers)
        return {
            "count": count,
            "sum"  : round(total, 4),
            "min"  : lo,
            "max"  : hi,
            "mean" : round(total / count, 3),
            "range": round(hi - lo, 4)
        }
        
    def summarize_strings(self, strings):
        by_len = sorted(strings, key=len)
        count = len(strings)
        return {
            "count"       : count,
            "avg_length"  : round(sum(len(s) for s in strings) / count, 2),
            "shortest"    : by_len[0],
            "longest"     : by_len[-1],
            "unique_chars": len(set("".join(strings)))
        }

