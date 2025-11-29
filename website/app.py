import sqlite3
import os
from flask import Flask, render_template, request

app = Flask(__name__)

# Filter to format numbers with commas
@app.template_filter("comma")
def comma_format(value):
    try:
        number = float(value)
        # format as int
        if number.is_integer():
            return f"{int(number):,}"
        else:
            return f"{number:,.2f}"
    except (TypeError, ValueError):
        # If it’s not a number, just return it as-is
        return value


# Base directory of the app
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Path to the database
DB_PATH = os.path.join(BASE_DIR, "..", "database", "superbowls.db")

# Function to get a database connection
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Function to get the correct logo filename based on team and Super Bowl number
def logo_filename(team_name, superbowl_number):
    team = team_name.lower()

    # Default logo
    default_logo = "/static/logos/" + team.replace(" ", "_") + ".png"
    logo = default_logo
    
    # Use time appropriate logo for older Super Bowls
    if team == "green bay packers":
        if superbowl_number <= 13:
            logo = "/static/logos/green_bay_packers_61.png"
        else:
            logo = default_logo
    
    if team == "dallas cowboys":
        if superbowl_number <= 30:
            logo = "/static/logos/dallas_cowboys_96.png"
        else:
            logo = default_logo
    
    if team == "miami dolphins":
        if superbowl_number <= 13:
            logo = "/static/logos/miami_dolphins_79.png"
        else:
            logo = default_logo
            
    if team == "washington redskins":
        if superbowl_number <= 15:
            logo = "/static/logos/washington_redskins_81.png"
        else:
            logo = default_logo
    
    if team == "pittsburgh steelers":
        if superbowl_number <= 35:
            logo = "/static/logos/pittsburgh_steelers_01.png"
        else:
            logo = default_logo
    
    if team == "denver broncos":
        if superbowl_number <= 30:
            logo = "/static/logos/denver_broncos_96.png"
        else:
            logo = default_logo

    if team == "los angeles rams":
        if superbowl_number <= 22:
            logo = "/static/logos/los_angeles_rams_88.png"
        else:
            logo = default_logo
    
    if team == "philadelphia eagles":
        if superbowl_number <= 22:
            logo = "/static/logos/philadelphia_eagles_88.png"
        else:
            logo = default_logo

    if team == "san francisco 49ers":
        if superbowl_number <= 29:
            logo = "/static/logos/san_francisco_49ers_95.png"
        else:
            logo = default_logo

    if team == "los angeles raiders":
        logo = "/static/logos/oakland_raiders.png"
    
    if team == "new england patriots":
        if superbowl_number <= 22:
            logo = "/static/logos/new_england_patriots_88.png"
        elif superbowl_number <= 33:
            logo = "/static/logos/new_england_patriots_99.png"
        else:
            logo = default_logo
    
    if team == "new york giants":
        if superbowl_number <= 33:
            logo = "/static/logos/new_york_giants_99.png"
        else:
            logo = default_logo
    
    if team == "atlanta falcons":
        if superbowl_number <= 36:
            logo = "/static/logos/atlanta_falcons_02.png"
        else:
            logo = default_logo

    return logo

# Routes

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/data")
def data():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM superbowls").fetchall()
    conn.close()
    return render_template("data.html", rows=rows, logo_filename=logo_filename)

@app.route("/search", methods=["GET", "POST"])
def search():
    results = []
    query = ""

    if request.method == "POST":
        query = request.form.get("winner_name", "").strip()

        if query != "":
            conn = get_connection()
            results = conn.execute(
                "SELECT * FROM superbowls WHERE winner LIKE ?;",
                (f"%{query}%",)
            ).fetchall()
            conn.close()

    return render_template("search.html", results=results, query=query, logo_filename=logo_filename)


if __name__ == "__main__":
    app.run(debug=True)
