#!/usr/bin/env python
"""
Simple test report HTML generator from allure-results JSON
"""
import json
import os
from pathlib import Path
from datetime import datetime

def generate_report():
    results_dir = Path("allure-results")
    report_file = Path("allure-report.html")
    
    # Read test results from allure JSON files
    test_results = []
    if results_dir.exists():
        for json_file in results_dir.glob("*.json"):
            if json_file.name in ["environment.json", "executor.json", "history.json"]:
                continue
            try:
                with open(json_file, "r") as f:
                    data = json.load(f)
                    test_results.append(data)
            except Exception as e:
                print(f"Error reading {json_file}: {e}")
    
    # Count results
    passed = sum(1 for t in test_results if t.get("status") == "passed")
    failed = sum(1 for t in test_results if t.get("status") == "failed")
    skipped = sum(1 for t in test_results if t.get("status") == "skipped")
    total = len(test_results)
    
    # Generate HTML
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Test Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
            .header {{ background: #2c3e50; color: white; padding: 20px; border-radius: 5px; }}
            .summary {{ display: flex; gap: 20px; margin: 20px 0; }}
            .stat {{ background: white; padding: 15px; border-radius: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
            .passed {{ border-left: 4px solid #27ae60; }}
            .failed {{ border-left: 4px solid #e74c3c; }}
            .skipped {{ border-left: 4px solid #95a5a6; }}
            .stat h3 {{ margin: 0; color: #666; }}
            .stat .number {{ font-size: 32px; font-weight: bold; color: #2c3e50; }}
            table {{ width: 100%; border-collapse: collapse; background: white; margin: 20px 0; border-radius: 5px; overflow: hidden; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }}
            th {{ background: #34495e; color: white; padding: 12px; text-align: left; }}
            td {{ padding: 12px; border-bottom: 1px solid #ecf0f1; }}
            tr:hover {{ background: #f8f9fa; }}
            .status-passed {{ color: #27ae60; font-weight: bold; }}
            .status-failed {{ color: #e74c3c; font-weight: bold; }}
            .status-skipped {{ color: #95a5a6; font-weight: bold; }}
            .duration {{ color: #7f8c8d; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Test Execution Report</h1>
            <p>Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
        </div>
        
        <div class="summary">
            <div class="stat passed">
                <h3>Passed</h3>
                <div class="number">{passed}</div>
            </div>
            <div class="stat failed">
                <h3>Failed</h3>
                <div class="number">{failed}</div>
            </div>
            <div class="stat skipped">
                <h3>Skipped</h3>
                <div class="number">{skipped}</div>
            </div>
            <div class="stat">
                <h3>Total</h3>
                <div class="number">{total}</div>
            </div>
        </div>
        
        <table>
            <thead>
                <tr>
                    <th>Test Name</th>
                    <th>Status</th>
                    <th>Duration</th>
                </tr>
            </thead>
            <tbody>
    """
    
    for result in test_results:
        test_name = result.get("name", "Unknown")
        status = result.get("status", "unknown")
        duration = result.get("stop", 0) - result.get("start", 0)
        duration_ms = duration / 1000 if duration else 0
        
        status_class = f"status-{status}"
        html_content += f"""
                <tr>
                    <td>{test_name}</td>
                    <td><span class="{status_class}">{status.upper()}</span></td>
                    <td class="duration">{duration_ms:.2f}s</td>
                </tr>
        """
    
    html_content += """
            </tbody>
        </table>
    </body>
    </html>
    """
    
    with open(report_file, "w") as f:
        f.write(html_content)
    
    print(f"Report generated: {report_file}")
    print(f"Open it in your browser to view: file://{Path(report_file).absolute()}")

if __name__ == "__main__":
    generate_report()
