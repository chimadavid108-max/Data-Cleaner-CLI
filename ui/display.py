from config import DIVIDER_WIDTH as dw

def line(char="=", width=dw):
    return char * width

def print_header(title):
    print("\n" + line())
    print(f"  🧹 {title.upper()}")
    print(line())
    
    
def print_parsed(numbers, strings):
    print("\n" + line())
    print("  📥  PARSED DATA")
    print(line())
    print(f"  📊 Numbers ({len(numbers)}): {numbers}")
    print(f"  📝 Strings ({len(strings)}): {strings}")
    
    
def print_summary(num_summary, str_summary):
    print("\n" + line())
    print(f"  📊 SUMMARY")
    print(line())
    
    print("  NUMBER")
    print("  " + line('—', dw - 2))
    print(f"  {'Count:':<14} {num_summary['count']}")
    print(f"  {'Sum:':<14} {num_summary['sum']}")
    print(f"  {'Min:':<14} {num_summary['min']}")
    print(f"  {'Max:':<14} {num_summary['max']}")
    print(f"  {'Mean:':<14} {num_summary['mean']}")
    print(f"  {'Range:':<14} {num_summary['count']}")

    print("\n  STRINGS")
    print("  " + line('—', dw - 2))
    print(f"  {'Count:':<14} {str_summary['count']}")
    print(f"  {'Avg length:':<14} {str_summary['avg_length']}")
    print(f"  {'Shortest:':<14} {str_summary['shortest']}")
    print(f"  {'Longest:':<14} {str_summary['longest']}")
    print(f"  {'Unique chars:':<14} {str_summary['unique_chars']}")
    print(line())


def print_operation_results(num_result, str_result, num_label, str_label):
    print("\n" + line())
    print(f"  ✅ OPERATION RESULTS")
    print(line())
    print(f"  📊 Numbers — {num_label} ({len(num_result)} items):")
    print(f"  {num_result}")
    print(f"\n  📝 Strings — {str_label} ({len(str_result)} items):")
    print(f"  {str_result}")
    print(line())
    