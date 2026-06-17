import re

class DataCleaner:
    def __init__(self, raw_text, seperator=[",", "\n"]):
        self.text      = raw_text
        self.seperator = seperator
        
    def cleaner(self):
        items = re.split(rf"{self.seperator}+", self.text)
        seen = set()
        unique = []
        
        for item in items:
            try:
                num = float(item.strip())
                if num not in seen:
                    seen.add(num)
                    unique.append(num)
            except ValueError:
               s = item.strip().lower()
               if s and s not in seen:
                   seen.add(s)
                   unique.append(s)
                
        numbers = sorted([i for i in unique if isinstance(i, float)])
        strings = sorted([i for i in unique if isinstance(i, str)])
        return numbers, strings
                
