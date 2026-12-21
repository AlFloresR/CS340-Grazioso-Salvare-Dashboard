# Grazioso Salvare Rescue Dog Dashboard

A full stack web application that helps Grazioso Salvare find shelter dogs that are good candidates for search-and-rescue training. Built for SNHU CS-340 (Client/Server Development) by **Alvaro Flores**.

The dashboard reads the Austin Animal Center Outcomes data from **MongoDB** through a reusable Python CRUD module (`CRUD_Python_Module.py`) and presents it in a **Dash** web app with:

- Rescue-type filters: Water Rescue, Mountain or Wilderness Rescue, Disaster or Individual Tracking, and Reset
- An interactive data table (sorting, filtering, paging, single-row selection)
- A breed pie chart and a geolocation map that update with the filters and the selected row
- The Grazioso Salvare logo and a unique identifier

The full documentation (tools and rationale, steps, testing, and challenges) is in **README.docx**.

## Files

| File | Purpose |
|---|---|
| `ProjectTwoDashboard.ipynb` | The Dash dashboard (view and controller) |
| `CRUD_Python_Module.py` | `AnimalShelter` class with create, read, update, and delete methods (PyMongo) |
| `README.docx` | Full project documentation with screenshots |
| `screenshots/` | Dashboard in its starting state and after each filter |

## Rescue filter queries

| Rescue type | Preferred breeds | Sex | Age (weeks) |
|---|---|---|---|
| Water | Labrador Retriever Mix, Chesapeake Bay Retriever, Newfoundland | Intact Female | 26–156 |
| Mountain or Wilderness | German Shepherd, Alaskan Malamute, Old English Sheepdog, Siberian Husky, Rottweiler | Intact Male | 26–156 |
| Disaster or Individual Tracking | Doberman Pinscher, German Shepherd, Golden Retriever, Bloodhound, Rottweiler | Intact Male | 20–300 |

## Running it

1. Import the data: `mongoimport --db aac --collection animals --type csv --headerline --drop ./aac_shelter_outcomes.csv`
2. Create a MongoDB user with the `readWrite` role on the `aac` database.
3. Put `ProjectTwoDashboard.ipynb`, `CRUD_Python_Module.py`, and `Grazioso Salvare Logo.png` in the same folder.
4. In the notebook, replace `YOUR_PASSWORD` with your MongoDB password, run the cell, and open the link it prints.

Requires Python 3 with `pymongo`, `pandas`, `dash`, `jupyter-dash`, `dash-leaflet`, and `plotly`.

## Screenshots

**Starting state (unfiltered, 10,000 records)**
![Starting state](screenshots/1_starting_state.png)

**Water Rescue (17 records)**
![Water Rescue](screenshots/2_water_rescue.png)

**Mountain or Wilderness Rescue (5 records)**
![Mountain or Wilderness Rescue](screenshots/3_mountain_wilderness_rescue.png)

**Disaster or Individual Tracking (4 records)**
![Disaster or Individual Tracking](screenshots/4_disaster_individual_tracking.png)

**Reset**
![Reset](screenshots/5_reset.png)

## Reflection

### How do you write programs that are maintainable, readable, and adaptable?

I try to keep each piece of a program focused on one job and written so someone else could pick it up without asking me questions. The CRUD Python module from Project One is the best example from this course. Instead of putting database code inside the dashboard, I wrapped PyMongo in an `AnimalShelter` class with four clearly named methods (`create`, `read`, `update`, `delete`). Each method has a docstring, validates its input, catches database errors, and returns a predictable value (True/False, a list, or a count), and the module follows the PEP 8 style guide. The constructor also has sensible defaults for the host, port, database, and collection, so the same class works in a different environment by changing one argument.

The advantage showed up in Project Two: the dashboard never talks to MongoDB directly. Every rescue filter is just a call to `shelter.read(query)`, so I could focus on the layout and callbacks without rewriting any database logic, and when something broke I knew which layer to look in. In the future, the same module could support other front ends that need the same data, such as a Flask REST API, a reporting script that exports filtered results, or a different collection entirely, since the database and collection names are parameters.

### How do you approach a problem as a computer scientist?

I start by understanding exactly what the client needs, then break the work into small pieces I can build and test one at a time. For Grazioso Salvare, I began with the Dashboard Specifications Document and turned each row of the Rescue Type and Preferred Dog Breeds Table into a concrete MongoDB query (breed with `$in`, sex, and an age range with `$gte`/`$lte`). Before writing any dashboard code, I ran those queries against the real data to confirm the counts (17 water rescue dogs, 5 mountain or wilderness, and 4 disaster or tracking). Then I built the project in layers: import and index the data, secure it with a least-privilege user, build and test the CRUD module, add the data table, the map, the filters, and finally the chart, checking each one before moving on.

This project was different from my previous courses because it was a full stack application built for a client's written requirements, not a standalone exercise. Every layer had to work with the others, and real problems came up that weren't in the instructions: the map tiles from OpenStreetMap stopped loading in Codio, the map pin could land outside the visible area, and the first row in the table was a cat instead of a dog. Each one meant tracking down the cause and choosing a fix that kept the client's requirements intact. For future database requests, I would use the same strategy: design the queries around the questions the client actually needs answered, index the fields those queries use, apply least-privilege access from the start, and test with real data at every step (unit, integration, and regression testing).

### What do computer scientists do, and why does it matter?

Computer scientists turn data and requirements into tools that help people make better decisions faster. Grazioso Salvare had access to 10,000 shelter records, but data alone does not identify a rescue dog. Without this dashboard, staff would need to search and cross-check breed, sex, and age by hand, which is slow and easy to get wrong. From my own work in accounts receivable, I know how much time gets lost when the right record is hard to find in a large system. With the dashboard, a staff member clicks one option and immediately sees the matching dogs in a table, the breed mix in a chart, and each dog's location on a map, with no database training required. That reduces errors and training time and lets the organization spend more of its time training dogs that will save lives. Because the code is open source and documented, other rescue organizations can adapt it as well.
