
from Bio import SeqIO
from collections import Counter
import csv
import sys

def analyze_fasta(filename):
    results = []

    for record in SeqIO.parse(filename, "fasta"):
        sequence = str(record.seq).upper()
        length = len(sequence)
        counts = Counter(sequence)
        gc_count = counts["G"] + counts["C"]

        gc_content = (gc_count / length * 100) if length else 0
        row = {
            "sequence_id": record.id,
            "length": length,
            "gc_content": round(gc_content, 2),
            "A_count": counts["A"],
            "T_count": counts["T"],
            "G_count": counts["G"],
            "C_count": counts["C"],
            "Resources": "[]"
        }
        results.append(row)

        print("\nsequence_id:", record.id)
        print("length:", length)
        print("GC content:", round(gc_content, 2), "%")
        print("Nucleotide counts:", {
            n: counts[n] for n in "ATGC"
        })
    return results

def save_results(results):
    if not results:
        print("No results to save.")
        return
    with open("sequence_analysis.csv", "w", newline="") as file:
        fields = list(results[0].keys())
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)
        print("Results saved successfully to sequence_analysis.csv!")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python sequence_analyzer.py input.fasta")
        sys.exit(1)

    results = analyze_fasta(sys.argv[1])
    save_results(results)
