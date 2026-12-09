# Sequence_Handling
Python-based DNA sequence analysis using BioPython
DNA sequence analyzer
Project Overview:
A python-based Bioinformatics tool that reads DNA sequences from FASTA files and calculates their basic sequence properties using Biopython.

objectives:
1.Parses the FASTA files automatically.
2.Calculates the DNA sequence length.
3.Calculates GC content.
4.Determines nucleotide composition.
5.Supports multiple sequences in FASTA file.
6.Exports analysis results into csv format.

Technologies used:
!Python
!Biopython
!Google colab
!CSV

Dataset:
Human Mitochondrial reference genome.
NCBI Accession:NC_012920.1

Source:
https://www.ncbi.nlm.gov/nuccore/NC_012920.1

How to Run:
Install Biopython
pip install biopython

Run the program 
python sequence_analyzer.py NC_012920.1.fasta
!python sequence_analyzer.py sequence.fasta

output:
The program generates a csv file containing
Sequence_ID
Sequence_length
GC_content
A,T,G,C nucleotide counts


Project Author
Bioinformatics student 


