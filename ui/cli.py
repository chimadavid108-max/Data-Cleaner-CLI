from exceptions import EmptyDataError, InvalidOperationError 
from core.cleaner import DataCleaner
from core.transformer import Transformer
from core.summarizer import Summarizer
from ui.display import (
    line, print_header, print_parsed,
    print_summary, print_operation_results
)

#─── Number Menu ───────────────────────
def number_op_menu(numbers):
    if not numbers:
        return (numbers, "No numbers")
        
    print("\n" + line("—"))
    print("  🔢  NUMBER OPERATIONS")
    print(line("—"))    
    print("  1. Filter above threshold")
    print("  2. Filter below threshold")
    print("  3. Scale by factor")
    print("  4. Normalize (0-1)")
    print("  0. Skip")
        
    t      = Transformer()
    choice = input("  Choose: ").strip()
        
    if choice == "1":
        threshold = int(input("  Threshold: "))
        return t.filter_above(numbers, threshold), f"Filter Above {threshold}"
    elif choice == "2":
        threshold = int(input("  Threshold: "))
        return t.filter_below(numbers, threshold), f"Filter Below {threshold}"
    elif choice == "3":
        factor = int(input("  Factor: "))
        return t.scale(numbers, factor), f"Scale to {factor}"
    elif choice == "4":
        return t.normalize(numbers), f"Normalize (0-1)"
    elif choice == "0":
        return numbers, "Skipped"    
    else:
        raise InvalidOperationError("Invalid operation.")
        
        
#─── String Menu ───────────────────────
def str_op_menu(strings):
    if not strings:
        return (strings, "Empty")
    print("\n" + line("—"))
    print("  📝  STRING OPERATIONS")
    print(line("—"))
    
    print("  1. Filter longer than length")
    print("  2. Uppercase all")
    print("  3. Filter containing substring")
    print("  0. Skip")
        
    t      = Transformer()
    choice = input("  Choose: ").strip()
        
    if choice == "1":
        length = int(input("  Length: "))
        return t.filter_longer_than(strings, length), f"Filter strings longer than {length}"       
    elif choice == "2":
        return t.uppercased_all(strings), "Uppercase all"
    elif choice == "3":
        substring = input("  Substring: ")
        return t.filter_containing(strings, substring), f"Filter containing '{substring}'"
    elif choice == "0":
        return strings, "Skipped"   
    else:
        raise InvalidOperationError("Invalid operation.")
        
#─── Collecting Input ───────────────────
def collect_input():
    print("  Paste your data (comma or newline separated).")
    print("  Type END on a new line when done:")
    print("  " + line("—"))
            
    lines = []
    while True:
        text = input()
        if text.strip() == "END":
            break
        lines.append(text)
    return "\n".join(lines)

#─── Main Loop ─────────────────────────
def run(title):
    while True:
        try:
            print_header(title)
            raw_text = collect_input()

            cleaner = DataCleaner(raw_text)
            numbers, strings = cleaner.cleaner()
            
            if not numbers and not strings:
                raise EmptyDataError("No valid data found after parsing.")
                
            print_parsed(numbers, strings)
        
            num_result, num_label = number_op_menu(numbers)
            str_result, str_label = str_op_menu(strings)
            print_operation_results(num_result, str_result, num_label, str_label)
            
            s = Summarizer()
            if num_result and str_result:
                print_summary(
                    s.summarize_numbers(num_result), 
                    s.summarize_strings(str_result)
                )
            elif num_result:
                print("\n  ⚠️  No strings remaining — number summary only.")
            else:
                print("\n  ⚠️  No data remaining after operations.")
            
        except EmptyDataError as e:
            print(f"  ⚠️ {e}")            
        except InvalidOperationError as e:
            print(f"  ❌ {e}")            
        except ValueError:
            print(f"  ❌ Invalid input — enter a number.")
            
        answer = input("\n  Clean another dataset? (yes/no): ").strip().lower()
        if answer in ["n", "no"]:
            print("  👋 Goodbye\n")
            break
        