# Security Incident Management and Reporting System (SIMRS)

#### GitHub: https://github.com/Papabear5175/Papabear5175 (repository confirmed by screenshot; project files pending confirmation)

#### Video Demo: https://youtu.be/qcPyaElexk4

#### Description

SIMRS is a Python application designed to help security personnel organize incident reports in a consistent and searchable format. The project connects physical security operations with information technology by demonstrating how routine reporting tasks can be automated. Rather than relying on handwritten notes or disconnected spreadsheets, an operator can use a single menu to create incident records, review existing information, search for relevant reports, update investigation status, and produce summaries. The application is an educational prototype intended for fictional demonstration data, not a production system for confidential security records.

## Installation and operation

Install Python 3.10 or later, download the project files into the same directory, and open a terminal in that directory. Run `python TermProject.py` (or `python3 TermProject.py` where appropriate). No external packages are needed. The numbered menu appears immediately. Select an option by entering its number. When creating a report, provide a title, location, description, and severity. The program generates an identifier and a timestamp automatically and assigns the initial status of Open. To update or delete a report, first display the records and copy the appropriate identifier. Deletion requires explicit confirmation. The summary option displays totals grouped by severity and status, while the export option creates a CSV report. Select zero to exit.

## Project files

`TermProject.py` contains the executable application, including the Incident class, the main function, and multiple independent helper functions. The class represents an incident as a structured object with fields for its identifier, title, location, description, severity, status, and creation time. Its validation method rejects missing text and unsupported categories. Its display method presents the object in a readable format.

`IncidentRecords.json` stores persistent incident records. It begins as an empty JSON array so the operator can enter fictional examples during the presentation. The application reads this file at startup and writes changes after successful additions, updates, or deletions. `IncidentReport.csv` is generated when the operator chooses the export option. It is not required for initial execution and can be opened in spreadsheet software for further analysis.

`requirements.txt` documents that the project has no third-party dependencies. `README.md` provides instructions, design explanations, and the demonstration video link. The separate submission document and presentation script are supporting materials for the course rather than runtime dependencies.

## Design decisions and course objectives

I selected a command-line interface because it keeps the application portable and allows the project to concentrate on Python programming concepts without requiring a graphical framework. The menu uses a while loop to keep the program running until the operator chooses to exit. Conditional statements direct the program to the requested operation. Lists hold incident objects, dictionaries represent records during serialization, and comprehensions support searching and updating. These structures demonstrate how Python syntax can manipulate data efficiently.

Object-oriented programming is implemented through the Incident dataclass. Combining related attributes and behavior into a single class makes the program easier to maintain and reduces duplication. Standalone functions separate data loading, saving, searching, reporting, and interaction from the main menu. This modular structure makes individual operations easier to understand and test.

JSON was chosen because it is readable, portable, and supports structured records without requiring a database server. The save function writes to a temporary file before replacing the original, reducing the chance of leaving an incomplete data file. CSV provides a separate format suitable for spreadsheet analysis. The export also prefixes potentially formula-like text to reduce spreadsheet formula injection risks.

Error handling uses exceptions to address invalid data and file access failures. Required fields cannot be blank, and severity and status must match predefined choices. If the stored JSON is malformed, the program exits without overwriting the original records. Changes are committed to the in-memory list only after saving succeeds. The standard library modules json, csv, pathlib, dataclasses, datetime, uuid, and collections provide serialization, reporting, file paths, structured objects, timestamps, identifiers, and counting.

## Limitations and future improvements

This prototype is designed for a single local operator. It does not provide authentication, encryption, concurrent editing, or an audit trail. Real security deployments would require those protections, access controls, retention policies, and a database with transactional guarantees. Future versions could include a graphical interface, role-based permissions, and reporting dashboards. These improvements would extend the project while preserving its modular foundation.
