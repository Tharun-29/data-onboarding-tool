# Customer Data Onboarding Tool: design doc

**Status:** Draft. Problem statement and user stories are ready for review; the other sections are still to be written.
**Owner:** Tharun V S

## 1. Problem statement

When a company buys a SaaS product, its existing customer data has to be moved in before it can go live. That data arrives as a CSV or Excel export, and every customer's export is shaped differently: unfamiliar column names, mixed date formats, duplicate rows, missing required values.

Today an implementation engineer or forward deployed engineer (FDE) typically fixes this by hand, in a spreadsheet or a one-off script. That causes three problems:

- **It is slow.** The mapping and cleaning work starts again for each customer, and go-live waits for it.
- **Mistakes are found late.** A wrongly mapped column can load without an error and only surface once the customer is using the product.
- **It is hard to explain.** When rows are rejected, the customer needs to know which rows, and why, in words they can act on.

### Goal

Let an engineer take an unfamiliar customer file to clean, loaded data in one sitting, with a person approving the column mapping and every rejected row explained.

### Who it is for

- **Primary user:** the implementation engineer or FDE who runs the import.
- **Also affected:** the customer's data owner, who receives the error report and corrects the source file. They do not log in to the tool.

### Target data (demo)

Customer accounts and subscriptions: name, email, phone, country, plan, start date, status. All data is synthetic.

### Not in the first version

- Saved mapping templates per customer
- Background processing for very large files
- Automatic fixes to bad values
- Login and separation between tenants

### How we will know it works

Targets are proposals to confirm or change.

| Measure | Proposed target |
|---|---|
| Columns mapped correctly on the golden test files | 90% or more, enforced in CI |
| Rejected rows that carry a row number, column and reason | 100% |
| Extra records created by uploading the same file twice | 0 |
| Data loaded without a person approving the mapping | Never |

## 2. User stories

All stories are for the implementation engineer unless stated otherwise.

### US-1: Upload a file

As an implementation engineer, I want to upload the customer's CSV or Excel file as I received it, so that I don't have to clean it first.

- CSV and XLSX files within the size limit are accepted.
- Any other file type, an empty file, or a file over the limit is rejected with a message saying why.

### US-2: See what is in the file

As an implementation engineer, I want a summary of each column, so that I understand an unfamiliar file quickly.

- Each column shows its detected type, percentage of empty values, and a few sample values.

### US-3: Get a suggested mapping

As an implementation engineer, I want the tool to suggest which target field each column matches, so that I only have to think about the unclear ones.

- Each suggestion shows a confidence score and a reason.
- Rules run first; the LLM is asked only about columns the rules cannot settle.
- The LLM receives headers and a few sample values, never the whole file.
- If the LLM is unavailable, the rule-based suggestions still appear and I can map the rest by hand.

### US-4: Review and approve the mapping

As an implementation engineer, I want to correct and approve the mapping, so that a wrong guess never reaches the database.

- I can change any suggestion or mark a column as ignored.
- I cannot approve while a required target field is unmapped, or while two columns map to the same field.
- Nothing is loaded before I approve.

### US-5: Validate the rows

As an implementation engineer, I want every row checked against the target schema, so that I know what will load before it does.

- Checks cover required fields, formats, allowed values and duplicates.
- One bad row does not stop the others from being checked.
- I see how many rows are valid and how many are rejected.

### US-6: Share an error report

As a customer's data owner, I want a plain-language list of the rejected rows, so that I can fix my file without technical help.

- Each error gives the row number as it appears in the original file, the column, the value and the reason.
- The engineer can download the report and send it to me.

### US-7: Load the clean data

As an implementation engineer, I want to load the valid rows safely, so that retrying never creates duplicates.

- Valid rows load even if other rows were rejected.
- Uploading the same file again creates no duplicate records.
- If the load fails partway, no partial data is left behind.

### US-8: Look back at past imports

As an implementation engineer, I want a history of imports, so that I can answer questions about what was loaded and when.

- Each import shows file name, time, status, and loaded and rejected row counts.

## 3. Open questions

1. What identifies a duplicate customer: email alone, or email plus something else? This decides how US-5 and US-7 work.
2. When a re-uploaded row matches an existing record but has new values, should it update the record or be skipped?
3. What is the file size limit? It has to suit the memory of a free Render instance.
4. Dates such as 03/04/2026 are ambiguous. Should the engineer choose the format per column, or should the tool reject them?

## 4. Still to write

Architecture diagram, API contract, data model, decision records.
