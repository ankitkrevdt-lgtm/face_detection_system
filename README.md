# OfficeBook - FastAPI Face Attendance System
## Complete Integration Guide

---

## File Structure

```
officebook/
│
├── main.py                   ← FastAPI app entry point  (run this)
├── requirements.txt          ← pip dependencies
│
├── core/                     ← Shared logic (no HTTP here)
│   ├── __init__.py
│   ├── config.py             ← Constants (paths, office hours, thresholds)
│   ├── models.py             ← Loads recognizer.yml + names.pkl into memory
│   ├── attendance.py         ← log_attendance, get_records, update_today_status
│   └── trainer.py            ← Trains LBPH model from dataset/
│
├── routers/                  ← One file per feature group
│   ├── __init__.py
│   ├── attendance.py         ← POST /api/auto-recognize, POST /api/logout/{id}
│   │                            GET  /api/records, GET /api/summary
│   ├── register.py           ← POST /api/register, GET /api/users
│   ├── train.py              ← POST /api/retrain
│   ├── manage.py             ← DELETE /api/delete/{id}
│   └── utils.py              ← GET /api/status, GET /api/download
│
└── static/
    └── index.html            ← Single-page web dashboard (5 tabs)

# Auto-created at runtime:
dataset/                      ← Face images per user  (e.g. dataset/1_Rahul/)
attendance.csv                ← All attendance records
names.pkl                     ← {user_id: name} mapping
recognizer.yml                ← Trained LBPH model
```

---

## Step-by-Step Setup

### Step 1 — Install dependencies

```bash
pip install -r requirements.txt
```

> Note: `opencv-contrib-python` is required (not `opencv-python`) because
> the LBPH face recognizer is in the `contrib` modules.

---

### Step 2 — Run the server

```bash
cd officebook
python main.py
```

Or with auto-reload during development:

```bash
uvicorn main:app --reload --port 8000
```

Open your browser at: **http://localhost:8000**

---

### Step 3 — Register a user

1. Go to the **Register** tab in the dashboard.
2. Enter the user's full name.
3. Click **Open Camera** — your webcam will activate.
4. Click **Capture Shot** 5 times (move head slightly between shots for variety).
5. Click **Register User**.

This creates:
- `dataset/1_Rahul/0.jpg` ... `4.jpg`
- Adds `{1: "Rahul"}` to `names.pkl`

---

### Step 4 — Train the model

1. Go to the **Train Model** tab.
2. Click **Train Model**.

This reads all images from `dataset/`, trains the LBPH recognizer,
and saves `recognizer.yml`. The model is immediately reloaded into memory.

> You must retrain every time you register a new user or delete a user.

---

### Step 5 — Mark attendance

1. Go to the **Attendance** tab.
2. The webcam starts automatically.
3. Stand in front of the camera — detection runs every 2 seconds.
4. When recognized, **LOGIN** is automatically logged to `attendance.csv`.
5. Use **Manual Logout** button to log LOGOUT for the detected person.

---

### Step 6 — View records

Go to the **Records** tab. Filter by date or view all. Download CSV any time.

---

### Step 7 — Delete a user

1. Go to the **Manage** tab.
2. Find the user ID from the list on the right.
3. Enter the ID in the Delete field and click Delete.
4. Go back to **Train Model** and retrain.

---

## All API Endpoints

| Method   | Endpoint                    | Description                              |
|----------|-----------------------------|------------------------------------------|
| GET      | `/`                         | Web dashboard (HTML)                     |
| GET      | `/api/status`               | Model status, user count, file presence  |
| POST     | `/api/auto-recognize`       | Send base64 frame → get LOGIN result     |
| POST     | `/api/logout/{user_id}`     | Manually log LOGOUT for a user           |
| GET      | `/api/records?date=...`     | Attendance records (all or by date)      |
| GET      | `/api/summary`              | Today's present / absent / total         |
| POST     | `/api/register`             | Register user with 5 face images         |
| GET      | `/api/users`                | List all registered users                |
| POST     | `/api/retrain`              | Train model and reload into memory       |
| DELETE   | `/api/delete/{user_id}`     | Delete user (dataset + pkl + CSV)        |
| GET      | `/api/download`             | Download attendance.csv                  |
| GET      | `/docs`                     | Auto-generated Swagger UI                |

---

## Office Hours Logic

Configured in `core/config.py`:

```python
OFFICE_START = time(10, 0)   # 10:00 AM
OFFICE_END   = time(20, 0)   # 08:00 PM
```

`Today_Status` values written to CSV:

| Status     | Condition                                          |
|------------|----------------------------------------------------|
| Full Day   | Login <= 10:00 AM and Logout >= 8:00 PM            |
| Late Stay  | Logout >= 8:00 PM (but login was after 10 AM)      |
| On Time    | Login <= 10:00 AM (but left before 8 PM)           |
| Partial    | Login after 10 AM and left before 8 PM             |
| Pending    | Only login recorded, no logout yet                 |

---

## Original Files → FastAPI Mapping

| Original File     | Replaced By                                  |
|-------------------|----------------------------------------------|
| `manage.py`       | Web dashboard tabs + all routers             |
| `register.py`     | `routers/register.py` + Register tab         |
| `attendance.py`   | `routers/attendance.py` + Attendance tab     |
| `train_model.py`  | `core/trainer.py` + `routers/train.py`       |
| `delete_user.py`  | `routers/manage.py` + Manage tab             |
| `view_records.py` | `routers/attendance.py` + Records tab        |
| `utils.py`        | `core/attendance.py` (log_attendance etc.)   |
