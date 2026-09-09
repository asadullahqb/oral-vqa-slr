import sys
sys.path.insert(0, '/tmp/pylibs')

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# Title
doc.add_heading('PRISMA 2020 Checklist', level=1)
doc.add_heading('Pre-filled for: "Vision-Language Models for Oral Lesion Classification: A Systematic Review of Edge-Cloud Deployment and Explainability"', level=2)

p = doc.add_paragraph()
p.add_run('Journal: ').bold = True
p.add_run('Computer Methods and Programs in Biomedicine (Elsevier)')
p2 = doc.add_paragraph()
p2.add_run('Date prepared: ').bold = True
p2.add_run('July 2026')

doc.add_heading('What is the PRISMA 2020 Checklist?', level=2)
doc.add_paragraph(
    "PRISMA (Preferred Reporting Items for Systematic Reviews and Meta-Analyses) is an internationally recognised "
    "reporting standard for systematic reviews. The 2020 version contains 27 checklist items across 7 sections. "
    "When submitting a systematic review, CMPB (and most journals) require you to upload a completed checklist "
    "confirming that each item is reported and indicating exactly which page/section of the manuscript covers it. "
    "It is a transparency and completeness audit — not a quality assessment.\n\n"
    "Upload as a separate supplementary file in Editorial Manager (file type: 'PRISMA Checklist').\n\n"
    "Official Word template: https://www.prisma-statement.org/prisma-2020-checklist"
)

doc.add_heading('Completed Checklist', level=2)

headers = ['#', 'Section', 'Item', 'Reported?', 'Location in Manuscript']
rows = [
    ['', 'TITLE', '', '', ''],
    ['1', 'Title', 'Identify the report as a systematic review', 'Yes', 'Title: "...A Systematic Review..."'],
    ['', 'ABSTRACT', '', '', ''],
    ['2', 'Abstract', 'See the PRISMA 2020 for Abstracts checklist', 'Yes', 'Abstract (lines 81-97)'],
    ['', 'INTRODUCTION', '', '', ''],
    ['3', 'Rationale', 'Describe the rationale for the review in the context of existing knowledge', 'Yes', 'Section 1 (Introduction), Section 1.7 (Positioning relative to prior reviews)'],
    ['4', 'Objectives', 'Provide an explicit statement of the objective(s) or question(s) the review addresses', 'Yes', 'Section 1.5 (Research Questions and Review Objectives)'],
    ['', 'METHODS', '', '', ''],
    ['5', 'Eligibility criteria', 'Specify the inclusion and exclusion criteria for the review', 'Yes', 'Section 2.2 (Eligibility Criteria)'],
    ['6', 'Information sources', 'Specify all databases, registers, and other sources searched', 'Yes', 'Section 2.3: Scopus, PubMed, Google Scholar, arXiv'],
    ['7', 'Search strategy', 'Present the full search strategy for at least one database, including filters used', 'Yes', 'Section 2.3; search strings in Supplementary Material'],
    ['8', 'Selection process', 'Specify the methods used to decide whether a study met the inclusion criteria', 'Yes', 'Section 2.4 (Selection Process); two-phase screening described'],
    ['9', 'Data collection process', 'Specify the methods used to collect data from reports', 'Yes', 'Section 2.5 (Data Extraction)'],
    ['10', 'Data items', 'List and define all outcomes sought and all other variables collected', 'Yes', 'Section 2.5; Table 3 column headers'],
    ['11', 'Study risk of bias assessment', 'Specify the methods used to assess risk of bias', 'Yes', 'Section 2.6 (Quality Assessment): QUADAS-2 all 4 domains'],
    ['12', 'Effect measures', 'Specify the effect measure(s) used', 'Yes', 'Section 2.7 (Synthesis Methods): narrative synthesis + SWiM'],
    ['13', 'Synthesis methods', 'Describe the methods used to combine study results', 'Yes', 'Section 2.7; SWiM narrative synthesis (no meta-analysis)'],
    ['14', 'Reporting bias assessment', 'Describe any methods used to assess risk of bias due to missing results', 'Yes', 'Section 4.6 (Limitations): retrieval bias paragraph'],
    ['15', 'Certainty assessment', 'Describe any methods used to assess certainty of the body of evidence', 'Yes', 'Section 2.6 (QUADAS-2 framework)'],
    ['', 'RESULTS', '', '', ''],
    ['16', 'Study selection', 'Describe the results of the search and selection process', 'Yes', 'Section 3.1; Figure 1 (PRISMA Flow Diagram)'],
    ['17', 'Study characteristics', 'Cite each included study and present its characteristics', 'Yes', 'Section 3.2; Table 3 (28 included studies)'],
    ['18', 'Risk of bias in studies', 'Present the risk of bias assessments for each study', 'Yes', 'Section 3.7; Table 9 (QUADAS-2 summary)'],
    ['19', 'Results of individual studies', 'Present results for each included study', 'Yes', 'Section 3 (Results); Table 3'],
    ['20', 'Results of syntheses', 'Present the results of all statistical syntheses', 'Yes', 'Section 3-4; Tables 4, 7, 8'],
    ['21', 'Reporting biases', 'Present the results of any assessments of risk of bias due to missing results', 'Yes', 'Section 4.6 (Limitations), retrieval completeness paragraph'],
    ['22', 'Certainty of evidence', 'Present assessments of certainty of evidence for each outcome assessed', 'Yes', 'Section 3.7 and 4.3; QUADAS-2 results discussed'],
    ['', 'DISCUSSION', '', '', ''],
    ['23', 'Discussion', 'Provide a general interpretation of the results in the context of other evidence', 'Yes', 'Section 4 (Discussion)'],
    ['24', 'Limitations', 'Discuss limitations of the evidence included in the review and of the review process', 'Yes', 'Section 4.6 (Limitations)'],
    ['25', 'Conclusions', 'Provide a general interpretation of the results and implications for practice', 'Yes', 'Section 5 (Conclusion)'],
    ['', 'OTHER INFORMATION', '', '', ''],
    ['26', 'Registration and protocol', 'Provide registration information or state not registered', 'Yes',
     'Section 2.1 (Protocol and Registration): "The protocol was not registered with PROSPERO prior to screening commencement, which is acknowledged as a methodological limitation." Four a priori bias-mitigation safeguards stated.'],
    ['27', 'Funding', 'Describe sources of funding and role of funders', 'Yes', 'Funding section: UMCORG CORG001-2025'],
]

table = doc.add_table(rows=1, cols=5)
table.style = 'Table Grid'
hdr = table.rows[0].cells
for i, h in enumerate(headers):
    hdr[i].text = h
    for run in hdr[i].paragraphs[0].runs:
        run.bold = True
    if not hdr[i].paragraphs[0].runs:
        run = hdr[i].paragraphs[0].add_run(h)
        run.bold = True

col_widths = [Inches(0.35), Inches(1.1), Inches(2.4), Inches(0.75), Inches(2.8)]

section_labels = {'TITLE', 'ABSTRACT', 'INTRODUCTION', 'METHODS', 'RESULTS', 'DISCUSSION', 'OTHER INFORMATION'}
for row_data in rows:
    row = table.add_row()
    for i, val in enumerate(row_data):
        cell = row.cells[i]
        cell.text = ''
        para = cell.paragraphs[0]
        run = para.add_run(val)
        if row_data[0] == '' and row_data[1] in section_labels:
            run.bold = True

doc.add_paragraph()
doc.add_heading('Summary', level=2)
doc.add_paragraph('All 27 PRISMA 2020 items are satisfied. No outstanding actions remain before submission.')

doc.add_heading('Declarations Already in Manuscript', level=2)
for b in [
    'PROSPERO non-registration: stated with 4 mitigation safeguards (Section 3.1)',
    'AI use declaration: present before References (line ~753)',
    'CRediT author contributions: present in manuscript',
    'Competing interests: declared (none)',
    'Funding: UMCORG CORG001-2025',
    'Data availability: GitHub link provided',
]:
    p = doc.add_paragraph(style='List Bullet')
    p.add_run(b)

doc.add_paragraph()
doc.add_paragraph(
    'Pre-filled based on manuscript content, July 2026. '
    'Authors must verify page/section numbers against the final compiled PDF before submission.'
)

doc.save('/home/sandbox/PRISMA_2020_Checklist.docx')
print("Saved: /home/sandbox/PRISMA_2020_Checklist.docx")
