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
