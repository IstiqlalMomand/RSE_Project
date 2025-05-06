#  Students Statistics Germany (1998–2024)

This project analyzes long-term trends in student enrollment in Germany using official data from the **Statistisches Bundesamt (Destatis)**.  
It covers the period from Winter Semester 1998/99 through Winter Semester 2023/24.



##  Focus Areas

The project explores four key questions:

1. **Total Enrollment Growth**  
   How has the overall number of students developed over time?

2. **Popular vs. Niche Fields of Study**  
   Which academic fields have the highest and lowest enrollments in the latest semester?

3. **Regional Preferences of International Students**  
   Which German states (Bundesländer) attract the most international students?

4. **Gender Diversity in Science and Technical Fields**  
   What does the male-female distribution look like in selected STEM fields in 2023/24?



## Project Structure

```
students_statistics_germany/
├── bin/                  # Python scripts and Jupyter Notebook
├── data/                 # Raw and cleaned CSV files
├── results/              # Output plots and images
├── docs/                 # Project description and research questions
├── README.md             # Project overview
```


##  Installation Guide

1. Clone the repository:
   ```bash
   git clone https://gitup.uni-potsdam.de/momand1/students_statistics_germany.git
   cd students_statistics_germany
   ```

2. (Recommended) Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the required Python packages:
   ```bash
   pip install pandas matplotlib seaborn
   ```

4. Launch Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

---

## 🚀 Usage Guide

- Open `main_project.ipynb` inside the bin folder.
- Run the notebook cells sequentially to load data, clean it, visualize trends, and explore insights.
- Generated plots are automatically saved in the `results/` folder.

> **Note:** Data files are located in the `data/` directory.

---

## ✨ Features

-  Time-series analysis (1998–2024) of German university enrollments.
-  Comparison across fields of study (growth vs. decline).
-  Regional analysis of international student preferences.
-  Gender diversity trends in science and technical fields.
-  Clean and organized project structure for reproducibility.

---

##  License

This project is licensed under the [MIT License](LICENSE).  
Feel free to use, modify, and distribute with proper attribution.

---

##  Contact Info

**Author:** Istiqlal Momand  
**Email:** istiqlal.momand@uni-potsdam.de  
**GitLab:** [GitUp Profile](https://gitup.uni-potsdam.de/momand1)  

---

##  Acknowledgements

- Thanks to **Statistisches Bundesamt (Destatis)** for providing open and detailed datasets on German higher education.
- Special thanks to **Universität Potsdam** for supporting academic projects and open learning.

---