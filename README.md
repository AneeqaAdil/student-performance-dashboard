# Student Performance Dashboard

A beginner-friendly Python data visualization project that reads student marks from a CSV file, generates performance insights, and creates charts using Pandas and Matplotlib.

## Features

* Reads student names and marks from a CSV file
* Displays a student performance summary in the terminal
* Identifies the topper, lowest scorer, class average, and total students
* Categorizes students as Excellent, Good, or Needs Improvement
* Generates and saves:

  * Vertical bar chart
  * Horizontal bar chart
  * Performance distribution pie chart

## Project Structure

```text
student-performance-dashboard/
├── data/
│   └── student_marks.csv
├── outputs/
│   ├── student_marks_bar_chart.png
│   ├── student_marks_horizontal_bar_chart.png
│   └── student_performance_pie_chart.png
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Technologies Used

* Python
* Pandas
* Matplotlib

## How to Run

1. Clone this repository:

```bash
git clone <repository-url>
```

2. Move into the project folder:

```bash
cd student-performance-dashboard
```

3. Create a virtual environment:

```bash
python -m venv .venv
```

4. Activate it on Windows:

```bash
.venv\Scripts\activate
```

5. Install the required libraries:

```bash
pip install -r requirements.txt
```

6. Run the project:

```bash
python main.py
```

The generated charts will be saved inside the `outputs` folder.


## Author

**Syeda Aneeqa Adil**
B.Tech CSE Student
