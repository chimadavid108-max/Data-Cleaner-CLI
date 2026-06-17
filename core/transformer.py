

class Transformer:
    def filter_above(self, numbers, threshold):
        return list(filter(lambda x: x > threshold, numbers))
        
    def filter_below(self, numbers, threshold):
        return list(filter(lambda x: x < threshold, numbers))
        
    def scale(self, numbers, factor):
        return [round(n * factor, 4) for n in numbers]
    
    def normalize(self, numbers):
        lo, hi = min(numbers), max(numbers)
        if hi == lo:
            return [0.0] * len(numbers)
        return [round((x - lo) / (hi - lo), 4) for x in numbers]
        
    def filter_longer_than(self, strings, length):
        return [s for s in strings if len(s) > length]
    
    def uppercased_all(self, strings):
        return [s.upper() for s in strings]
        
    def filter_containing(self, strings, substring):
        return [s for s in strings if substring.lower() in s.lower()]
        
    
