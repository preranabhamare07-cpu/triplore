# Triplore (TripWise AI) — Basic Travel Planning App

A beginner-friendly travel-planning application built with:

- **Frontend:** Streamlit (`frontend/app.py`)
- **Backend:** FastAPI (`backend/main.py`) — coming in Phase 2
- **Communication:** HTTP GET requests returning JSON
- **External APIs (planned):**
  - Open-Meteo Geocoding API (coordinates & country)
  - Open-Meteo Weather API (weather & forecast)
  - OpenStreetMap Overpass API (nearby attractions)

## Project Structure

```text
Triplore/
├── frontend/
│   └── app.py              # Streamlit user interface
├── backend/
│   ├── routes/             # FastAPI endpoint files (Phase 2+)
│   └── services/           # External API helper functions (Phase 3+)
├── data/
│   └── sample_trip.json    # Sample JSON schema for a trip (not live data)
├── requirements.txt        # Python packages needed for this project
└── README.md               # Project overview and run instructions
```

## Development Phases

- [x] **Phase 1:** Folder structure, `requirements.txt`, sample JSON schema, and basic Streamlit landing page
- [ ] **Phase 2:** FastAPI backend and `GET /health` endpoint
- [ ] **Phase 3:** Destination geocoding (`GET /geocode`)
- [ ] **Phase 4:** Weather integration (`GET /weather`)
- [ ] **Phase 5:** Attractions integration (`GET /attractions`)
- [ ] **Phase 6:** Connect Streamlit frontend with FastAPI backend
- [ ] **Phase 7:** Test with different destinations and refine error handling

## How to Set Up and Run (Phase 1)

1. Create and activate a virtual environment:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Run the Streamlit landing page:

   ```powershell
   streamlit run frontend/app.py
   ```
