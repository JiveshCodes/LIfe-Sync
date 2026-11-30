"""
Console input formatting, UI borders, validation helpers, and menu display utilities.
"""

import os
from datetime import datetime


def clear_screen():
    """Clears the console screen cross-platform."""
    os.system('cls' if os.name == 'nt' else 'clear')


def print_banner(title: str):
    """Prints a styled decorative section banner."""
    width = 65
    print("\n" + "=" * width)
    print(f"  {title.upper()}".center(width))
    print("=" * width)


def print_subbanner(subtitle: str):
    """Prints a sub-section banner."""
    width = 65
    print("\n" + "-" * width)
    print(f" {subtitle}")
    print("-" * width)


def get_string_input(prompt: str, required: bool = True, default: str = "") -> str:
    """Prompts the user for a text string with validation."""
    while True:
        display_prompt = f"{prompt} [{default}]: " if default else f"{prompt}: "
        val = input(display_prompt).strip()
        if not val and default:
            return default
        if not val and required:
            print("[!] This field cannot be empty. Please enter a valid value.")
            continue
        return val


def get_int_input(prompt: str, min_val: int = None, max_val: int = None, default: int = None) -> int:
    """Prompts for an integer within an optional range."""
    while True:
        default_str = f" [{default}]" if default is not None else ""
        raw = input(f"{prompt}{default_str}: ").strip()
        if not raw and default is not None:
            return default
        try:
            val = int(raw)
            if min_val is not None and val < min_val:
                print(f"[!] Value must be at least {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"[!] Value must not exceed {max_val}.")
                continue
            return val
        except ValueError:
            print("[!] Invalid integer. Please enter digits only.")


def get_float_input(prompt: str, min_val: float = 0.0, default: float = None) -> float:
    """Prompts for a float amount with validation."""
    while True:
        default_str = f" [{default}]" if default is not None else ""
        raw = input(f"{prompt}{default_str}: ").strip()
        if not raw and default is not None:
            return default
        try:
            val = float(raw)
            if min_val is not None and val < min_val:
                print(f"[!] Amount cannot be negative (min: {min_val}).")
                continue
            return val
        except ValueError:
            print("[!] Invalid numeric format. Enter a valid number (e.g. 150.50).")


def get_date_input(prompt: str, default_today: bool = False, allow_empty: bool = False) -> str:
    """Prompts for a date in YYYY-MM-DD format."""
    today_str = datetime.today().strftime("%Y-%m-%d")
    while True:
        suffix = f" (YYYY-MM-DD) [Today: {today_str}]: " if default_today else " (YYYY-MM-DD): "
        val = input(f"{prompt}{suffix}").strip()
        if not val:
            if default_today:
                return today_str
            if allow_empty:
                return ""
            print("[!] Date cannot be blank.")
            continue
        try:
            datetime.strptime(val, "%Y-%m-%d")
            return val
        except ValueError:
            print("[!] Invalid date format. Please use YYYY-MM-DD (e.g. 2026-11-25).")


def get_choice(prompt: str, options: list) -> str:
    """Displays numbered choices and returns the selected option."""
    print(f"\n{prompt}")
    for idx, opt in enumerate(options, 1):
        print(f"  [{idx}] {opt}")
    choice_idx = get_int_input("Choose option", min_val=1, max_val=len(options))
    return options[choice_idx - 1]


def pause_prompt():
    """Prompts user to press Enter to continue."""
    input("\nPress Enter to return to menu...")
