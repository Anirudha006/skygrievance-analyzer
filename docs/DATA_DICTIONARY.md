# Data Dictionary (`01_Dataset/cleaned_dataset.csv`)

This document describes the 18 columns in the cleaned AirSewa civil aviation grievance dataset.

| Column | Type | Description |
| :--- | :--- | :--- |
| `category` | string | High-level service entity category (e.g., `Airline`, `Airport`) |
| `subcategory` | string | Specific airline or airport operator name |
| `type` | string | Raw AirSewa grievance type label |
| `last_updated` | string | Original update date string (`DD-MM-YYYY`) |
| `issue_category` | string | Standardized 12-class grievance target label |
| `airport` | string | Normalized Indian airport city/hub |
| `airline` | string | Normalized carrier name |
| `date` | string | ISO-formatted grievance date (`YYYY-MM-DD`) |
| `month` | integer | Month number (`1`–`12`) |
| `month_name` | string | Month and year label (e.g., `Oct 2026`) |
| `weekday` | string | Day of week name |
| `day_of_month` | integer | Day of month (`1`–`31`) |
| `status` | string | Resolution status (`Resolved` or `Pending`) |
| `resolution_status_flag` | integer | Binary flag (`1` = Resolved, `0` = Pending) |
| `complaint_text` | string | Standardized grievance description text |
| `text_length` | integer | Character length of `complaint_text` |
| `complaint_count_per_airport` | integer | Total grievances recorded for the airport |
| `issue_type_share_per_airline` | float | Proportion of airline grievances in the given `issue_category` |
