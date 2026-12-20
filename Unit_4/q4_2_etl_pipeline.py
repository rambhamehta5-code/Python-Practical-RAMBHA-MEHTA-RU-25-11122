# Name: Rambha Mehta
# Roll Number: RU-25-11122
# Unit: Unit 4
# Question Number: Q4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

CSV_FILE = "students.csv"
JSON_FILE = "students_output.json"
XML_FILE = "students_output.xml"
HTML_FILE = "students_report.html"

SAMPLE_DATA = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["101", "Rambha Mehta", "Data Science", "88", "Pass"],
    ["102", "Riya Sharma", "CSE", "92", "Pass"],
    ["103", "Aman Verma", "Data Science", "74", "Pass"],
    ["104", "Priya Patel", "AI/ML", "95", "Pass"],
    ["105", "Karan Singh", "CSE", "62", "Pass"],
    ["106", "Sneha Joshi", "Cyber Security", "81", "Pass"],
    ["107", "Rahul Gupta", "AI/ML", "45", "Fail"],
    ["108", "Neha Yadav", "Data Science", "90", "Pass"],
    ["109", "Vikram Das", "Cyber Security", "58", "Pass"],
    ["110", "Pooja Mehta", "CSE", "79", "Pass"],
]

def create_sample_csv():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(SAMPLE_DATA)

def run_etl(threshold=70):
    records = []
    with open(CSV_FILE, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["Score"] = float(row["Score"])
            records.append(row)

    scores = [r["Score"] for r in records]
    branch_counts = defaultdict(int)
    for r in records:
        branch_counts[r["Branch"]] += 1

    summary = {
        "total_records": len(records),
        "mean_score": round(sum(scores) / len(scores), 2),
        "min_score": min(scores),
        "max_score": max(scores),
        "count_per_branch": dict(branch_counts),
    }

    filtered = [r for r in records if r["Score"] >= threshold]

    output_payload = {"summary": summary, "threshold": threshold, "filtered_records": filtered}
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(output_payload, f, indent=4)

    root = ET.Element("StudentsReport", threshold=str(threshold))
    for r in filtered:
        student = ET.SubElement(root, "Student", id=r["ID"])
        ET.SubElement(student, "Name").text = r["Name"]
        ET.SubElement(student, "Branch").text = r["Branch"]
        ET.SubElement(student, "Score").text = str(r["Score"])
        ET.SubElement(student, "Status").text = r["Status"]
    tree = ET.ElementTree(root)
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)

    rows_html = "\n".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in filtered
    )
    html_content = f"""<!DOCTYPE html>
<html>
<head>
<title>Student ETL Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 20px; }}
  table {{ border-collapse: collapse; width: 100%; }}
  th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
  th {{ background-color: #2c3e50; color: white; }}
</style>
</head>
<body>
  <h2>Filtered Students Report (Score &gt;= {threshold})</h2>
  <p>Mean: {summary['mean_score']} | Min: {summary['min_score']} | Max: {summary['max_score']}</p>
  <table>
    <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
    {rows_html}
  </table>
</body>
</html>"""
    with open(HTML_FILE, "w", encoding="utf-8") as f:
        f.write(html_content)

    print("ETL Complete!")
    print("Summary:", json.dumps(summary, indent=2))
    print(f"Exported: {JSON_FILE}, {XML_FILE}, {HTML_FILE}")

if __name__ == "__main__":
    create_sample_csv()
    run_etl(threshold=70)
