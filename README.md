# AI Diet & Nutrition Analyzer

An AI-powered diet analysis application built with Streamlit and Google's Gemini API. Upload an image of a meal to receive nutritional insights, calorie estimates, health recommendations, and personalized dietary suggestions.

---

## Features

- 🍽️ Food image analysis using Gemini Vision
- 🥗 Identifies food items in the uploaded image
- 🔥 Estimates calories and nutritional values
- 💪 Evaluates suitability for weight loss, muscle gain, diabetic-friendly, and healthy diets
- 💡 Provides healthier alternatives and practical nutrition recommendations
- 📷 Simple and interactive Streamlit interface

---

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- Pillow
- python-dotenv

---

## Project Structure

```
GENAI-DIET-APP/
│── app.py
│── requirements.txt
│── README.md
│── .gitignore
│── .env.example
│── .env          # Not uploaded
│── venv/         # Not uploaded
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/GENAI-DIET-APP.git
```

Move into the project directory

```bash
cd GENAI-DIET-APP
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

Run the application

```bash
streamlit run app.py
```

---

## How It Works

1. Upload an image of a meal.
2. Gemini Vision analyzes the image.
3. The application identifies food items.
4. Nutritional information is estimated.
5. Health recommendations and dietary suitability are generated.

---

## Future Enhancements

- Barcode scanning for packaged foods
- Daily calorie tracking
- Meal history
- Personalized diet plans
- Nutrition dashboard
- BMI and calorie calculator

---

## License

This project is intended for educational and learning purposes.