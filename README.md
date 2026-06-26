# ASD Detection Web App (Enhanced Demo)

This is an enhanced Flask demo for **Advancing Autism Spectrum Disorder Detection**.
It includes:
- Login & Registration (SQLite)
- User Dashboard with prediction history
- Image upload for prediction (dummy model outputs random probabilities for demo)
- Result page with a confidence/probability bar
- Home page with animated carousel and About page
- Simple admin panel (admin@example.com / admin123)

## How to run in VS Code
1. Install Python 3.9+.
2. Open this folder in VS Code.
3. Create and activate virtual environment:
   - Windows:
     ```
     py -3 -m venv venv
     venv\\Scripts\\activate
     ```
   - macOS / Linux:
     ```
     python3 -m venv venv
     source venv/bin/activate
     ```
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
5. Run the app:
   ```
   python app.py
   ```
6. Open browser at `http://127.0.0.1:5000/`.

## Notes
- For a real model, replace the dummy prediction code in `app.py` with your Keras/TensorFlow model loading and preprocessing.
- Uploaded files are stored in `static/uploads`.
- The app creates `app.db` (SQLite) automatically.

