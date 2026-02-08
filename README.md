\# FNOL Claims Processing Agent



\## Overview

This project is a lightweight Python-based agent that processes FNOL

(First Notice of Loss) documents and recommends claim routing decisions

based on extracted data and business rules.



\## Features

\- Reads FNOL PDF documents

\- Extracts key claim-related fields

\- Identifies missing mandatory information

\- Applies routing logic to determine claim handling

\- Outputs results in structured JSON format



\## Tech Stack

\- Python 3

\- pdfplumber

\- Regular Expressions (regex)



\## How to Run

```bash

pip install -r requirements.txt

python main.py sample\_fnol.pdf



