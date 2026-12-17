# TECHNICAL DOCUMENTATION

## CogniStream: Developer Flow-State & Cognitive Load Analytics

**Developed By:** Nallamothu Praveen  
**Organization:** Infotact Solutions  
**Domain:** Data Analytics  
**Version:** 3.0

---

## 1. Project Overview

CogniStream is a Python-based data analytics application designed to explore developer productivity, estimated flow-state patterns, cognitive load indicators, and daily developer activities through an interactive dashboard.

The system integrates data preprocessing, exploratory data analysis, analytical calculations, visualization, and interactive reporting.

## 2. System Requirements

### 2.1 Hardware Requirements

Recommended configuration:

- Processor: Intel Core i3 or equivalent and above
- RAM: 4 GB or above
- Storage: 2 GB of available space
- Internet connection for dependency installation

### 2.2 Software Requirements

- Windows, Linux, or macOS
- Python 3.x
- Visual Studio Code
- Git
- Web Browser
- Python package manager (pip)

### 2.3 Python Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

The requirements.txt file defines the project dependencies.

## 3. Project Directory Structure

```text
CogniStream-Developer-Analytics/
|
|-- .streamlit/
|   |-- config.toml
|
|-- dashboard/
|   |-- app.py
|
|-- dataset/
|   |-- developer_activity.csv
|   |-- cleaned_developer_activity.csv
|   |-- expanded_developer_activity.csv
|   |-- productivity_results.csv
|   |-- flow_results.csv
|   |-- cognitive_load_results.csv
|
|-- documentation/
|   |-- screenshots/
|   |-- Technical_Documentation.md
|
|-- notebooks/
|
|-- reports/
|   |-- Final_Project_Report.md
|   |-- Final_Project_Report.pdf
|
|-- src/
|   |-- data_loader.py
|   |-- data_cleaning.py
|   |-- eda.py
|   |-- productivity_analysis.py
|   |-- flow_analysis.py
|   |-- cognitive_load.py
|   |-- data_visualization.py
|   |-- advanced_visualization.py
|   |-- generate_dataset.py
|
|-- visualizations/
|-- .gitignore
|-- README.md
|-- requirements.txt
```

## 4. Installation and Configuration

### 4.1 Clone the Repository

Open a terminal and execute:

```bash
git clone https://github.com/NallamothuPraveen463/CogniStream-Developer-Analytics.git
```

Navigate to the project directory:

```bash
cd CogniStream-Developer-Analytics
```

### 4.2 Create a Virtual Environment

```bash
python -m venv venv
```

### 4.3 Activate the Virtual Environment

For Windows Command Prompt:

```cmd
venv\Scripts\activate
```

For Linux or macOS:

```bash
source venv/bin/activate
```

### 4.4 Install Dependencies

```bash
pip install -r requirements.txt
```

## 5. Dataset Information

The project uses synthetic developer activity data for analytical demonstration.

| Attribute | Description |
|---|---|
| Developers | 5 |
| Duration | 30 days |
| Total Records | 150 |
| Data Format | CSV |
| Dataset Type | Synthetic |

The dataset contains developer activity indicators such as coding hours, focus hours, interruptions, commits, and completed tasks.

## 6. Source Code Modules

| Module | Description |
|---|---|
| generate_dataset.py | Generates synthetic developer activity records |
| data_loader.py | Loads activity datasets |
| data_cleaning.py | Performs data preprocessing |
| eda.py | Performs exploratory data analysis |
| productivity_analysis.py | Calculates productivity indicators |
| flow_analysis.py | Estimates flow-state indicators |
| cognitive_load.py | Estimates cognitive load indicators |
| data_visualization.py | Generates analytical visualizations |
| advanced_visualization.py | Generates additional charts |
| app.py | Provides the interactive Streamlit dashboard |

## 7. System Workflow

```text
Synthetic Data Generation
          |
          v
     Data Loading
          |
          v
     Data Cleaning
          |
          v
 Exploratory Data Analysis
          |
          v
   Analytical Processing
          |
          v
    Data Visualization
          |
          v
   Streamlit Dashboard
          |
          v
   Insights and CSV Export
```

## 8. Dashboard Execution

Navigate to the project root directory and activate the virtual environment.

Run the following command:

```bash
python -m streamlit run dashboard/app.py
```

Open the local dashboard in a web browser:

```text
http://localhost:8501
```

## 9. Dashboard Modules

### 9.1 Overview

Displays summary indicators, developer activity information, and daily activity trends.

### 9.2 Productivity Analysis

Displays productivity-related analytical indicators and visualizations.

### 9.3 Flow-State Analysis

Displays estimated concentration and focus-related indicators.

### 9.4 Cognitive Load Analysis

Displays estimated workload-related indicators.

## 10. User Guide

### 10.1 Developer Selection

Users can select one or more developers using the developer selection filter.

### 10.2 Date Range Selection

Users can select a start date and end date to analyze activity records within a specific period.

### 10.3 CSV Upload

Users can upload a compatible developer activity CSV dataset for analysis.

The uploaded dataset must contain the columns and data types expected by the application.

### 10.4 CSV Download

Users can select the Download Analysis CSV option to export analytical results.

### 10.5 Dashboard Screenshots

![Dashboard Overview](screenshots/01_dashboard.png)

![Productivity Analysis](screenshots/02_productivity.png)

![Flow-State Analysis](screenshots/03_flow_state.png)

![Cognitive Load Analysis](screenshots/04_cognitive_load.png)

![Daily Activity Trends](screenshots/05_daily_trends.png)

![Dashboard Filters](screenshots/06_filters.png)

![CSV Results](screenshots/07_csv_results.png)

## 11. Generated Visualizations

The project includes the following visualization files:

- productivity.png
- flow_state.png
- cognitive_load.png
- coding_vs_productivity.png
- interruptions_vs_focus.png
- correlation_heatmap.png

These visualizations support the exploration of developer activity patterns and relationships.

## 12. Dashboard Configuration

The .streamlit/config.toml file contains Streamlit application configuration, including dashboard appearance and theme settings.

The requirements.txt file defines Python dependencies.

The .gitignore file excludes unnecessary local files and directories from version control.

## 13. Testing and Validation
### Testing Resources

The following CSV files are used for application testing:

| Test File | Purpose |
|---|---|
| invalid_test.csv | Invalid dataset structure testing |
| missing_test.csv | Missing value handling testing |
| duplicate_test.csv | Duplicate record handling testing |

Detailed test cases and their verification status are maintained in the Testing Results document.

- Testing_Results.md
- Testing_Results.pdf

The original developer activity dataset remains unchanged during testing. Final error-handling results must be confirmed before## Final Dashboard Validation

- Default dataset execution: Passed.
- Dashboard summary calculations: Verified.
- Dataset size: 150 records and 8 columns.
- Original dataset missing values: 0.
- Original dataset duplicate records: 0.
- Invalid CSV validation: Passed.
- Incorrect upload success message: Fixed.
- Missing data upload: Handled without crashing.
- Duplicate data handling: Pending final confirmation.

The dashboard uses synthetic developer activity data and rule-based analytical scores. These scores are not scientifically validated measurements of cognitive load or flow state. submission.

The following dashboard features have undergone initial functional checks:

- Dashboard execution
- Dashboard navigation
- Productivity visualization
- Flow-state visualization
- Cognitive load visualization
- Developer filtering
- Date range filtering
- Daily activity trends
- CSV download

Additional validation is required for:

- Missing data handling
- Duplicate record handling
- Invalid CSV uploads
- Empty dataset handling
- Analytical calculation verification

## 14. Troubleshooting

| Problem | Suggested Solution |
|---|---|
| Python command not recognized | Check Python installation and PATH configuration |
| Module not found | Install dependencies using requirements.txt |
| Streamlit not recognized | Activate the virtual environment and check dependencies |
| Dataset not found | Verify dataset location and file paths |
| Dashboard not opening | Check the terminal output and local server address |
| CSV upload error | Verify required columns and data formats |
| Port already in use | Stop the existing Streamlit process or select another port |

To stop the running dashboard, press Ctrl + C in the terminal.

## 15. Version Control

Git is used to maintain source code changes and project development history.

Check the current repository status:

```bash
git status
```

After reviewing completed changes, stage the required project files and create a meaningful commit.

The GitHub repository maintains the project's source code, documentation, datasets, and development history.

## 16. Security and Privacy

- The current project uses synthetic developer activity data.
- Personal and confidential developer information should not be uploaded without authorization.
- Real-world activity collection should require appropriate consent and access controls.
- Estimated cognitive load and flow-state scores should not be used as standalone employee performance measurements.
- Sensitive information and credentials should not be committed to GitHub.

## 17. Technical Limitations

- The current dataset is synthetic.
- Flow-state and cognitive load indicators are rule-based estimates.
- The analytical indicators require further scientific validation.
- Real-time external platform integration is not currently implemented.
- Performance with large datasets requires additional testing.

## 18. Future Enhancements

- Authorized GitHub API integration
- Database integration
- Real-time activity analytics
- User authentication
- Automated report generation
- Cloud deployment
- Advanced statistical analysis
- Improved analytical indicator validation
- Privacy-preserving reporting

## 19. Conclusion

CogniStream demonstrates a modular approach to developer activity analytics using Python, data processing libraries, visualization tools, and Streamlit.

The technical documentation provides guidance for project installation, configuration, execution, dashboard usage, troubleshooting, and future maintenance.

---

**End of Technical Documentation**