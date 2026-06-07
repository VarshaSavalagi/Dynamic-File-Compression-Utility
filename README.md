# Dynamic File Compression Utility

## Project Overview

Dynamic File Compression Utility is an industry-oriented file compression system that automatically selects the most suitable lossless compression algorithm based on file content and compression mode.

The project supports multiple compression codecs:

- Zstandard (ZSTD)
- GZIP
- BZIP2
- Brotli
- LZMA (XZ)

The utility analyzes files, selects an optimal compression strategy, compresses the data, generates reports, creates visual analytics, verifies integrity using SHA-256 hashing, and supports decompression.

This project demonstrates practical applications of Data Structures & Algorithms, System Design, File Handling, Compression Techniques, and Performance Benchmarking.

---

# Problem Statement

Modern applications generate large amounts of data:

- Log files
- CSV datasets
- JSON exports
- Configuration files
- Reports
- Backups

Using a single compression algorithm for every file is inefficient because different file types compress differently.

The goal of this project is to:

- Automatically detect file characteristics
- Select the best compression strategy
- Reduce storage requirements
- Improve transfer efficiency
- Maintain lossless recovery

---

# Why Compression Matters

Compression helps:

### Reduce Storage Usage

Smaller files consume less disk space.

### Faster File Transfer

Compressed files require less bandwidth.

### Lower Cloud Costs

Reduced storage and network usage lowers infrastructure expenses.

### Improved Backup Efficiency

Backups complete faster and consume less space.

### Better System Performance

Less disk I/O improves overall throughput.

---

# DSA Concepts Used

This project demonstrates several important Data Structures and Algorithms concepts.

## 1. Hash Maps

Used for:

- File statistics
- Metadata storage
- Manifest generation

Example:

```python
manifest = {
    "codec": "zstd",
    "ratio": 0.45
}
```

---

## 2. Greedy Decision Making

Compression strategy selection is based on heuristics:

- Text files → ZSTD
- Binary files → LZMA
- Fast mode → GZIP

The utility chooses the most efficient codec according to file properties.

---

## 3. Tree-Based Compression Concepts

Although modern codecs are used, many compression algorithms internally rely on:

- Huffman Trees
- Prefix Coding
- Entropy Encoding

Concepts learned:

- Binary Trees
- Huffman Coding
- Prefix-Free Encoding

---

## 4. File Processing Algorithms

The utility processes files efficiently using:

- Streaming
- Chunk-based reading
- Buffered writing

---

## 5. Benchmarking Algorithms

Different codecs are compared based on:

- Compression ratio
- Compression speed
- Output size

---

# Algorithm Explanation

## Compression Workflow

```text
Input File
      │
      ▼
Content Detection
      │
      ▼
File Statistics
      │
      ▼
Strategy Selection
      │
      ▼
Codec Selection
      │
      ▼
Compression
      │
      ▼
Manifest Generation
      │
      ▼
Reports & Charts
      │
      ▼
Compressed File
```

---

## Decompression Workflow

```text
Compressed File
       │
       ▼
Codec Detection
       │
       ▼
Decompression
       │
       ▼
Output File
       │
       ▼
SHA256 Verification
       │
       ▼
Original Recovery
```

---

# Features

## Core Features

- Automatic codec selection
- Lossless compression
- File decompression
- SHA-256 integrity verification
- Compression statistics

---

## Reporting Features

- CSV report generation
- Text summary generation
- Compression ratio analytics

---

## Visualization Features

Automatically generates:

### Compression Ratio Chart

```text
images/compression_ratio.png
```

Shows:

- Original size
- Compressed size

---

### Benchmark Comparison Chart

```text
images/benchmark_comparison.png
```

Shows:

- Codec performance comparison
- Compression ratio comparison

---

## Benchmarking

Supports comparison between:

- ZSTD
- GZIP
- BZIP2
- Brotli
- LZMA

---

## Industry Features

- Manifest files
- Metadata tracking
- Streaming compression
- Modular architecture
- Extensible codec framework

---

# Folder Structure

```text
Dynamic-File-Compression-Utility/
│
├── input_files/
│
├── compressed_files/
│
├── decompressed_files/
│
├── src/
│   ├── __init__.py
│   ├── detector.py
│   ├── strategy.py
│   ├── compress.py
│   ├── verify.py
│   ├── archive.py
│   ├── reporting.py
│   ├── visualizer.py
│   ├── benchmark.py
│   
│
├── tests/
│   ├── __init__.py
│   └── test_dfc.py
│
├── outputs/
│
├── images/
│
├── docs/
│
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/VarshaSavalagi/Dynamic-File-Compression-Utility.git

cd Dynamic-File-Compression-Utility
```

---

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# How to Run

## Compress File

```bash
python main.py compress input_files/sample_log.txt
```

---

## Compress With Mode

```bash
python main.py compress input_files/sample_log.txt --mode fast
```

```bash
python main.py compress input_files/sample_log.txt --mode max
```

---

## Decompress File

```bash
python main.py decompress compressed_files/sample_log.txt.zst
```

---

## Verify Integrity

```bash
python main.py verify compressed_files/sample_log.txt.zst.manifest.json
```

---

## Run Benchmark

```bash
python main.py benchmark input_files/sample_log.txt
```

---

## Run Tests

```bash
pytest
```

---

# Sample Output

```text
========== Compression Started ==========

File      : sample_log.txt

Codec     : zstd

Level     : 6

=========================================

Compression Successful

Original Size   : 222 bytes

Compressed Size : 110 bytes

Ratio           : 0.4955

Generated Files:

Compressed File :
compressed_files/sample_log.txt.zst

Manifest File :
compressed_files/sample_log.txt.zst.manifest.json
```

---

# Generated Outputs

## Compressed File

```text
compressed_files/sample_log.txt.zst
```

---

## Manifest File

```text
compressed_files/sample_log.txt.zst.manifest.json
```

---

## CSV Report

```text
outputs/compression_report.csv
```

---

## Summary Report

```text
outputs/compression_summary.txt
```

---

## Compression Chart

```text
images/compression_ratio.png
```

---

## Benchmark Report

```text
outputs/benchmark_results.csv
```

---

## Benchmark Chart

```text
images/benchmark_comparison.png
```

---

# Screenshots

Add screenshots inside:

```text
images/
```

Recommended screenshots:

### Project Structure

```text
images/project_structure.png
```

---

### Compression Output

```text
images/compression_terminal_output.png
```

---

### Compression Ratio Chart

```text
images/compression_ratio.png
```

---

### Benchmark Comparison Chart

```text
images/benchmark_comparison.png
```
---

# Learning Outcomes

### Data Structures & Algorithms

- Hash Maps
- Trees
- Compression Concepts
- Greedy Algorithms

### Python Development

- Modular Programming
- File Handling
- CLI Development
- Testing

### System Design

- Compression Pipelines
- Strategy Selection
- Metadata Management

### Software Engineering

- Git Workflow
- Documentation
- Benchmarking
- Reporting

### Industry Concepts

- Storage Optimization
- Data Compression
- Integrity Verification
- Performance Analysis

---

# Future Enhancements

- Parallel Compression
- Multi-threaded Processing
- Cloud Storage Integration
- GUI Dashboard
- Encryption Support
- Content-Based Deduplication
- Dictionary Training
- Distributed Compression

---

# Author

**Varsha Savalagi**

