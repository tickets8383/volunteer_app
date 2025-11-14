
# Community Volunteer Hub

A simple, single-page web application designed to help local community groups organize and sign up volunteers for events. This tool provides a straightforward interface to manage volunteer commitments, ensuring events are staffed and communication is clear.

## Features

-   **Event Management:** Easily view all current volunteer signups in a clean, organized table.
-   **Volunteer Sign-up:** A simple form to add a new volunteer to a specific event by capturing their email.
-   **Data Persistence:** All sign-up data is stored in a robust SQLite database, ensuring information is not lost between sessions.
-   **Clean UI:** A minimal and responsive user interface built with simple HTML and CSS for easy use on any device.

## Tech Stack

This project is built with a straightforward and effective stack, perfect for rapid prototyping and simple deployments:

-   **Backend:** [Flask](https://flask.palletsprojects.com/en/2.3.x/) (A lightweight Python web framework)
-   **Database:** [SQLite](https://www.sqlite.org/index.html) (A self-contained, serverless database engine)
-   **Frontend:** [HTML5](https://developer.mozilla.org/en-US/docs/Web/HTML) & [CSS3](https://developer.mozilla.org/en-US/docs/Web/CSS)

## Installation and Setup

Follow these steps to get a copy of the project up and running on your local machine for development and testing purposes.

### Prerequisites

-   Python 3.6 or newer installed on your system.
-   `pip` (Python's package installer), which typically comes with Python.

### 1. Clone the Repository

First, get a copy of the project files to your local machine.

```bash
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name
```

### 2. Create a Virtual Environment (Recommended)

It's best practice to create a virtual environment to isolate project dependencies.

```bash
# For Unix/macOS
python3 -m venv venv
source venv/bin/activate

# For Windows
python -m venv venv
.\venv\Scripts\activate
```

### 3. Install Dependencies

Install the required Python packages using the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

*(Note: If a `requirements.txt` file is not present, you can install Flask directly with `pip install Flask`)*

### 4. Run the Application

With the virtual environment activated, you can now start the Flask development server.

```bash
python app.py
```

The application will be available by default at `http://127.0.0.1:5000`.

## Usage

1.  **Viewing Signups:** Navigate to the home page (`http://127.0.0.1:5000`) to see a list of all current volunteers and the events they've signed up for.
2.  **Adding a Volunteer:** Click the "Add New Volunteer" button to be taken to the sign-up form. Fill in the event name and the volunteer's email address and click "Submit". You will be redirected back to the home page to see the new entry.
