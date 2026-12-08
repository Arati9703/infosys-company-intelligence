# Infosys Company Intelligence Platform

An interactive website and dashboard presenting structured information about Infosys Limited:
company profile, leadership, founders and associated companies.

**Live website:** https://infosys-intelligence-arati.vercel.app/

**Repository:** https://github.com/Arati9703/infosys-company-intelligence

## Project structure
| Folder | Contents |
|---|---|
| 01_Research | Research workbook and AI-generated summaries (Word) |
| 02_Web_Scraping | Scraping notebook, `scrape_infosys.py`, raw page text and scraped CSVs |
| 03_Data_Cleaning | Cleaned datasets and data-quality report |
| 05_PowerBI | Single-page Power BI dashboard (`Infosys_Dashboard.pbix`) and PDF export |
| 06_Website | Dashboard website (`index.html` + `data/`) |
| 07_Dataset | Final structured datasets, scraped data, verification report |
| 08_Website_dashboard_Screenshots | Dashboard screenshots and automation evidence |

Data is stored as structured CSV files (no separate database was used).

## Data collection and automation
1. **Official website (Playwright).** `scrape_infosys.py` opens the official Infosys
   management-profile pages (Board, Executive Committee, Founders) and the subsidiaries page in a
   real browser, saves the page text, and a parser extracts name, designation and section for each
   person. Output: `Infosys_Leadership_Official_Scraped.csv` (30 profiles, with scrape date).
2. **Wikipedia (requests + BeautifulSoup).** The Infosys article was scraped for company history,
   services, operations and geography. The text was cleaned, de-duplicated and filtered into
   `Infosys_Relevant_Sections.csv` (19 records).
3. **Structured research.** Company profile, founder biographies, executive biographies, LinkedIn
   links and company-network data were compiled manually from official Infosys pages into an Excel
   workbook, then cleaned and validated with Python (Pandas).
4. **Verification.** The scraped official pages were compared with the research dataset:
   Executive Committee 14/14, Board 8/8 (the official page also lists the CEO, who is counted in
   the Executive Committee in our dataset) and Founders 7/7 matched by name.
   stored in `Infosys_Verification_Report.csv`.

## Data processing
Duplicate records removed, text trimmed, missing values documented, URLs validated. Final datasets:
Company Profile (1), Founders (7), Leadership (22), Company Network (18). 7 LinkedIn URLs were not
publicly confirmed, so they are left blank rather than invented.

## AI tools and technologies
- **ChatGPT / Claude:** drafted company and executive summaries, supported role categorisation and
  data-cleaning guidance, and assisted with building the dashboard. Summaries were reviewed against
  the collected biographies, and unsupported wording was removed.
- **Python:** Pandas, Requests, BeautifulSoup, Playwright.
- **Frontend:** HTML, CSS, JavaScript, Chart.js, PapaParse.
- **BI tool:** Power BI Desktop.
- **Deployment:** GitHub and Vercel.

## Dashboard features
Company overview, leadership search with department and role filters, clickable profile cards with
biography and LinkedIn link, founders, company network with filters, and four interactive charts.

A Power BI dashboard was also built from the same cleaned datasets, covering the
company overview, leadership, founders and company network.

## Challenges and how they were solved
- **Official site blocked automated requests (HTTP 403).** Plain `requests` calls to infosys.com,
  including robots.txt, were denied. Wikipedia was scraped with BeautifulSoup, and the official
  pages were collected with Playwright, which uses a real browser.
- **Markdown-formatted hyperlinks in the spreadsheet.** LinkedIn and source cells held link
  markup. A regex-based cleaning function extracts plain URLs, and the website also sanitises URLs.
- **Duplicate and recovery workbook copies.** Hash and sheet comparison confirmed the differences
  before the extra files were removed.
- **Missing LinkedIn profiles (7 of 22).** Left empty to avoid inventing unverified information.
- **Changing designations.** Titles on the live site change over time, so each scraped record
  carries a scrape date and the data is described as a research snapshot.

## Run locally
    cd 06_Website
    python -m http.server 8000
Then open http://localhost:8000
