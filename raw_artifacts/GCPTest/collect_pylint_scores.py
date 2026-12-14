#!/usr/bin/env python3
"""
Script to collect pylint quality scores for all test files in the project.
"""

import os
import subprocess
import re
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


def get_pylint_score(file_path):
    """Run pylint on a file and extract the score."""
    try:
        result = subprocess.run(
            ['pylint', file_path],
            capture_output=True,
            text=True,
            timeout=30
        )

        # Extract score from pylint output
        # Pylint outputs: "Your code has been rated at X.XX/10"
        output = result.stdout
        match = re.search(r'rated at ([-\d.]+)/10', output)

        if match:
            score = float(match.group(1))
            return score, None
        else:
            return None, "Could not parse pylint output"

    except subprocess.TimeoutExpired:
        return None, "Timeout"
    except FileNotFoundError:
        return None, "pylint not found (install with: pip install pylint)"
    except Exception as e:
        return None, str(e)


def main():
    """Main function to collect and display pylint scores."""
    print("Collecting pylint scores for test files...")
    print("=" * 80)

    # Find all test files
    test_files = find_test_files()

    if not test_files:
        print("No test files found in the project.")
        return

    print(f"Found {len(test_files)} test files.\n")

    # Collect scores
    results = []
    total_score = 0
    successful_count = 0

    for i, file_path in enumerate(test_files, 1):
        print(f"[{i}/{len(test_files)}] Analyzing {file_path}...", end=" ")

        score, error = get_pylint_score(file_path)

        if score is not None:
            results.append((file_path, score, None))
            total_score += score
            successful_count += 1
            print(f"Score: {score:.2f}/10")
        else:
            results.append((file_path, None, error))
            print(f"Error: {error}")

    # Display summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)

    # Sort by score (descending)
    results_with_scores = [(f, s) for f, s, e in results if s is not None]
    results_with_scores.sort(key=lambda x: x[1], reverse=True)

    print("\nTop 10 files by score:")
    for file_path, score in results_with_scores[:10]:
        print(f"  {score:.2f}/10 - {file_path}")

    print("\nBottom 10 files by score:")
    for file_path, score in results_with_scores[-10:]:
        print(f"  {score:.2f}/10 - {file_path}")

    # Display errors
    errors = [(f, e) for f, s, e in results if e is not None]
    if errors:
        print(f"\nFiles with errors ({len(errors)}):")
        for file_path, error in errors:
            print(f"  {file_path}: {error}")

    # Display statistics
    if successful_count > 0:
        average_score = total_score / successful_count
        print(f"\nStatistics:")
        print(f"  Total files analyzed: {len(test_files)}")
        print(f"  Successfully scored: {successful_count}")
        print(f"  Failed: {len(errors)}")
        print(f"  Average score: {average_score:.2f}/10")
        print(f"  Highest score: {results_with_scores[0][1]:.2f}/10")
        print(f"  Lowest score: {results_with_scores[-1][1]:.2f}/10")

    # Save results to file
    output_file = "pylint_scores.txt"
    with open(output_file, 'w') as f:
        f.write("Pylint Scores for Test Files\n")
        f.write("=" * 80 + "\n\n")

        for file_path, score, error in results:
            if score is not None:
                f.write(f"{score:.2f}/10 - {file_path}\n")
            else:
                f.write(f"ERROR - {file_path}: {error}\n")

        if successful_count > 0:
            f.write(f"\n\nAverage Score: {average_score:.2f}/10\n")

    print(f"\nResults saved to: {output_file}")


if __name__ == "__main__":
    main()
