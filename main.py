from nlp_processor import preprocess_text
from scorer import calculate_score
from hardware import send_to_hardware
from report_generator import generate_report


# Function to read resume file
def read_resume(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print("Resume file not found.")
        return None


def main():

    print("======================================")
    print(" OFFLINE SMART RESUME ANALYZER SYSTEM ")
    print("======================================")

    # Ask user for resume file name
    filename = input("Enter resume file name (example: sample_resume.txt): ")

    file_path = "resumes/" + filename

    # Read resume
    text = read_resume(file_path)

    if text is None:
        return

    # NLP preprocessing
    tokens = preprocess_text(text)

    # Calculate score
    score, matched, total = calculate_score(tokens)

    # Generate report
    generate_report(score, matched, total)

    # Send result to Arduino hardware
    send_to_hardware(score)

    print("\nAnalysis Completed Successfully!")


if __name__ == "__main__":
    main()