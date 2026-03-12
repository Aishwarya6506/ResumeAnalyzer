def generate_report(score, matched, total):
    report = f"""
    OFFLINE SMART RESUME ANALYZER REPORT
    -------------------------------------
    Total Skills Checked : {total}
    Skills Matched       : {matched}
    Match Percentage     : {score:.2f}%

    Evaluation Result:
    """

    if score < 40:
        report += "Candidate needs improvement."
    elif score < 75:
        report += "Candidate is moderately skilled."
    else:
        report += "Candidate is highly skilled."

    with open("final_report.txt", "w") as file:
        file.write(report)

    print(report)