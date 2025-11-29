# **DAB111 Final Project - Super Bowl Dataset Website**

## _Created by: Connor Marcotte_

This README file provides an outline for my project using a Super Bowl dataset. This project includes data cleaning, database creation, and a web application to display and search the data.

---

## **Dataset Information**

### **Dataset:** `superbowls.csv`

The dataset contains information about past Super Bowls such as the winning team, losing team, points scored, MVP, stadium, location, TV network, viewership numbers, household ratings, and the cost of a 30-second advertisement

---

## **Folder Structure**

```txt
DAB111_Final_Project_Group_3/
├── data_collection/
│ └── superbowl.csv
│
├── database/
│ ├── init_db.py
│ └── superbowls.db
│
├── website/
│ ├── app.py
│ ├── static/
│ │ ├── style.css
│ │ └── logos/
│ │ ├── green_bay_packers.png
│ │ ├── kansas_city_chiefs.png
│ │ ├── miami_dolphins.png
│ │ └── ...
│ │
│ └── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── data.html
│   └── search.html
│
├── README.md
└── requirements.txt
```

---

## **Project Process**

### **Step One: Data Cleaning**

Before loading the data into the database, there was a small amount of cleaning that was done to make it easier to work with:

#### **Combining Datasets**

To start, I wanted to use data from two different datasets. The first one was [Superbowl History 1967 - 2020](https://www.kaggle.com/datasets/timoboz/superbowl-history-1967-2020) which included all of the main stats such as winners, losers, scores, etc. I felt that it just wasn't enough data and I wanted to make it more interesting for the users looking at this website, so I included the [Super Bowl Television Ratings](https://www.kaggle.com/datasets/mattop/super-bowl-television-ratings) dataset as well. This includes how well each Super Bowl performed in the ratings. With adding two datasets, there was some overlapping columns that needed to be addressed.

#### **Removing Duplicate / Unused Columns**

Two columns were removed because they were duplicates and not needed:

- `super_bowl` (Roman numeral version, not needed once we had the number)

- `sb_number` (duplicate of `super_bowl_number` from first dataset)

#### **Column Renaming**

With merging the two datasets, there was mixed naming styles like `"Winner Pts"` and `"cost_of_30_second_ad_usd"`. To keep things simple and database-friendly, all column names were converted to lowercase with underscores:

Examples:

- `"Winner"` -> `winner`
- `"Winner Pts"` -> `winner_pts`
- `"MVP"` -> `mvp`
- `"cost_of_30_second_ad_usd"` -> `ad_cost_usd`

This made SQL queries and website display much easier.

#### **Final CSV**

A clean version of the data was used and loaded directly by the script:

File name: `superbowls.csv`
Stored inside the data_collection/ folder.

---

### **Step Two: Database Creation**

The cleaned data is now read from `superbowls.csv` by using the `init_db.py` script, which then loads it into an SQLite database called `superbowls.db`.

#### **What this script does:**

1. Connects to (or creates) the SQLite database
2. Creates the `superbowls` table if it does not already exist
3. Clears any existing rows
4. Inserts all rows from the CSV

The script is located in the **database/** folder.

---

### **Step Three: Web Application**

A Flask web application is built using `app.py`.

This application has many routes that allow the user to view and search the Super Bowl data stored in the SQLite database.

#### **Routes:**

#### **Path** `/`

Loads the `index.html` page, which introduces the project and acts as a home page

#### **Path** `/about`

Opens the `about.html` page, which explains the dataset, each variable, and where the data came from.

#### **Path** `/data`

Displays the all of the data from the `superbowls` table in `superbowls.db` through the `data.html` page.

#### **Path** `/search`

Loads the `search.html` page, which lets users search for specific Super Bowl records by the winning team name.

---

### HTML Pages

#### `about.html`

The main header introduces the Super Bowl Data website.
It includes a short description and explains the purpose of the dataset.

A section explains each column in the dataset, such as:

- winner
- loser
- points
- mvp
- stadium
- average viewers
- ad cost, etc.

This helps readers understand what each variable means.

#### `data.html`

Shows part of the dataset in a clean HTML table.
Each row represents one Super Bowl and each column shows a different piece of information.

#### `search.html`

Users can type part of a winning team name (for example, “Patriots”) and see all matching Super Bowls.

A results table is displayed under the search box showing the matching records.

This satisfies the project requirement to allow searching by a column in the database.

---

## **How to Run the Project**

### **1. Clone this Repository**

### **2. Prepare Your Tools**

Make sure that [Python](https://www.python.org/downloads/) is installed on your computer.

Then install the project requirements:

```bash
pip instal -r requirements.txt
```

### **3. Cleaning & Database Setup**

Run the `init_db.py` script to load the cleaned data into the SQLite database

```bash
cd database
python init_db.py
```

You should then see a message in the terminal saying the database was initalized successfully.

### **4. Run the Web Application**

Navagate to the folder containing `app.py` and run it:

```bash
cd ../website
python app.py
```

Then open your browser and visit:

```
https://127.0.0.1:5000/
```

---

## **Notes**

- The file `superbowls.db` must stay inside the database/ folder.
  If it is moved, update the database path inside app.py.

---

Thank you for checking out my project and I hope you enjoy!
