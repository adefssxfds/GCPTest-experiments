#!/usr/bin/env python3
"""
Script to collect SonarQube quality scores for all test files in the project.

Requirements:
1. Install sonar-scanner: https://docs.sonarqube.org/latest/analysis/scan/sonarscanner/
2. Either:
   - Have a SonarQube server running (local or remote)
   - Or use SonarCloud (cloud-based)

Alternative: This script can also use pylint-sonarqube plugin for local analysis.
"""

import os
import subprocess
import json
import tempfile
import shutil
from pathlib import Path


def find_test_files(root_dir="."):
    """Find all Python files starting with 'test_' in the project."""
    test_files = []
    for root, dirs, files in os.walk(root_dir):
        # Skip __pycache__ and .git directories
        dirs[:] = [d for d in dirs if d not in ['__pycache__', '.git', '.venv', 'venv']]
        for file in files:
            if file.startswith('test_') and file.endswith('.py'):
                test_files.append(os.path.join(root, file))
    return sorted(test_files)


def check_sonar_scanner():
    """Check if sonar-scanner is installed."""
    try:
        result = subprocess.run(
            ['sonar-scanner', '-v'],
            capture_output=True,
            text=True,
            timeout=5
        )
        return True
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return False


def analyze_with_pylint_sonar(file_path):
    """
    Alternative method: Use pylint with sonarqube output format.
    This doesn't require a SonarQube server.
    Install with: pip install pylint-sonarjson-catapult
    """
    try:
        # Run pylint and get score
        result = subprocess.run(
            ['pylint', file_path, '--output-format=json'],
            capture_output=True,
            text=True,
            timeout=30
        )

        # Parse JSON output
        if result.stdout:
            messages = json.loads(result.stdout)

            # Count issues by type
            errors = sum(1 for m in messages if m.get('type') == 'error')
            warnings = sum(1 for m in messages if m.get('type') == 'warning')
            conventions = sum(1 for m in messages if m.get('type') == 'convention')
            refactors = sum(1 for m in messages if m.get('type') == 'refactor')

            total_issues = len(messages)

            # Calculate a quality score (0-100)
            # Fewer issues = higher score
            base_score = 100
            penalty = errors * 10 + warnings * 5 + conventions * 2 + refactors * 3
            score = max(0, base_score - penalty)

            return {
                'score': score,
                'errors': errors,
                'warnings': warnings,
                'conventions': conventions,
                'refactors': refactors,
                'total_issues': total_issues
            }, None
        else:
            return None, "No output from pylint"

    except json.JSONDecodeError:
        return None, "Failed to parse pylint JSON output"
    except subprocess.TimeoutExpired:
        return None, "Timeout"
    except FileNotFoundError:
        return None, "pylint not found (install with: pip install pylint)"
    except Exception as e:
        return None, str(e)


def calculate_quality_grade(score):
    """Convert numeric score to letter grade (SonarQube style)."""
    if score >= 80:
        return 'A'
    elif score >= 70:
        return 'B'
    elif score >= 50:
        return 'C'
    elif score >= 30:
        return 'D'
    else:
        return 'E'


def main():
    """Main function to collect and display SonarQube-style scores."""
    print("Collecting SonarQube-style quality scores for test files...")
    print("=" * 80)
    print("Note: Using pylint with JSON output for local analysis")
    print("=" * 80)

    # Find all test files
    test_files = find_test_files()

    if not test_files:
        print("No test files found in the project.")
        return

    print(f"\nFound {len(test_files)} test files.\n")

    # Collect scores
    results = []
    total_score = 0
    successful_count = 0
    total_errors = 0
    total_warnings = 0
    total_conventions = 0
    total_refactors = 0

    for i, file_path in enumerate(test_files, 1):
        print(f"[{i}/{len(test_files)}] Analyzing {file_path}...", end=" ")

        metrics, error = analyze_with_pylint_sonar(file_path)

        if metrics is not None:
            grade = calculate_quality_grade(metrics['score'])
            results.append((file_path, metrics, None))
            total_score += metrics['score']
            successful_count += 1
            total_errors += metrics['errors']
            total_warnings += metrics['warnings']
            total_conventions += metrics['conventions']
            total_refactors += metrics['refactors']

            print(f"Score: {metrics['score']}/100 (Grade: {grade}) - "
                  f"Issues: {metrics['total_issues']} "
                  f"(E:{metrics['errors']}, W:{metrics['warnings']}, "
                  f"C:{metrics['conventions']}, R:{metrics['refactors']})")
        else:
            results.append((file_path, None, error))
            print(f"Error: {error}")

    # Display summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)

    # Sort by score (descending)
    results_with_scores = [(f, m) for f, m, e in results if m is not None]
    results_with_scores.sort(key=lambda x: x[1]['score'], reverse=True)

    print("\nTop 10 files by score:")
    for file_path, metrics in results_with_scores[:10]:
        grade = calculate_quality_grade(metrics['score'])
        print(f"  {metrics['score']}/100 ({grade}) - {file_path}")

    print("\nBottom 10 files by score:")
    for file_path, metrics in results_with_scores[-10:]:
        grade = calculate_quality_grade(metrics['score'])
        print(f"  {metrics['score']}/100 ({grade}) - {file_path}")

    # Display errors
    errors = [(f, e) for f, m, e in results if e is not None]
    if errors:
        print(f"\nFiles with errors ({len(errors)}):")
        for file_path, error in errors:
            print(f"  {file_path}: {error}")

    # Display statistics
    if successful_count > 0:
        average_score = total_score / successful_count
        average_grade = calculate_quality_grade(average_score)

        print(f"\nStatistics:")
        print(f"  Total files analyzed: {len(test_files)}")
        print(f"  Successfully scored: {successful_count}")
        print(f"  Failed: {len(errors)}")
        print(f"  Average score: {average_score:.2f}/100 (Grade: {average_grade})")
        print(f"  Highest score: {results_with_scores[0][1]['score']}/100")
        print(f"  Lowest score: {results_with_scores[-1][1]['score']}/100")
        print(f"\nTotal Issues Breakdown:")
        print(f"  Errors: {total_errors}")
        print(f"  Warnings: {total_warnings}")
        print(f"  Conventions: {total_conventions}")
        print(f"  Refactors: {total_refactors}")
        print(f"  Total: {total_errors + total_warnings + total_conventions + total_refactors}")

    # Save results to file
    output_file = "sonarqube_scores.txt"
    with open(output_file, 'w') as f:
        f.write("SonarQube-Style Quality Scores for Test Files\n")
        f.write("=" * 80 + "\n\n")

        for file_path, metrics, error in results:
            if metrics is not None:
                grade = calculate_quality_grade(metrics['score'])
                f.write(f"{metrics['score']}/100 ({grade}) - {file_path}\n")
                f.write(f"  Errors: {metrics['errors']}, Warnings: {metrics['warnings']}, ")
                f.write(f"Conventions: {metrics['conventions']}, Refactors: {metrics['refactors']}\n")
            else:
                f.write(f"ERROR - {file_path}: {error}\n")

        if successful_count > 0:
            f.write(f"\n\nAverage Score: {average_score:.2f}/100 (Grade: {average_grade})\n")
            f.write(f"Total Issues: {total_errors + total_warnings + total_conventions + total_refactors}\n")

    print(f"\nResults saved to: {output_file}")

    # Save detailed JSON report
    json_output_file = "sonarqube_scores.json"
    json_results = []
    for file_path, metrics, error in results:
        if metrics is not None:
            json_results.append({
                'file': file_path,
                'score': metrics['score'],
                'grade': calculate_quality_grade(metrics['score']),
                'errors': metrics['errors'],
                'warnings': metrics['warnings'],
                'conventions': metrics['conventions'],
                'refactors': metrics['refactors'],
                'total_issues': metrics['total_issues']
            })
        else:
            json_results.append({
                'file': file_path,
                'error': error
            })

    with open(json_output_file, 'w') as f:
        json.dump({
            'summary': {
                'total_files': len(test_files),
                'successful': successful_count,
                'failed': len(errors),
                'average_score': average_score if successful_count > 0 else 0,
                'total_errors': total_errors,
                'total_warnings': total_warnings,
                'total_conventions': total_conventions,
                'total_refactors': total_refactors
            },
            'results': json_results
        }, f, indent=2)

    print(f"JSON report saved to: {json_output_file}")


if __name__ == "__main__":
    main()

