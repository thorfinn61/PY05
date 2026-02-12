from abc import ABC, abstractmethod
from typing import Any

BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"


class DataProcessor(ABC):
    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def process(self, data: Any) -> str:
        pass

    def format_output(self, result: str) -> str:
        return f"Output: {result}"


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        try:
            for item in data:
                item + 1
            return True
        except Exception:
            return False

    def process(self, data: Any) -> str:
        count = 0
        total = 0
        for d in data:
            count += 1
            total += d
        avg = total / count if count > 0 else 0
        res = f"Processed {count} numeric values, sum={total}, avg={avg}"
        return self.format_output(res)


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        try:
            return data == data + ""
        except Exception:
            return False

    def process(self, data: Any) -> str:
        char_count = 0
        word_count = 0
        if data != "":
            word_count = 1
        for c in data:
            char_count += 1
            if c == " ":
                word_count += 1
        res = f"Processed text: {char_count} characters, {word_count} words"
        return self.format_output(res)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        try:
            if data == data + "":
                return "ERROR:" in data or "INFO:" in data
            return False
        except Exception:
            return False

    def process(self, data: Any) -> str:
        level = ""
        message = ""
        separator_found = False
        for c in data:
            if c == ":" and not separator_found:
                separator_found = True
            elif not separator_found:
                level += c
            else:
                message += c

        res = f"{level} level detected:{message}"
        return self.format_output(res)

    def format_output(self, result: str) -> str:
        return f"Output:{YELLOW} [ALERT] {result}{RESET}"


def main():
    print("=== CODE NEXUS - DATA PROCESSOR FOUNDATION ===\n")

    num_proc = NumericProcessor()
    d_num = [1, 2, 3, 4, 5]
    if num_proc.validate(d_num):
        print(f"Initializing Numeric Processor...\nProcessing data: {d_num}")
        print(f"Validation:{GREEN} Numeric data verified{RESET}")
        print(num_proc.process(d_num))

    text_proc = TextProcessor()
    d_text = "Hello Nexus World"
    if text_proc.validate(d_text):
        print(f"\nInitializing Text Processor..."
              f"\nProcessing data: \"{d_text}\"")
        print(f"Validation: {GREEN}Text data verified{RESET}")
        print(text_proc.process(d_text))

    log_proc = LogProcessor()
    d_log = "ERROR: Connection timeout"
    if log_proc.validate(d_log):
        print(f"\nInitializing Log Processor...\nProcessing data: {d_log}")
        print(f"Validation:{GREEN} Log entry verified {RESET}")
        print(log_proc.process(d_log))

    print("\n=== Polymorphic Processing Demo ===")
    print("Processing multiple data types through same interface...")

    processors = [NumericProcessor(), TextProcessor(), LogProcessor()]
    samples = [[1, 2, 3], "Hello Nexus World", "INFO: System ready"]

    # Itération polymorphe
    for i in range(len(processors)):
        proc = processors[i]
        data = samples[i]
        print(f"Result {i + 1}: {proc.process(data)}")
    print("\nFoundation systems online. Nexus ready for advanced streams.")


if __name__ == "__main__":
    main()
